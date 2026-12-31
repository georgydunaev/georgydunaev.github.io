# Project Development Context (`georgydunaev.github.io`)

> **Tier 0 Global Ruleset**: Read `/botworkspace/AGENTS.md` and `/botworkspace/FACTBOOK.md` first. Do not duplicate global rules here.

## Repository Scope & Boundaries
- **Personal Academic & Research Portal (`index.html`, `aboutme.html`, `portfolio_ai.html`, `classic.html`, `business_card.html`, `yoneda_ai.html`; `antivibecoding.html` is hidden: noindex, no links, not in sitemap, feed, search or llms.txt, operator 2026-12-09)**: Check `aboutme.html.dev.md` before editing `aboutme.html` (preserves `‼️` on cross-site links to `obeliskproofassistant.github.io`).
- **Rendered Research Notes (`research/*.html`)**: Generated from `research/*.md` via `python3 /botworkspace/tools/render_site_markdown.py` so visitors view formatted documents rather than raw markdown source.

## The first page (`index.html`)
- The first page of the site since 2026-12-31 (decision of the operator). `portfolio_ai.html`, `ai.html` and `ai_version.html` only lead to it; the classic page is `classic.html`, which frames `aboutme.html`.
- Written for employers: every claim is backed by `CV_EN.pdf`, a public repository or the Obelisk site, and says no more than they do.
- It states plainly which part of Obelisk is written by AI agents.
- It loads nothing from other servers (no web fonts) and can be read without JavaScript.

## Verification Commands
```bash
python3 /botworkspace/georgydunaev.github.io/tools/check_html_links.py
python3 /botworkspace/georgydunaev.github.io/tools/validate_html5.py
```
