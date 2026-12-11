# Privacy — every claim on this site, and what backs it

The site says a small number of things. Each one is either enforced in a build or it is not
said at all. This page is the list.

| Claim on the site | What backs it | Where |
|---|---|---|
| **No ads** | a release fails if an ad SDK is in the APK's dex | `nijatva-qa/njqa.py` |
| **No tracking** | analytics and crash SDKs are on the same banned list | `nijatva-qa/njqa.py` |
| **No account** | no app has an account system; no `AUTHENTICATE_ACCOUNTS` permission | manifest of every app |
| **No telemetry** | no network code in the apps that do not need it; diagnostics stay on the device | each app's README |
| **Offline-first** | each app declares `network: none / on-demand / background` | `nijatva-suite/tools/index-policy.json` |
| **The declaration is true** | a build fails if an app declares `none` and asks for INTERNET | `njqa.py` |
| **Signed releases** | every APK is signed with the suite key; the index records the certificate | `nijatva-index` |
| **No binary in git** | CI fails on a committed `.apk`, `.aar`, `.jar`, `.jks` | `nijatva-design` validate workflow |

## What the site does not claim

It does **not** claim to replace Android. It does **not** claim to de-Google a phone in one
tap. It does **not** claim the apps are hardened against a state-level attacker or a rooted
device. Where a claim would be untrue, it is left out.

## What the site collects

Nothing. No analytics, no cookies, no fonts from a third party, no form. The pages are static
HTML built from `_build/apps_data.py` and served by GitHub Pages.

## If a claim is false

That is a bug, not a marketing problem. Open an issue at
[nijatva/.github](https://github.com/nijatva/.github/issues) or email the address in
[SECURITY.md](https://github.com/nijatva/.github/blob/main/SECURITY.md).
