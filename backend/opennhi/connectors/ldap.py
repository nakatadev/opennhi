from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from typing import Any

from ldap3 import ALL, Connection, Server


UAC_ACCOUNT_DISABLED = 0x0002
UAC_LOCKOUT = 0x0010
UAC_DONT_EXPIRE_PASSWORD = 0x10000


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _first(value: Any) -> Any:
    values = _as_list(value)
    return values[0] if values else None


def _days_since(value: Any) -> int | None:
    raw = _first(value)
    if raw in (None, "", 0):
        return None
    if isinstance(raw, datetime):
        dt = raw
    elif isinstance(raw, int) or (isinstance(raw, str) and raw.isdigit()):
        ticks = int(raw)
        if ticks <= 0:
            return None
        dt = datetime(1601, 1, 1, tzinfo=timezone.utc) + timedelta(microseconds=ticks / 10)
    else:
        try:
            dt = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return max(0, (datetime.now(timezone.utc) - dt).days)


class LdapClient:
    """Read-only LDAP/Active Directory client."""

    def __init__(self, host: str, port: int, use_ssl: bool, bind_user: str | None = None, bind_password: str | None = None) -> None:
        self.server = Server(host, port=port, use_ssl=use_ssl, get_info=ALL)
        self.bind_user = bind_user or os.getenv("OPENNHI_LDAP_BIND_USER")
        self.bind_password = bind_password or os.getenv("OPENNHI_LDAP_BIND_PASSWORD")

    def search_users(self, base_dn: str, search_filter: str, attributes: list[str], search_bases: list[str] | None = None) -> list[dict[str, Any]]:
        if not self.bind_user or not self.bind_password:
            raise RuntimeError("Missing LDAP bind credentials.")
        bases = search_bases or [base_dn]
        rows: list[dict[str, Any]] = []
        with Connection(self.server, user=self.bind_user, password=self.bind_password, auto_bind=True) as conn:
            for base in bases:
                conn.search(base, search_filter, attributes=attributes, paged_size=500)
                rows.extend(self.normalize_user(entry.entry_attributes_as_dict) for entry in conn.entries)
        return rows

    @staticmethod
    def normalize_user(attrs: dict[str, Any]) -> dict[str, Any]:
        uac = int(_first(attrs.get("userAccountControl")) or 0)
        member_of = [str(value) for value in _as_list(attrs.get("memberOf"))]
        spns = [str(value) for value in _as_list(attrs.get("servicePrincipalName"))]
        dn = str(_first(attrs.get("distinguishedName")) or "")
        return {
            "cn": _first(attrs.get("cn")),
            "sAMAccountName": _first(attrs.get("sAMAccountName")),
            "displayName": _first(attrs.get("displayName")),
            "description": _first(attrs.get("description")),
            "distinguishedName": dn,
            "enabled": not bool(uac & UAC_ACCOUNT_DISABLED),
            "accountLocked": bool(uac & UAC_LOCKOUT),
            "memberOf": member_of,
            "userAccountControl": uac,
            "lastLogonTimestamp": _first(attrs.get("lastLogonTimestamp")),
            "lastLogonDays": _days_since(attrs.get("lastLogonTimestamp")),
            "pwdLastSet": _first(attrs.get("pwdLastSet")),
            "passwordAgeDays": _days_since(attrs.get("pwdLastSet")),
            "accountExpires": _first(attrs.get("accountExpires")),
            "passwordNeverExpires": bool(uac & UAC_DONT_EXPIRE_PASSWORD),
            "servicePrincipalName": spns,
            "hasSpn": bool(spns),
            "whenCreated": _first(attrs.get("whenCreated")),
            "whenChanged": _first(attrs.get("whenChanged")),
            "mail": _first(attrs.get("mail")),
            "manager": _first(attrs.get("manager")),
            "department": _first(attrs.get("department")),
            "title": _first(attrs.get("title")),
            "employeeID": _first(attrs.get("employeeID")),
            "employeeNumber": _first(attrs.get("employeeNumber")),
            "ouPath": ",".join(part for part in dn.split(",") if part.upper().startswith("OU=")),
            "groupCount": len(member_of),
        }
