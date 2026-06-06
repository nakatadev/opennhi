from __future__ import annotations

from typing import Any


def normalize_identifier(value: str | None) -> str:
    if not value:
        return ""
    normalized = value.strip().lower()
    if "\\" in normalized:
        normalized = normalized.rsplit("\\", 1)[-1]
    return " ".join(normalized.split())


def correlate(
    ldap_users: list[dict[str, Any]],
    sailpoint_accounts: list[dict[str, Any]],
    sailpoint_identities: list[dict[str, Any]],
    classifications: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    ldap_by_name = {normalize_identifier(user.get("sAMAccountName")): user for user in ldap_users}
    account_by_name = {normalize_identifier(account.get("nativeIdentity") or account.get("name")): account for account in sailpoint_accounts}
    identity_by_name = {normalize_identifier(identity.get("name") or identity.get("displayName")): identity for identity in sailpoint_identities}

    names = sorted(set(ldap_by_name) | set(account_by_name) | set(identity_by_name))
    rows: list[dict[str, Any]] = []
    for name in names:
        ldap = ldap_by_name.get(name)
        account = account_by_name.get(name)
        identity = identity_by_name.get(name)
        classification = classifications.get(name, {})
        rows.append(
            {
                "accountName": name,
                "type": classification.get("classification", "human_or_unknown"),
                "confidenceScore": classification.get("confidenceScore", 0),
                "classificationReasons": classification.get("reasons", []),
                "sources": {"ldap": ldap is not None, "sailpoint": account is not None or identity is not None},
                "owner": (account or {}).get("attributes", {}).get("owner") or (identity or {}).get("manager"),
                "description": (ldap or {}).get("description") or (account or {}).get("attributes", {}).get("description"),
                "ldap": {
                    "dn": (ldap or {}).get("distinguishedName"),
                    "enabled": (ldap or {}).get("enabled"),
                    "passwordNeverExpires": (ldap or {}).get("passwordNeverExpires", False),
                    "lastLogonDays": (ldap or {}).get("lastLogonDays"),
                    "groups": (ldap or {}).get("memberOf", []),
                    "hasSpn": bool((ldap or {}).get("servicePrincipalName")),
                },
                "sailpoint": {
                    "identityFound": identity is not None,
                    "accountFound": account is not None,
                    "sourceName": (account or {}).get("sourceName"),
                    "identityId": (account or {}).get("identityId") or (identity or {}).get("id"),
                    "disabled": (account or {}).get("disabled", False),
                    "entitlements": (account or {}).get("entitlements", []),
                },
            }
        )
    return rows
