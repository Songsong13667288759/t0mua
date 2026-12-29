#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only offline verification of the two bundled T0Buddy edition pages.

Checks file size, whole-file SHA-256 and the frozen 16-hex prefix of each page
shipped in templates/. Standard library only, zero network.

Exit code: 0 = PASS, 1 = FAIL.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

EXPECTED = {
    "frontier-global-edition.html": {
        "source": "overseas/T0Buddy_frontier_global_edition.html",
        "bytes": 403536,
        "sha256": "1b33410faf7531cc1ea25c6f340d3d8118ebc92bc8ee0ece9f86e2c527c0d8e8",
        "frozenPrefix": "1b33410faf7531cc",
    },
    "guofeng-edition.html": {
        "source": "overseas/T0Buddy_overseas_guofeng_edition.html",
        "bytes": 315425,
        "sha256": "23bb64a0ef89695a60de8100d923aecb09bd3745dd8de50dcff6e3b4e585c7e3",
        "frozenPrefix": "23bb64a0ef89695a",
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
            row["bytesOk"] = len(data) == exp["bytes"]
            row["shaOk"] = digest == exp["sha256"]
            row["prefixOk"] = digest[:16] == exp["frozenPrefix"]
            row["ok"] = row["bytesOk"] and row["shaOk"] and row["prefixOk"]
        else:
            row["ok"] = False
        all_ok = all_ok and row["ok"]
        rows.append(row)

    if as_json:
        print(json.dumps({"result": "PASS" if all_ok else "FAIL", "pages": rows}, ensure_ascii=False, indent=2))
    else:
        for row in rows:
            if row["exists"]:
                print("%s  %s  bytes=%d  sha256=%s..." % (
                    "PASS" if row["ok"] else "FAIL", row["file"], row["bytes"], row["sha256"][:16]))
                if not row["ok"]:
                    print("      expected bytes=%d sha256=%s" % (
                        EXPECTED[os.path.basename(row["file"])]["bytes"],
                        EXPECTED[os.path.basename(row["file"])]["sha256"]))
            else:
                print("FAIL  %s  missing" % row["file"])
        print("RESULT: %s (%d/%d pages match the frozen rev60 bytes)" % (
            "PASS" if all_ok else "FAIL", sum(1 for r in rows if r["ok"]), len(rows)))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
