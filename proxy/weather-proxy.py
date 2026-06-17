#!/usr/bin/env python3
"""
Sol Obscura local weather proxy.

Purpose:
- Fetch the weather gateway on the LAN
- Re-serve JSON on localhost with CORS headers for browser/OBS widgets
"""

from __future__ import annotations

import json
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen


HOST = "127.0.0.1"
PORT = 8787
UPSTREAM_URL = "http://192.168.4.48/get_livedata_info"
REQUEST_TIMEOUT_SECONDS = 5


class WeatherProxyHandler(BaseHTTPRequestHandler):
    def _write_cors_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store")

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self._write_cors_headers()
        self.end_headers()

    def do_GET(self) -> None:
        if self.path not in ("/weather", "/weather/"):
            self.send_response(404)
            self._write_cors_headers()
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "not_found"}).encode("utf-8"))
            return

        try:
            request = Request(
                UPSTREAM_URL,
                headers={"Accept": "application/json"},
                method="GET",
            )
            with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                payload = response.read()
        except (HTTPError, URLError, TimeoutError, socket.timeout) as error:
            self.send_response(502)
            self._write_cors_headers()
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            message = {"error": "upstream_unavailable", "details": str(error)}
            self.wfile.write(json.dumps(message).encode("utf-8"))
            return

        self.send_response(200)
        self._write_cors_headers()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, _format: str, *_args: object) -> None:
        # Keep output clean for OBS use.
        return


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), WeatherProxyHandler)
    print(f"Weather proxy listening on http://{HOST}:{PORT}/weather")
    print(f"Upstream gateway: {UPSTREAM_URL}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
