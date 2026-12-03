#!/usr/bin/env python3
"""Build the single-file Compliance Workbench.

Reads src/shell.html and every tool in src/modules/, and writes
compliance-workbench-v<VERSION>.html next to this script. Standard library only.

    python3 build.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()

# tab key in the shell -> module file
MODULES = {
    "stig": "stig-comment-writer.html",
    "acas": "acas-report-reader.html",
}


def js_string(text: str) -> str:
    """A JSON string that is safe inside a <script> block.

    '</' and '<!--' would end or confuse the surrounding script element, so they
    are written with JSON escapes the browser turns back into the same characters.
    """
    s = json.dumps(text, ensure_ascii=False)
    s = s.replace("</", "<\\/").replace("<!--", "<\\u0021--")
    return s.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def main() -> int:
    if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
        sys.exit(f"VERSION file should look like 2.0.0, got {VERSION!r}")

    shell = (ROOT / "src" / "shell.html").read_text(encoding="utf-8")
    parts = []
    for key, name in MODULES.items():
        src = (ROOT / "src" / "modules" / name).read_text(encoding="utf-8")
        parts.append(f"\n  {json.dumps(key)}: {js_string(src)}")
    modules = "{" + ",".join(parts) + "\n}"

    for marker in ("/*@@MODULES@@*/", "@@VERSION@@"):
        if marker not in shell:
            sys.exit(f"shell.html is missing {marker}")
    out = shell.replace("/*@@MODULES@@*/", modules).replace("@@VERSION@@", VERSION)

    for old in ROOT.glob("compliance-workbench-v*.html"):
        old.unlink()
    dest = ROOT / f"compliance-workbench-v{VERSION}.html"
    dest.write_text(out, encoding="utf-8", newline="\n")
    print(f"wrote {dest.name} ({dest.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
