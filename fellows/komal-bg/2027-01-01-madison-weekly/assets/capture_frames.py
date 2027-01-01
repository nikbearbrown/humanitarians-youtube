#!/usr/bin/env python3
"""Capture Excel frames and Four Rows slide 8 at 4K via headless Chrome."""
from __future__ import annotations

import http.server
import os
import socket
import subprocess
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHROME = os.environ.get(
    "ART_CHROME",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
)


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def serve(directory: Path, port: int) -> http.server.HTTPServer:
    os.chdir(directory)

    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            return

    httpd = http.server.HTTPServer(("127.0.0.1", port), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def shot(url: str, dest: Path, w: int = 1920, h: int = 1080, scale: int = 2) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=%d" % scale,
        "--window-size=%d,%d" % (w, h),
        "--screenshot=%s" % dest,
        url,
    ]
    subprocess.run(cmd, check=True)
    print("wrote", dest, dest.stat().st_size)


def main() -> None:
    port = free_port()
    httpd = serve(ROOT, port)
    time.sleep(0.3)
    base = "http://127.0.0.1:%d" % port
    out = ROOT
    try:
        shot(base + "/excel-frames/summary.html", out / "excel-frames/summary-4k.png")
        shot(base + "/excel-frames/remaining.html", out / "excel-frames/remaining-4k.png")
        shot(base + "/excel-frames/issues.html", out / "excel-frames/issues-4k.png")
        shot(
            base + "/html-extracts/four-rows-left.html#8",
            out / "html-extracts/slide-8.png",
            w=1920,
            h=1080,
            scale=2,
        )
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    main()
