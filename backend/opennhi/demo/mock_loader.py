from __future__ import annotations

from pathlib import Path
from typing import Any

from opennhi.storage.file_store import read_json
from opennhi.storage.paths import project_root


MOCK_FILES = {
    "ldap_users": "ldap_users.mock.json",
    "ldap_groups": "ldap_groups.mock.json",
    "sailpoint_identities": "sailpoint_identities.mock.json",
    "sailpoint_accounts": "sailpoint_accounts.mock.json",
    "sailpoint_entitlements": "sailpoint_entitlements.mock.json",
}


def load_mock_data(mock_dir: Path | None = None) -> dict[str, Any]:
    base = mock_dir or project_root() / "mock_data"
    return {name: read_json(base / filename) for name, filename in MOCK_FILES.items()}
