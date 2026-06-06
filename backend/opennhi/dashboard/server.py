from __future__ import annotations

import functools
import http.server
import socket
import socketserver
from pathlib import Path


class NoCacheStaticHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()


class DashboardServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


def find_available_port(host: str = "127.0.0.1", preferred_port: int = 8585, attempts: int = 20) -> int:
    for port in range(preferred_port, preferred_port + attempts):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            try:
                sock.bind((host, port))
            except OSError:
                continue
            return port
    raise RuntimeError(f"No available dashboard port found starting at {preferred_port}.")


def serve_dashboard(dashboard_dir: Path, host: str = "127.0.0.1", port: int = 8585) -> None:
    handler = functools.partial(NoCacheStaticHandler, directory=str(dashboard_dir))
    with DashboardServer((host, port), handler) as httpd:
        httpd.serve_forever()
