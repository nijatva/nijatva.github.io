# Adding or changing an app page

The site is generated. Do not edit the HTML in `apps/` — it is overwritten on the next build.

## The one file that matters

`_build/apps_data.py` holds a list of `dict(...)` entries. One entry per app:

```python
dict(slug="notes", name="Notes", phase=1, size="S", status="shipped", tile="sand",
     summary="Notes with search, tags and local storage.",
     web="notes/", website="https://github.com/nijatva/nijatva-notes"),
```

| Field | What it does |
|---|---|
| `slug` | the page filename: `apps/<slug>.html` |
| `name` | title on the page and in the grid |
| `phase` | 0-3, which phase of the roadmap it belongs to |
| `size` | `S`, `M` or `L` — effort, not quality |
| `status` | `shipped`, `in-progress`, `planned` |
| `tile` | the colour tile used in the app grid |
| `summary` | one sentence, no marketing |
| `web` / `website` | where the "open" links point |

## After editing

```bash
python3 _build/build.py
```

That rewrites every page, the sitemap and `search.html`. Commit the source **and** the output.

## Rules

1. **No claim you cannot enforce.** If the page says "no tracking", the app must be scanned for
   tracking SDKs at release.
2. **Say what is missing.** An app page that hides its gaps is worse than no page.
3. **One sentence per app.** The summary is a description, not a pitch.
4. **No screenshots of an OS.** These are apps on Android, not a replacement OS.

## Removing an app

Delete its `dict(...)` entry, run the build, then delete the generated `apps/<slug>.html`.
The build stops linking to it on its own.
