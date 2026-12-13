#!/usr/bin/env python3
"""Write llms.txt from the GitHub API, so the facts on it cannot drift.

    python3 tools/gen_llms.py            # write llms.txt in the repository root

Why this file exists: a reviewer, human or model, usually reads the website and nothing else.
The website lists 28 app names, so the reasonable conclusion is "mostly planned". The code is
in 41 repositories and most of it is real. llms.txt states what is measurable, with a URL per
claim, so the conclusion can be checked rather than guessed.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

WHAT = {
    "photos": "Photo library: on-device labelling, albums, vault, trash",
    "browser": "WebView browser: containers, tracker blocking, reader mode",
    "camera": "Camera2: manual controls, RAW, night stacking, panorama",
    "ai": "Assistant with a local model bridge",
    "video-player": "Media3 local video playback",
    "launcher": "Home screen: drawer, search, widgets, folders, dock, QuickShade",
    "file": "File manager: tree, ZIP, media, text editor, app manager",
    "music-player": "Offline audio player",
    "notes": "Markdown notes, encrypted vault, publishes to the hub",
    "keyboard": "IME with Hinglish transliteration and a learned word store",
    "settings": "The suite's control panel",
    "clock": "World clock, alarms, timer, stopwatch",
    "tasks": "Task list with dates and reminders",
    "calendar": "Month grid, day list, events",
    "expenses": "Ledger in integer paise, month total, CSV",
    "pdf": "PDF viewer on the platform PdfRenderer",
    "qr": "QR generation with ZXing core",
    "recorder": "Microphone capture, list, playback",
    "rss": "Feed reader, network only on demand",
    "contacts": "Contacts with VCF import and export",
    "dialer": "Phone app with call log",
    "messages": "SMS with categories and OTP detection",
    "photo-editor": "Crop, adjust, filter",
    "calc": "Calculator with history and unit conversion",
    "gallery": "Superseded by photos; archived",
    "translate": "On-device translation for Indian languages",
    "appstore": "Installs from a signed index after verifying the APK",
    "hub": "Local search index behind a signature permission",
    "unisearch": "Search provider across the suite",
    "vault": "Empty repository; the vault code currently lives in notes",
    "sampark": "Empty repository; design spec and prototype only",
    "core": "Shared library: signature UI kit, IPC contract, logging",
    "design": "Design tokens 1.2.0, icons, contrast check",
    "suite": "App index and release policy",
    "qa": "APK scanning, permission policy, crash grouping",
    "templates": "The project template every new app starts from",
    "interop-tests": "Cross-app contract tests",
    "index": "The signed app index",
    "appstore-catalog": "The catalogue the index is built from",
    "web-store": "Userscripts for the browser",
    "reader-engine": "Article extraction",
    "Nijatva-WorkSpace": "Work profile and device-owner setup",
}


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], capture_output=True, text=True).stdout.strip()


def num(text: str) -> int:
    try:
        return int(text)
    except ValueError:
        return 0


def measure() -> dict:
    names = [r for r in gh("api", "orgs/nijatva/repos?per_page=100", "--jq", ".[].name").split()
             if r.startswith("nijatva-")]
    out = {}
    for repo in sorted(names):
        raw = gh("api", f"repos/nijatva/{repo}/languages")
        try:
            langs = json.loads(raw) if raw.startswith("{") else {}
        except json.JSONDecodeError:
            langs = {}
        total = sum(langs.values()) or 0
        top = max(langs.items(), key=lambda kv: kv[1]) if langs else ("-", 0)
        last = gh("api", f"repos/nijatva/{repo}/commits?per_page=1", "--jq",
                  ".[0].commit.author.date[:10]") or "-"
        out[repo.replace("nijatva-", "")] = dict(
            files=num(gh("api", f"repos/nijatva/{repo}/git/trees/main?recursive=1", "--jq",
                         '[.tree[]|select(.type=="blob")]|length')),
            kb=round(total / 1024),
            lang=top[0],
            lang_kb=round(top[1] / 1024),
            last=last if last.startswith("2") else "-",
            release=gh("api", f"repos/nijatva/{repo}/releases?per_page=1", "--jq",
                       ".[0].tag_name // empty") or "",
        )
    return out


def main() -> int:
    data = measure()
    if not data:
        print("gen_llms: nothing measured; is gh authenticated?", file=sys.stderr)
        return 2

    out: list[str] = []
    add = out.append

    add("# Nijatva")
    add("")
    add("> A suite of Android apps built to work without a Google account, without ads, and")
    add("> without a network connection wherever the feature allows it. Not a ROM. A set of")
    add("> ordinary APKs plus a shared design system, a local search index, and one signing key.")
    add("")
    add("Every number below was read from the GitHub API, not written by hand. If a repository")
    add("is listed with files and a size, the code exists and can be read at the URL given.")
    add("")
    add("## Measured totals")
    add("")
    add(f"- Repositories: {len(data)}")
    add(f"- Files tracked: {sum(v['files'] for v in data.values())}")
    add(f"- Code: about {sum(v['kb'] for v in data.values()) // 1024} MB")
    add(f"- Repositories with a release: {sum(1 for v in data.values() if v['release'])}")
    add(f"- Empty repositories: {sum(1 for v in data.values() if v['files'] == 0)}")
    add("")
    add("## Apps with code")
    add("")
    for slug in sorted(data, key=lambda s: -data[s]["files"]):
        v = data[slug]
        if v["files"] < 5:
            continue
        add(f"- {slug} — {WHAT.get(slug, '')}")
        add(f"  https://github.com/nijatva/nijatva-{slug} · {v['lang']} {v['lang_kb']} KB · "
            f"{v['files']} files · last commit {v['last']} · {v['release'] or 'no release yet'}")
    add("")
    add("## Empty or nearly empty repositories")
    add("")
    for slug in sorted(data):
        if data[slug]["files"] < 5:
            add(f"- {slug} — {data[slug]['files']} files. {WHAT.get(slug, '')}")
    add("")
    add("## What this suite claims, and what enforces it")
    add("")
    add("- No ads, no analytics. A Gradle guard fails the build on a GMS, Firebase, AdMob or")
    add("  analytics artefact.")
    add("- Permissions stay in their class. CI fails if a manifest asks for anything outside")
    add("  its declared class. See nijatva-qa.")
    add("- One signature. The build refuses to make a release without the suite key.")
    add("- One palette. Colours come from nijatva-design tokens 1.2.0, and a contrast check")
    add("  fails the build below 4.5:1.")
    add("- Search across apps. nijatva-hub is a local index behind a signature permission.")
    add("")
    add("## What is not true")
    add("")
    add("- This is not an operating system and does not replace Android.")
    add("- Lock screen replacement, Wi-Fi and Bluetooth toggles, app freezing and battery")
    add("  health are not possible for an ordinary APK.")
    add("- Most apps are not on a store yet. The index carries the ones that passed the release")
    add("  check; its current contents are the honest count.")
    add("")
    add("## Where to look")
    add("")
    add("- Website: https://nijatva.github.io")
    add("- Store index: https://github.com/nijatva/nijatva-suite/blob/main/index-v1.json")
    add("- Design tokens: https://github.com/nijatva/nijatva-design/blob/main/tokens/tokens.json")
    add("- Policy: https://github.com/nijatva/nijatva-qa/blob/main/njqa.py")
    add("- Licence: GPL-3.0-or-later, in every repository")
    add("")

    target = Path(__file__).resolve().parent.parent / "llms.txt"
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"gen_llms: wrote {target} ({len(out)} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
