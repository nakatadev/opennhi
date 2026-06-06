from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

from opennhi.config.schema import Settings


def load_settings(path: str | Path | None = None, *, load_env: bool = True) -> Settings:
    if load_env:
        load_dotenv()

    config_path = Path(path or os.getenv("OPENNHI_CONFIG_PATH", "settings.yaml"))
    raw: dict[str, Any] = {}
    if config_path.exists():
        raw = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}

    settings = Settings.model_validate(raw)
    if output_dir := os.getenv("OPENNHI_OUTPUT_DIR"):
        settings.app.output_dir = output_dir
    if port := os.getenv("OPENNHI_DASHBOARD_PORT"):
        settings.app.dashboard_port = int(port)
    if tenant_url := os.getenv("OPENNHI_SAILPOINT_TENANT_URL"):
        settings.sailpoint.tenant_url = tenant_url
    return settings
