from __future__ import annotations

from typing import Any


def detect_findings(identity: dict[str, Any], settings: Any) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    groups = identity.get("ldap", {}).get("groups", []) + identity.get("sailpoint", {}).get("entitlements", [])
    groups_blob = " ".join(groups).lower()

    def add(kind: str, severity: str, evidence: str) -> None:
        findings.append({"type": kind, "severity": severity, "evidence": evidence})

    if not identity.get("owner"):
        add("missing_owner", "high", "No owner was found in LDAP or SailPoint attributes.")
    if not identity.get("description"):
        add("missing_description", "medium", "No business or technical description was found.")
    if identity.get("ldap", {}).get("passwordNeverExpires"):
        add("password_never_expires", "high", "LDAP attributes indicate password never expires.")
    last_logon = identity.get("ldap", {}).get("lastLogonDays")
    if isinstance(last_logon, int) and last_logon >= 180:
        add("inactive_180_days", "high", f"Last logon was {last_logon} days ago.")
    elif isinstance(last_logon, int) and last_logon >= 90:
        add("inactive_90_days", "medium", f"Last logon was {last_logon} days ago.")
    if any(keyword in groups_blob for keyword in settings.risk.privileged_group_keywords):
        add("privileged_group", "critical", "Account belongs to a group that matches privileged keywords.")
    if identity.get("sources", {}).get("ldap") and not identity.get("sources", {}).get("sailpoint"):
        add("found_in_ldap_not_in_sailpoint", "high", "Account exists in LDAP but was not found in SailPoint.")
    if identity.get("sources", {}).get("sailpoint") and not identity.get("sources", {}).get("ldap"):
        add("found_in_sailpoint_not_in_ldap", "medium", "Account exists in SailPoint but was not found in LDAP.")
    if identity.get("ldap", {}).get("hasSpn"):
        add("has_spn", "medium", "Account has Service Principal Name values.")
    if identity.get("sailpoint", {}).get("accountFound") and not identity.get("sailpoint", {}).get("identityId"):
        add("orphan_account", "high", "SailPoint account has no linked identity.")
    if len(groups) > 15:
        add("too_many_groups", "medium", "Account has more than 15 group or entitlement assignments.")
    return findings
