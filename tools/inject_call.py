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
    # No onCreate override: synthesize one that loads Shim then calls super.
    m = re.search(r"^\.super\s+(L[^;]+;)", text, re.M)
    if not m:
        print("ERROR: no .super found in", path)
        sys.exit(1)
    super_cls = m.group(1)
    method = (
        "\n.method protected onCreate(Landroid/os/Bundle;)V\n"
        "    .locals 0\n"
        + CALL + "\n"
        "    invoke-super {p0, p1}, " + super_cls + "->onCreate(Landroid/os/Bundle;)V\n"
        "    return-void\n"
        ".end method\n"
    )
    open(path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n" + method)
    print("synthesized onCreate with Shim.load:", path)


if __name__ == "__main__":
    main()
