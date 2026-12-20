"""Read-only loopback monitor. Public Pages serves the same static study snapshot."""

import functools
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from .context import HOME, ROOT


class LocalView(SimpleHTTPRequestHandler):
    """Serve only public assets and the local telemetry record."""

    def do_GET(self):
        if urlparse(self.path).path == "/live.json":
            path = HOME / "live.json"
            raw = path.read_bytes() if path.exists() else b"{}"
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        else:
            super().do_GET()

    def log_message(self, format, *args):
        """Keep repetitive monitor requests out of experiment logs."""


def server(port):
    """Bind only IPv4 loopback, with the docs directory as the static root."""
    handler = functools.partial(LocalView, directory=str(ROOT / "docs"))
    return ThreadingHTTPServer(("127.0.0.1", port), handler)


def serve():
    """Serve until the terminal is closed."""
    with server(int(os.getenv("RESLAB_PORT", "8765"))) as site:
        print(f"Dashboard at http://127.0.0.1:{site.server_port}/", flush=True)
        site.serve_forever()
