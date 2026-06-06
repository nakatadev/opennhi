from __future__ import annotations

import shutil
from typing import Any

from opennhi.analysis.classifier import classify_many
from opennhi.analysis.correlator import correlate, normalize_identifier
from opennhi.analysis.recommendations import attach_recommendations
from opennhi.analysis.risk_score import apply_risk_scores
from opennhi.ai.insight_engine import generate_ai_insights
from opennhi.dashboard.builder import build_summary, copy_frontend, write_dashboard_data
from opennhi.demo.mock_loader import MOCK_FILES, load_mock_data
from opennhi.storage.file_store import write_json
from opennhi.storage.paths import create_scan_dir, project_root


def _copy_raw_mock(scan_dir) -> None:
    mock_dir = project_root() / "mock_data"
    for filename in MOCK_FILES.values():
        shutil.copy2(mock_dir / filename, scan_dir / "raw" / filename.replace(".mock", ""))


def run_demo(settings: Any) -> tuple[Any, list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    settings.app.mode = "demo"
    scan_dir = create_scan_dir(settings.app.output_dir, "demo")
    data = load_mock_data()
    _copy_raw_mock(scan_dir)

    source_records = data["ldap_users"] + data["sailpoint_accounts"] + data["sailpoint_identities"]
    classifications: dict[str, dict[str, Any]] = {}
    for item in classify_many(source_records, settings):
        if not item.get("accountName"):
            continue
        key = normalize_identifier(item["accountName"])
        if item["confidenceScore"] > classifications.get(key, {}).get("confidenceScore", -1):
            classifications[key] = item
    correlated = correlate(data["ldap_users"], data["sailpoint_accounts"], data["sailpoint_identities"], classifications)
    service_accounts = [item for item in correlated if item["type"] == "service_account"]
    identities, findings = apply_risk_scores(service_accounts, settings)
    identities, findings, recommendations = attach_recommendations(identities, findings)
    identities, ai_metadata = generate_ai_insights(identities, settings)

    processed_dir = scan_dir / "processed"
    write_json(processed_dir / "classified_identities.json", list(classifications.values()))
    write_json(processed_dir / "correlated_identities.json", correlated)
    write_json(processed_dir / "findings.json", findings)
    write_json(processed_dir / "recommendations.json", recommendations)
    write_json(processed_dir / "ai_metadata.json", ai_metadata)
    write_json(processed_dir / "summary.json", build_summary(identities))
    copy_frontend(scan_dir)
    write_dashboard_data(scan_dir, identities, findings, recommendations, "demo", ai_metadata)
    return scan_dir, identities, findings, recommendations
