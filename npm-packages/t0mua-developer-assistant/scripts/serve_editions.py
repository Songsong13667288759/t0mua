#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serve the two bundled T0Mua edition pages on 127.0.0.1 only.

Standard library only. No external network, no directory listing, no path
traversal: only "/", "/index.html" and the two whitelisted page names are
served. Use --check to verify the files without starting the server.

Examples:
    python3 scripts/serve_editions.py --port 8760
    python3 scripts/serve_editions.py --port 8760 --open
    python3 scripts/serve_editions.py --check
"""
import argparse
import errno
import hashlib
import http.server
import os
import sys
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TEMPLATES = os.path.join(ROOT, "templates")

PAGES = {
    "frontier-global-edition.html": ("T0Mua 前沿科技全球发行版 / Frontier Global Edition", "4c6351cd45baa38c05e441f98ea61c953d1ca1ba7d544b4682738ff5ab51c1f7"),
    "guofeng-edition.html": ("T0Mua 东方美学海外发行版 / Global Overseas Edition", "22d1a360ab8c404eb0703c2ad2c97a779d72c5c7cf4403a9af13243a60bdc45f"),
}

INDEX_HTML = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>T0Mua · 本地离线页面索引</title>
<style>
body{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;margin:0;padding:48px 24px;background:#0b1020;color:#e8ecf7}
main{max-width:680px;margin:0 auto}
h1{font-size:22px;margin:0 0 6px}
p{color:#93a0bf;margin:0 0 28px;font-size:14px}
a.card{display:block;padding:18px 20px;margin:0 0 14px;border:1px solid #26304f;border-radius:12px;background:#111a33;color:#e8ecf7;text-decoration:none}
a.card:hover{border-color:#4f7cff}
a.card b{display:block;font-size:16px;margin-bottom:4px}
a.card span{color:#93a0bf;font-size:13px}
footer{margin-top:28px;color:#6b7796;font-size:12px;line-height:1.7}
</style></head><body><main>
<h1>T0Mua · 本地离线功能插件页面</h1>
<p>仅在本机回环 127.0.0.1 提供；零外部请求。页面为 rev108 T10 现行冻结版，已通过 SHA-256 逐字节核验；页面内保留的历史字样按原样呈现。</p>
<a class="card" href="/frontier-global-edition.html"><b>前沿科技全球发行版</b><span>Frontier Global Edition · /frontier-global-edition.html</span></a>
<a class="card" href="/guofeng-edition.html"><b>东方美学海外发行版</b><span>Global Overseas Edition · /guofeng-edition.html</span></a>
<footer>本地离线功能插件程序 · 不介入用户收款 · 未取得任何平台审核批准 · 未宣称已上架或已到账</footer>
</main></body></html>
"""


def check_files():
    ok = True
    for name, (_title, expected) in PAGES.items():
        path = os.path.join(TEMPLATES, name)
        if not os.path.isfile(path):
            print("FAIL  missing templates/%s" % name)
            ok = False
            continue
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        good = digest == expected
        ok = ok and good
        print("%s  templates/%s  sha256=%s..." % ("PASS" if good else "FAIL", name, digest[:16]))
    return ok


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "t0buddy-local-editions/1.0"

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        if path in ("/", "/index.html"):
            self._send(200, INDEX_HTML.encode("utf-8"), "text/html; charset=utf-8")
            return
        name = path[1:] if path.startswith("/") else ""
        if name in PAGES:
            full = os.path.join(TEMPLATES, name)
            if os.path.isfile(full):
                with open(full, "rb") as fh:
                    self._send(200, fh.read(), "text/html; charset=utf-8")
                return
        self._send(404, b"not found\n", "text/plain; charset=utf-8")

    def do_HEAD(self):
        self.do_GET()

    def log_message(self, fmt, *args):
        sys.stderr.write("[t0buddy] " + (fmt % args) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Serve T0Mua edition pages on 127.0.0.1 only")
    parser.add_argument("--port", type=int, default=8760, help="loopback port (default 8760)")
    parser.add_argument("--open", action="store_true", help="open the index page in the default browser")
    parser.add_argument("--check", action="store_true", help="verify the bundled pages and exit")
    args = parser.parse_args(argv)

    if args.check:
        ok = check_files()
        print("RESULT:", "PASS" if ok else "FAIL")
        return 0 if ok else 1
    if not check_files():
        print("refusing to serve: bundled pages do not match the frozen hashes", file=sys.stderr)
        return 1

    try:
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except OSError as exc:
        if exc.errno in (errno.EADDRINUSE, errno.EACCES):
            print("port %d is not available (%s); retry with --port <other>" % (args.port, exc), file=sys.stderr)
            return 2
        raise
    base = "http://127.0.0.1:%d" % httpd.server_address[1]
    print("T0Mua local pages are served on %s (loopback only, zero external requests)" % base)
    print("  index:                    %s/" % base)
    print("  frontier global edition:  %s/frontier-global-edition.html" % base)
    print("  guofeng overseas edition: %s/guofeng-edition.html" % base)
    print("press Ctrl+C to stop")
    sys.stdout.flush()
    if args.open:
        try:
            webbrowser.open(base + "/")
        except Exception:
            pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
