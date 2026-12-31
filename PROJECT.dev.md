# Project Development Context (`georgydunaev.github.io`)

> **Tier 0 Global Ruleset**: Read `/botworkspace/AGENTS.md` and `/botworkspace/FACTBOOK.md` first. Do not duplicate global rules here.

## Repository Scope & Boundaries
- **Three pages:** `index.html` (for employers; its section `everything` is the long list of PDFs, publications and projects that the operator wants there, 2026-12-31), `links.html` (the address of the QR codes) and `business_card.html`.
- **Old addresses** only lead on; `tests/test_portfolio_integrity.py` lists them with their targets. Do not delete them.
- **Mathematics about Obelisk** belongs on obeliskproofassistant.github.io, not here (operator, 2026-12-31).
- **`antivibecoding.html` is hidden:** noindex, no links, not in sitemap, feed or llms.txt (operator, 2026-12-09).

## The first page (`index.html`)
- The first page of the site since 2026-12-31 (decision of the operator).
- Written for employers: every claim is backed by `CV_EN.pdf`, a public repository or the Obelisk site, and says no more than they do.
- It states plainly which part of Obelisk is written by AI agents.
- It loads nothing from other servers (no web fonts) and can be read without JavaScript.

## Verification Commands
```bash
python3 /botworkspace/georgydunaev.github.io/tools/check_html_links.py
python3 /botworkspace/georgydunaev.github.io/tools/validate_html5.py
```
