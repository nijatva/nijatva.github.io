#!/usr/bin/env python3
"""remove-three-apps.py — Gallery, Drive aur Browser Mini X ko suite se hatao.

Gallery ka repo hai, Drive aur Mini X ke repos pehle se nahi hain. Teen jagah
reference bachte hain: apps_data.py (website ka source), apps.json (core ka
registry), aur generated HTML pages.

    python remove-three-apps.py <repo-root>

Dobara chalane pe kuch nahi badalta.
"""
import json
import re
import sys
from pathlib import Path

# slug, aur package/repo naam
DROP = {
    "gallery": {"repo": "nijatva-gallery", "package": "com.nijatva.gallery"},
    "drive":   {"repo": "nijatva-drive",   "package": "com.nijatva.drive"},
    "minix":   {"repo": "nijatva-minix",   "package": "com.nijatva.minix"},
}


def drop_dict_entries(text: str) -> tuple[str, list[str]]:
    """Remove whole `dict(slug="x", ...),` blocks by matching parentheses."""
    removed = []
    for slug in DROP:
        while True:
            m = re.search(rf'dict\(slug="{slug}"', text)
            if not m:
                break
            start = m.start()
            depth = 0
            i = m.end() - len('dict(') + 4  # position of '(' after dict
            i = text.index('(', start)
            while i < len(text):
                if text[i] == '(':
                    depth += 1
                elif text[i] == ')':
                    depth -= 1
                    if depth == 0:
                        break
                i += 1
            end = i + 1
            # eat the trailing comma and newline
            while end < len(text) and text[end] in ", \n\t":
                end += 1
            text = text[:start] + text[end:]
            removed.append(slug)
    return text, removed


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"not a folder: {root}", file=sys.stderr)
        return 2
    changed = []

    # 1. website source
    src = root / "_build" / "apps_data.py"
    if src.exists():
        t = src.read_text(encoding="utf-8")
        new, removed = drop_dict_entries(t)
        if removed:
            src.write_text(new, encoding="utf-8")
            changed.append(f"_build/apps_data.py (dropped {', '.join(sorted(set(removed)))})")

    # 2. generated pages
    for slug in DROP:
        p = root / "apps" / f"{slug}.html"
        if p.exists():
            p.unlink()
            changed.append(f"apps/{slug}.html (deleted)")

    # 3. core registry
    apps = root / "tools" / "apps.json"
    if apps.exists():
        data = json.loads(apps.read_text(encoding="utf-8"))
        key = "apps" if isinstance(data, dict) and "apps" in data else None
        rows = data[key] if key else data
        if isinstance(rows, list):
            before = len(rows)
            rows = [r for r in rows if str(r.get("repo", "")) not in
                    {v["repo"] for v in DROP.values()}]
            if len(rows) != before:
                if key:
                    data[key] = rows
                else:
                    data = rows
                apps.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
                changed.append(f"tools/apps.json ({before - len(rows)} entries removed)")

    print(f"{root.name}: {len(changed)} change(s)")
    for c in changed:
        print("  ", c)

    # 4. leftovers worth a look
    left = []
    for f in root.rglob("*"):
        if f.is_file() and ".git" not in f.parts and f.suffix in {".py", ".html", ".json", ".md"}:
            try:
                body = f.read_text(encoding="utf-8", errors="surrogateescape")
            except OSError:
                continue
            for slug in DROP:
                if re.search(rf"\b{slug}\b", body, re.I):
                    left.append(f"{f.relative_to(root)} -> {slug}")
    if left:
        print("manual review:")
        for l in sorted(set(left))[:20]:
            print("  ", l)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
