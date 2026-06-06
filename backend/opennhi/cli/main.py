from __future__ import annotations

import os
import shutil
import threading
import time
from pathlib import Path
from typing import Any

import typer
from rich.console import Console

from opennhi.analysis.classifier import classify_many
from opennhi.analysis.correlator import correlate, normalize_identifier
from opennhi.analysis.recommendations import attach_recommendations
from opennhi.analysis.risk_score import apply_risk_scores
from opennhi.ai.insight_engine import generate_ai_insights
from opennhi.config.loader import load_settings
from opennhi.connectors.ldap import LdapClient
from opennhi.connectors.sailpoint import SailPointClient
from opennhi.dashboard.builder import build_summary, copy_frontend, write_dashboard_data
from opennhi.dashboard.server import find_available_port, serve_dashboard
from opennhi.demo.demo_runner import run_demo
from opennhi.storage.file_store import write_json
from opennhi.storage.paths import create_scan_dir
from opennhi.storage.paths import project_root
from opennhi.utils.browser import open_url

app = typer.Typer(help="OpenNHI local-first non-human identity discovery.")
extract_app = typer.Typer(help="Read-only extractors.")
app.add_typer(extract_app, name="extract")
console = Console()


def _classify_correlate_score(
    settings: Any,
    ldap_users: list[dict[str, Any]],
    sailpoint_identities: list[dict[str, Any]],
    sailpoint_accounts: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    source_records = ldap_users + sailpoint_accounts + sailpoint_identities
    classifications: dict[str, dict[str, Any]] = {}
    for item in classify_many(source_records, settings):
        if not item.get("accountName"):
            continue
        key = normalize_identifier(item["accountName"])
        if item["confidenceScore"] > classifications.get(key, {}).get("confidenceScore", -1):
            classifications[key] = item

    correlated = correlate(ldap_users, sailpoint_accounts, sailpoint_identities, classifications)
    service_accounts = [item for item in correlated if item["type"] == "service_account"]
    identities, findings = apply_risk_scores(service_accounts, settings)
    identities, findings, recommendations = attach_recommendations(identities, findings)
    identities, ai_metadata = generate_ai_insights(identities, settings)
    return identities, findings, recommendations, correlated, ai_metadata


def _serve_scan(scan_dir: Path, port: int, auto_open: bool) -> None:
    actual_port = find_available_port("127.0.0.1", port)
    if actual_port != port:
        console.print(f"[yellow]Port {port} is already in use. Using {actual_port} instead.[/yellow]")
    url = f"http://127.0.0.1:{actual_port}/?scan={scan_dir.name}"
    thread = threading.Thread(target=serve_dashboard, args=(scan_dir / "dashboard", "127.0.0.1", actual_port), daemon=True)
    thread.start()
    time.sleep(0.5)
    if auto_open:
        open_url(url)
    console.print(f"Dashboard opened at [bold]{url}[/bold]")
    console.print(f"Scan folder: {scan_dir}")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        console.print("\nDashboard stopped.")


@app.command()
def init() -> None:
    """Create local settings and env templates if they do not exist."""
    root = project_root()
    settings = root / "settings.yaml"
    env_file = root / ".env"
    if not settings.exists():
        shutil.copy2(root / "examples" / "settings.example.yaml", settings)
        console.print("[green]Created settings.yaml[/green]")
    if not env_file.exists():
        shutil.copy2(root / "examples" / "env.example", env_file)
        console.print("[green]Created .env[/green]")
    console.print("Local config files are ignored by Git.")


@app.command()
def demo(open_browser: bool = typer.Option(True, help="Open the dashboard automatically.")) -> None:
    """Run demo mode with local mock data only."""
    settings = load_settings(load_env=False)
    console.print("[bold]OpenNHI - Demo Mode[/bold]\n")
    steps = [
        "Loading mock LDAP data...",
        "Loading mock SailPoint data...",
        "Classifying non-human identities...",
        "Correlating LDAP and SailPoint accounts...",
        "Calculating risk scores...",
        "Generating recommendations...",
        "Generating dashboard data...",
    ]
    for step in steps:
        console.print(step)
    scan_dir, identities, findings, _ = run_demo(settings)
    console.print("\nStarting local dashboard...")
    console.print(f"Scan folder: {scan_dir}")
    console.print(f"Identities: {len(identities)} | Findings: {len(findings)}")
    console.print("\n[yellow]Warning: Demo mode uses mock data only. Do not use demo results for production decisions.[/yellow]")
    _serve_scan(scan_dir, settings.app.dashboard_port, open_browser and settings.app.auto_open_browser)


@app.command()
def run() -> None:
    """Run with real read-only connectors using settings.yaml and environment variables."""
    settings = load_settings(load_env=True)
    required = []
    if settings.sailpoint.enabled:
        required.extend(["OPENNHI_SAILPOINT_CLIENT_ID", "OPENNHI_SAILPOINT_CLIENT_SECRET"])
    if settings.ldap.enabled:
        required.extend(["OPENNHI_LDAP_BIND_USER", "OPENNHI_LDAP_BIND_PASSWORD"])
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise typer.BadParameter(f"Missing required environment variables: {', '.join(missing)}")

    scan_dir = create_scan_dir(settings.app.output_dir, "local")
    console.print("[bold]OpenNHI - Real Read-Only Run[/bold]\n")

    ldap_users: list[dict[str, Any]] = []
    sailpoint_identities: list[dict[str, Any]] = []
    sailpoint_accounts: list[dict[str, Any]] = []
    sailpoint_entitlements: list[dict[str, Any]] = []

    if settings.ldap.enabled:
        console.print("Extracting LDAP/AD users...")
        if not settings.ldap.service_account_ous:
            console.print("[yellow]No service account OU configured. Searching from base_dn may return false positives.[/yellow]")
        ldap_client = LdapClient(settings.ldap.host, settings.ldap.port, settings.ldap.use_ssl)
        ldap_users = ldap_client.search_users(
            settings.ldap.base_dn,
            settings.ldap.search_filter,
            settings.ldap.attributes,
            settings.ldap.service_account_ous or [settings.ldap.base_dn],
        )
        write_json(scan_dir / "raw" / "ldap_users.json", ldap_users)

    if settings.sailpoint.enabled:
        console.print("Extracting SailPoint identities, accounts and entitlements...")
        sp_client = SailPointClient(settings.sailpoint.tenant_url)
        sailpoint_identities = sp_client.list_identities()
        sailpoint_accounts = sp_client.list_accounts()
        sailpoint_entitlements = sp_client.list_entitlements()
        write_json(scan_dir / "raw" / "sailpoint_identities.json", sailpoint_identities)
        write_json(scan_dir / "raw" / "sailpoint_accounts.json", sailpoint_accounts)
        write_json(scan_dir / "raw" / "sailpoint_entitlements.json", sailpoint_entitlements)

    console.print("Analyzing identities and generating dashboard data...")
    identities, findings, recommendations, correlated, ai_metadata = _classify_correlate_score(
        settings, ldap_users, sailpoint_identities, sailpoint_accounts
    )
    processed_dir = scan_dir / "processed"
    write_json(processed_dir / "correlated_identities.json", correlated)
    write_json(processed_dir / "findings.json", findings)
    write_json(processed_dir / "recommendations.json", recommendations)
    write_json(processed_dir / "summary.json", build_summary(identities))
    write_json(processed_dir / "ai_metadata.json", ai_metadata)
    copy_frontend(scan_dir)
    write_dashboard_data(scan_dir, identities, findings, recommendations, "local", ai_metadata)
    _serve_scan(scan_dir, settings.app.dashboard_port, settings.app.auto_open_browser)


@extract_app.command("ldap")
def extract_ldap() -> None:
    """Validate LDAP extractor configuration."""
    settings = load_settings(load_env=True)
    if not settings.ldap.service_account_ous:
        console.print("[yellow]No service account OU configured. OpenNHI will search from base_dn and may return false positives.[/yellow]")
    client = LdapClient(settings.ldap.host, settings.ldap.port, settings.ldap.use_ssl)
    users = client.search_users(settings.ldap.base_dn, settings.ldap.search_filter, settings.ldap.attributes, settings.ldap.service_account_ous or [settings.ldap.base_dn])
    scan_dir = create_scan_dir(settings.app.output_dir, "local")
    write_json(scan_dir / "raw" / "ldap_users.json", users)
    console.print(f"Saved {len(users)} LDAP users to {scan_dir / 'raw' / 'ldap_users.json'}")


@extract_app.command("sailpoint")
def extract_sailpoint() -> None:
    """Validate SailPoint extractor configuration."""
    settings = load_settings(load_env=True)
    client = SailPointClient(settings.sailpoint.tenant_url)
    identities = client.list_identities()
    accounts = client.list_accounts()
    entitlements = client.list_entitlements()
    scan_dir = create_scan_dir(settings.app.output_dir, "local")
    write_json(scan_dir / "raw" / "sailpoint_identities.json", identities)
    write_json(scan_dir / "raw" / "sailpoint_accounts.json", accounts)
    write_json(scan_dir / "raw" / "sailpoint_entitlements.json", entitlements)
    console.print(f"Saved SailPoint raw data to {scan_dir / 'raw'}")


@app.command()
def analyze() -> None:
    """Analyze the latest local extracted scan."""
    console.print("Analysis is implemented in the demo pipeline and ready to be wired to real scan folders.")


@app.command()
def dashboard(path: Path = typer.Argument(..., help="Path to a generated dashboard directory."), port: int = 8585) -> None:
    """Serve a generated dashboard folder."""
    url = f"http://127.0.0.1:{port}"
    open_url(url)
    console.print(f"Serving {path} at {url}")
    serve_dashboard(path, port=port)


if __name__ == "__main__":
    app()
