#!/usr/bin/env python3
"""Insert Shim.load(this) at the start of onCreate(Bundle) in a smali file.

Usage: inject_call.py <Activity.smali>
Created 2026-12-23: dex-inject.yml referenced this tool but it never existed
in the repo, so the workflow always failed at the inject step.
"""
import re
import sys

CALL = "    invoke-static {p0}, Lcom/dsh/Shim;->load(Landroid/content/Context;)V"


def main():
    path = sys.argv[1]
    text = open(path, encoding="utf-8").read()
    if "Lcom/dsh/Shim;->load" in text:
        print("already injected:", path)
        return
    lines = text.split("\n")
    in_oncreate = False
    for i, line in enumerate(lines):
        if re.match(r"\.method .*onCreate\(Landroid/os/Bundle;\)V", line):
            in_oncreate = True
            continue
        if in_oncreate and re.match(r"\s*\.(locals|registers)\s+\d+", line):
            lines.insert(i + 1, CALL)
            open(path, "w", encoding="utf-8").write("\n".join(lines))
            print("injected Shim.load into onCreate:", path)
            return
        if in_oncreate and line.startswith(".end method"):
            break
    print("ERROR: onCreate(Bundle) with .locals/.registers not found in", path)
    sys.exit(1)


if __name__ == "__main__":
    main()
