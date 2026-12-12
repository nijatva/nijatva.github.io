# nijatva.github.io

The Nijatva website. Static HTML, generated from one Python file. No framework, no build
service, no analytics.

## Build

```bash
python3 _build/build.py
```

Writes every page, `sitemap.xml`, `robots.txt` and the search index. Commit the source **and**
the output — GitHub Pages serves the committed files.

## Structure

```
_build/apps_data.py     the only file you edit for app content
_build/build.py         the generator
_build/tokens.py        colours, shared with nijatva-design
apps/                   generated — do not edit by hand
index.html apps.html architecture.html developer.html search.html   generated
```

## Rules

| Rule | Why |
|---|---|
| Every claim must be enforced somewhere | see [PRIVACY.md](PRIVACY.md) |
| No third-party scripts, fonts or images | the page must work with the network off |
| Colours come from `_build/tokens.py` | same tokens as the apps |
| Say what is missing on each app page | see [CONTENT.md](CONTENT.md) |

## Pages

| File | What it is |
|---|---|
| `PRIVACY.md` | every claim, and what backs it |
| `FAQ.md` | the questions people actually ask |
| `CONTENT.md` | how to add or change an app page |
| `ARCHITECTURE.md` | how the suite fits together |

## Deploy

Push to `main`. GitHub Pages serves the repository root.

## Licence

Nijatva is free software: you can redistribute it and/or modify it under the terms of the
GNU General Public License as published by the Free Software Foundation, either version 3 of
the License, or (at your option) any later version.

It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even
the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
[LICENSE](LICENSE) file for the full text.
