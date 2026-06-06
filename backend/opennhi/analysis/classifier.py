from __future__ import annotations

from typing import Any


def _text_blob(record: dict[str, Any]) -> str:
    values: list[str] = []
    for key in ("sAMAccountName", "name", "nativeIdentity", "displayName", "description", "distinguishedName", "department", "title"):
        value = record.get(key)
        if value:
            values.append(str(value))
    attrs = record.get("attributes") or {}
    if isinstance(attrs, dict):
        values.extend(str(value) for value in attrs.values() if value is not None)
    return " ".join(values).lower()


def classify_identity(record: dict[str, Any], settings: Any) -> dict[str, Any]:
    blob = _text_blob(record)
    score = 0
    reasons: list[str] = []

    for keyword in settings.search.service_account_keywords:
        if keyword.lower() in blob:
            score += 25
            reasons.append(f"name_matches_keyword_{keyword}")
            break

    dn = str(record.get("distinguishedName") or "").lower()
    if any(ou.lower() in dn for ou in settings.ldap.service_account_ous):
        score += 20
        reasons.append("found_in_service_account_ou")

    if not record.get("mail"):
        score += 10
        reasons.append("missing_email")
    if not record.get("manager"):
        score += 10
        reasons.append("missing_manager")
    if not (record.get("employeeID") or record.get("employeeNumber")):
        score += 10
        reasons.append("missing_human_attributes")
    if record.get("passwordNeverExpires") or record.get("password_never_expires"):
        score += 15
        reasons.append("password_never_expires")
    if record.get("servicePrincipalName") or record.get("has_spn"):
        score += 15
        reasons.append("has_spn")

    if record.get("mail"):
        score -= 20
        reasons.append("has_email")
    if record.get("manager"):
        score -= 15
        reasons.append("has_manager")
    if record.get("employeeID") or record.get("employeeNumber"):
        score -= 20
        reasons.append("has_employee_identifier")
    if record.get("department") or record.get("title"):
        score -= 10
        reasons.append("has_human_job_attributes")

    score = max(0, min(100, score))
    classification = "service_account" if score >= settings.search.min_confidence_score else "human_or_unknown"
    account_name = record.get("sAMAccountName") or record.get("nativeIdentity") or record.get("name") or record.get("displayName")
    return {
        "accountName": account_name,
        "classification": classification,
        "confidenceScore": score,
        "reasons": reasons,
    }


def classify_many(records: list[dict[str, Any]], settings: Any) -> list[dict[str, Any]]:
    return [classify_identity(record, settings) for record in records]
