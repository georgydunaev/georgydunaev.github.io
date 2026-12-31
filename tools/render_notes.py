#!/usr/bin/env python3
"""Write research/*.html from research/*.md.   Run:  python3 tools/render_notes.py

Needs the package `markdown` (pip install markdown). The head of each page (its style) is kept from the page
that is there; the title, the navigation and the text are written new.
"""
import html
import re
import sys
from pathlib import Path

import markdown

NOTES = Path(__file__).resolve().parent.parent / "research"
MATH = re.compile(r"\$\$.+?\$\$|\$[^$\n]+\$", re.S)
CODE = re.compile(r"```.*?```|`[^`]+`", re.S)


def render(text):
    """HTML of a note. Formulas pass unchanged, because Markdown would read their backslashes as its own."""
    kept = []

    def keep(match):
        kept.append(match.group(0))
        return f"KEPTFORMULA{len(kept) - 1}END"

    parts, at = [], 0
    for code in CODE.finditer(text):
        parts += [MATH.sub(keep, text[at:code.start()]), code.group(0)]
        at = code.end()
    parts.append(MATH.sub(keep, text[at:]))
    body = markdown.markdown("".join(parts), extensions=["fenced_code", "toc", "sane_lists"])
    body = re.sub(r'(href="[^":]*)\.md"', r'\1.html"', body)
    return re.sub(r"KEPTFORMULA(\d+)END", lambda m: html.escape(kept[int(m.group(1))], quote=False), body)


def page(source):
    target = source.with_suffix(".html")
    text = source.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    head = target.read_text(encoding="utf-8").split("<body>")[0]
    head = re.sub(r"<title>.*?</title>", lambda _: f"<title>{html.escape(title)} | Georgy Dunaev</title>", head, flags=re.S)
    head = re.sub(r"<!--\s*(?:AUTO-)?GENERATED FILE.*?-->",
                  lambda _: f"<!--\n  GENERATED FILE, do not edit. Source: research/{source.name}\n"
                  "  Write it again: python3 tools/render_notes.py\n-->", head, count=1, flags=re.S)
    return target, f"""{head}<body>
  <div class="container">
    <div class="topbar">
      <div><a href="../">Georgy Dunaev</a></div>
      <div><a href="{source.name}">Source of this page</a></div>
    </div>
{render(text)}
  </div>
</body>
</html>
"""


if __name__ == "__main__":
    for source in sorted(NOTES.glob("*.md")):
        target, text = page(source)
        target.write_text(text, encoding="utf-8")
        print("written", target.relative_to(NOTES.parent), file=sys.stderr)
