from __future__ import annotations

from typing import Any


RECOMMENDATIONS = {
    "missing_owner": "Define a technical owner and a business owner for this account.",
    "missing_description": "Document the application, purpose, owner and lifecycle expectations for this account.",
    "password_never_expires": "Validate whether this account can migrate to gMSA or implement a formal password rotation policy.",
    "privileged_group": "Review privileged group membership and apply least privilege.",
    "found_in_ldap_not_in_sailpoint": "Evaluate onboarding this account into SailPoint governance or document an exception.",
    "found_in_sailpoint_not_in_ldap": "Validate whether the account is stale, deleted or mapped to another source identifier.",
    "inactive_90_days": "Confirm whether the account is still required and document expected usage.",
    "inactive_180_days": "Validate whether the account is still necessary; otherwise plan controlled deactivation.",
    "has_spn": "Review SPN usage and ownership to reduce Kerberos-related exposure.",
    "orphan_account": "Link the account to an accountable identity or remediate the orphan account.",
    "too_many_groups": "Review group sprawl and remove unnecessary access.",
}


def recommendation_for(finding_type: str) -> str:
    return RECOMMENDATIONS.get(finding_type, "Review this finding and document the remediation decision.")


def attach_recommendations(identities: list[dict[str, Any]], findings: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    for finding in findings:
        finding["recommendation"] = recommendation_for(finding["type"])

    by_account: dict[str, list[str]] = {}
    for finding in findings:
        by_account.setdefault(finding["accountName"], []).append(finding["recommendation"])

    recs = [
        {"accountName": account, "recommendations": sorted(set(items))}
        for account, items in sorted(by_account.items())
    ]
    for identity in identities:
        identity["findings"] = [finding["type"] for finding in findings if finding["accountName"] == identity["accountName"]]
        identity["recommendations"] = by_account.get(identity["accountName"], [])
        identity["mainFinding"] = identity["findings"][0] if identity["findings"] else None
    return identities, findings, recs
