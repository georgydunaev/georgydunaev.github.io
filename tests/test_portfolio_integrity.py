#!/usr/bin/env python3
"""The structure of the site: old addresses lead to a page, and the pages say what they must.

Run:  python3 tests/test_portfolio_integrity.py
"""

import re
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent

# Address that stays for old links -> where it leads.
MOVED = {
    "portfolio_ai.html": "./",
    "ai.html": "./",
    "ai_version.html": "./",
    "antivibecoding.html": "./",
    "classic.html": "./#everything",
    "aboutme.html": "./#everything",
    "hub.html": "./links.html",
    "yoneda_ai.html": "https://obeliskproofassistant.github.io/yoneda_ai.html",
    "interactive_diagrams.html": "https://obeliskproofassistant.github.io/yoneda_ai.html",
    "research/tagged_pairs_regularity.html": "https://obeliskproofassistant.github.io/docs/DUNAEV_PAIRS.html",
    "research/formula_as_type_vs_proof_term_mk_nbg.html":
        "https://obeliskproofassistant.github.io/docs/FORMULAS_AS_TYPES.html",
}
PAGES = ["index.html", "links.html", "business_card.html"]


def read(name):
    return (REPO_DIR / name).read_text(encoding="utf-8")


class TestSite(unittest.TestCase):
    def test_moved_pages_lead_on(self):
        for name, target in MOVED.items():
            with self.subTest(page=name):
                self.assertIn(f'content="0; url={target}"', read(name))

    def test_no_page_links_to_a_moved_one(self):
        for name in PAGES:
            links = re.findall(r'href="([^"]+)"', read(name))
            for link in links:
                with self.subTest(page=name, link=link):
                    self.assertNotIn(link.split("#")[0].removeprefix("./"), MOVED)

    def test_first_page_leads_to_the_others(self):
        for name in PAGES[1:]:
            self.assertIn(f'href="{name}"', read("index.html"))

    def test_degree_not_finished_is_called_so(self):
        self.assertIn("Candidate", read("business_card.html"))
        self.assertIn("Expected 2027", read("index.html"))


if __name__ == "__main__":
    unittest.main()
