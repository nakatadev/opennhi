from __future__ import annotations

import os
from typing import Any, Iterable

import requests


class SailPointClient:
    """Read-only SailPoint ISC client.

    The MVP only calls GET/POST search endpoints and normalizes the fields used
    by the OpenNHI analysis pipeline. It never performs write operations.
    """

    def __init__(self, tenant_url: str, client_id: str | None = None, client_secret: str | None = None) -> None:
        self.tenant_url = tenant_url.rstrip("/")
        self.client_id = client_id or os.getenv("OPENNHI_SAILPOINT_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("OPENNHI_SAILPOINT_CLIENT_SECRET")
        self._token: str | None = None

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._access_token()}", "Accept": "application/json"}

    def _access_token(self) -> str:
        if self._token:
            return self._token
        if not self.client_id or not self.client_secret:
            raise RuntimeError("Missing SailPoint client credentials.")
        response = requests.post(
            f"{self.tenant_url}/oauth/token",
            data={"grant_type": "client_credentials", "client_id": self.client_id, "client_secret": self.client_secret},
            timeout=30,
        )
        response.raise_for_status()
        self._token = response.json()["access_token"]
        return self._token

    def _get_paginated(self, path: str, *, limit: int = 250, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        offset = 0
        items: list[dict[str, Any]] = []
        while True:
            query = {"limit": limit, "offset": offset, **(params or {})}
            response = requests.get(f"{self.tenant_url}{path}", headers=self._headers(), params=query, timeout=60)
            response.raise_for_status()
            page = response.json()
            if not isinstance(page, list):
                raise RuntimeError(f"Unexpected SailPoint response for {path}: expected list")
            items.extend(page)
            if len(page) < limit:
                return items
            offset += limit

    def list_identities(self) -> list[dict[str, Any]]:
        return [self.normalize_identity(item) for item in self._get_paginated("/v3/identities")]

    def list_accounts(self) -> list[dict[str, Any]]:
        return [self.normalize_account(item) for item in self._get_paginated("/v3/accounts")]

    def list_entitlements(self) -> list[dict[str, Any]]:
        return [self.normalize_entitlement(item) for item in self._get_paginated("/v3/entitlements")]

    @staticmethod
    def _first(value: Any, keys: Iterable[str]) -> Any:
        if not isinstance(value, dict):
            return None
        for key in keys:
            if value.get(key) is not None:
                return value[key]
        return None

    @classmethod
    def normalize_identity(cls, item: dict[str, Any]) -> dict[str, Any]:
        attrs = item.get("attributes") or {}
        manager = item.get("manager") or attrs.get("manager")
        if isinstance(manager, dict):
            manager = manager.get("name") or manager.get("displayName") or manager.get("id")
        return {
            "id": item.get("id"),
            "name": item.get("name") or attrs.get("uid") or attrs.get("sAMAccountName"),
            "displayName": item.get("displayName") or item.get("name"),
            "email": item.get("email") or attrs.get("email") or attrs.get("mail"),
            "employeeNumber": attrs.get("employeeNumber") or attrs.get("employeeID"),
            "manager": manager,
            "lifecycleState": cls._first(item.get("lifecycleState"), ["stateName", "name"]) or item.get("lifecycleState"),
            "attributes": attrs,
            "created": item.get("created"),
            "modified": item.get("modified"),
        }

    @staticmethod
    def normalize_account(item: dict[str, Any]) -> dict[str, Any]:
        attrs = item.get("attributes") or {}
        source = item.get("source") or {}
        identity = item.get("identity") or {}
        entitlements = item.get("entitlements") or attrs.get("entitlements") or []
        if entitlements and isinstance(entitlements[0], dict):
            entitlements = [entry.get("name") or entry.get("displayName") or entry.get("id") for entry in entitlements]
        return {
            "id": item.get("id"),
            "name": item.get("name") or item.get("nativeIdentity"),
            "nativeIdentity": item.get("nativeIdentity") or attrs.get("sAMAccountName") or item.get("name"),
            "sourceId": item.get("sourceId") or source.get("id"),
            "sourceName": item.get("sourceName") or source.get("name"),
            "identityId": item.get("identityId") or identity.get("id"),
            "disabled": bool(item.get("disabled", attrs.get("disabled", False))),
            "locked": bool(item.get("locked", attrs.get("locked", False))),
            "attributes": attrs,
            "entitlements": [value for value in entitlements if value],
        }

    @staticmethod
    def normalize_entitlement(item: dict[str, Any]) -> dict[str, Any]:
        source = item.get("source") or {}
        name = item.get("name") or item.get("displayName")
        return {
            "id": item.get("id"),
            "name": name,
            "displayName": item.get("displayName") or name,
            "sourceName": item.get("sourceName") or source.get("name"),
            "description": item.get("description") or "",
            "privileged": bool(item.get("privileged", False)),
        }
