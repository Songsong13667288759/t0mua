#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only offline verification of the two rev108 T10 edition pages.
Standard library only, zero network. Exit code 0 = PASS, 1 = FAIL.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

EXPECTED = {
    "frontier-global-edition.html": {
        "source": "site_publish/user_frontier.html (T10)",
        "bytes": 483592,
        "sha256": "4c6351cd45baa38c05e441f98ea61c953d1ca1ba7d544b4682738ff5ab51c1f7",
        "frozenPrefix": "4c6351cd45baa38c",
    },
    "guofeng-edition.html": {
        "source": "site_publish/user_guofeng.html (T10)",
        "bytes": 394534,
        "sha256": "22d1a360ab8c404eb0703c2ad2c97a779d72c5c7cf4403a9af13243a60bdc45f",
        "frozenPrefix": "22d1a360ab8c404e",
    },
}


def main():
    as_json = "--json" in sys.argv
    rows = []
    all_ok = True
    for name in sorted(EXPECTED):
        exp = EXPECTED[name]
        path = os.path.join(ROOT, "templates", name)
        row = {"file": "templates/" + name, "source": exp["source"], "exists": os.path.isfile(path)}
        if row["exists"]:
            with open(path, "rb") as fh:
                data = fh.read()
            digest = hashlib.sha256(data).hexdigest()
            row["bytes"] = len(data)
            row["sha256"] = digest
            row["frozenPrefix"] = digest[:16]
            row["ok"] = (len(data) == exp["bytes"] and digest == exp["sha256"]
                         and digest[:16] == exp["frozenPrefix"])
        else:
            row["ok"] = False
        all_ok = all_ok and row["ok"]
        rows.append(row)
    if as_json:
        print(json.dumps({"result": "PASS" if all_ok else "FAIL", "pages": rows}, ensure_ascii=False, indent=2))
    else:
        for row in rows:
            print("%s  %s  bytes=%s  sha256=%s" % (
                "PASS" if row["ok"] else "FAIL", row["file"],
                row.get("bytes", "-"), row.get("sha256", "missing")[:16]))
        print("RESULT: %s (%d/%d pages match rev108 T10 bytes)" % (
            "PASS" if all_ok else "FAIL", sum(1 for r in rows if r["ok"]), len(rows)))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
