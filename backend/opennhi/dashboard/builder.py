from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from opennhi.storage.file_store import write_json
from opennhi.storage.paths import project_root


def build_summary(identities: list[dict[str, Any]]) -> dict[str, int]:
    non_human = [item for item in identities if item.get("type") == "service_account"]
    return {
        "totalIdentities": len(identities),
        "nonHumanIdentities": len(non_human),
        "ldapFound": sum(1 for item in identities if item.get("sources", {}).get("ldap")),
        "sailpointFound": sum(1 for item in identities if item.get("sources", {}).get("sailpoint")),
        "missingOwner": sum(1 for item in identities if "missing_owner" in item.get("findings", [])),
        "passwordNeverExpires": sum(1 for item in identities if "password_never_expires" in item.get("findings", [])),
        "privilegedAccounts": sum(1 for item in identities if "privileged_group" in item.get("findings", [])),
        "highRisk": sum(1 for item in identities if item.get("riskLevel") == "high"),
        "criticalRisk": sum(1 for item in identities if item.get("riskLevel") == "critical"),
    }


def copy_frontend(scan_dir: Path) -> None:
    frontend_dist = project_root() / "frontend" / "dist"
    dashboard_dir = scan_dir / "dashboard"
    if frontend_dist.exists():
        for item in frontend_dist.iterdir():
            target = dashboard_dir / item.name
            if item.is_dir():
                shutil.copytree(item, target, dirs_exist_ok=True)
            else:
                shutil.copy2(item, target)
        return
    fallback = dashboard_dir / "index.html"
    fallback.write_text(
        """<!doctype html><html><head><meta charset="utf-8"><title>OpenNHI</title></head>
<body><div id="root"><h1>OpenNHI</h1><p>Run <code>cd frontend && npm install && npm run build</code> for the full React dashboard.</p></div></body></html>""",
        encoding="utf-8",
    )


def write_dashboard_data(
    scan_dir: Path,
    identities: list[dict[str, Any]],
    findings: list[dict[str, Any]],
    recommendations: list[dict[str, Any]],
    mode: str,
    ai_metadata: dict[str, Any] | None = None,
) -> None:
    data_dir = scan_dir / "dashboard" / "dashboard-data"
    metadata = {
        "scanId": scan_dir.name,
        "mode": mode,
        "startedAt": scan_dir.name.replace("_", "T"),
        "finishedAt": datetime.now(timezone.utc).isoformat(),
        "sources": {"ldap": True, "sailpoint": True},
        "ai": ai_metadata or {"enabled": False, "available": False},
    }
    write_json(data_dir / "summary.json", build_summary(identities))
    write_json(data_dir / "identities.json", identities)
    write_json(data_dir / "findings.json", findings)
    write_json(data_dir / "recommendations.json", recommendations)
    write_json(data_dir / "metadata.json", metadata)
    write_json(scan_dir / "metadata.json", metadata)
