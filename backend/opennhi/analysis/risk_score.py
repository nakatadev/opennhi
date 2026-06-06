from __future__ import annotations

from typing import Any

from opennhi.analysis.risk_rules import detect_findings


def risk_level(score: int) -> str:
    if score >= 80:
        return "critical"
    if score >= 60:
        return "high"
    if score >= 30:
        return "medium"
    return "low"


def score_identity(identity: dict[str, Any], settings: Any) -> dict[str, Any]:
    findings = detect_findings(identity, settings)
    score = min(100, sum(settings.risk.weights.get(finding["type"], 0) for finding in findings))
    return {"score": score, "level": risk_level(score), "findings": findings}


def apply_risk_scores(identities: list[dict[str, Any]], settings: Any) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    all_findings: list[dict[str, Any]] = []
    enriched: list[dict[str, Any]] = []
    counter = 1
    for identity in identities:
        risk = score_identity(identity, settings)
        identity = {**identity, "risk": risk, "riskScore": risk["score"], "riskLevel": risk["level"]}
        enriched.append(identity)
        for finding in risk["findings"]:
            all_findings.append(
                {
                    "id": f"finding-{counter:03d}",
                    "accountName": identity["accountName"],
                    "type": finding["type"],
                    "severity": finding["severity"],
                    "evidence": finding["evidence"],
                    "recommendation": "",
                }
            )
            counter += 1
    return enriched, all_findings
