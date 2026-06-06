from __future__ import annotations

from datetime import datetime
from pathlib import Path


def project_root() -> Path:
    return Path(__file__).resolve().parents[3]


def timestamp_id() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def create_scan_dir(output_dir: str, mode: str) -> Path:
    root = project_root() / output_dir
    parent = root / ("demo-scans" if mode == "demo" else "scans")
    scan_dir = parent / timestamp_id()
    for child in ("raw", "processed", "dashboard", "dashboard/dashboard-data"):
        (scan_dir / child).mkdir(parents=True, exist_ok=True)
    return scan_dir
