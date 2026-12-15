"""Shared bilingual source, paths and citation metadata."""

import json
import sys

from bibliography import P, refs

EN = "--en" in sys.argv
doc = "N25H_paper_en" if EN else "N25H_paper_ko"
figdir = "figures/en" if EN else "figures"
pages = json.loads(
    (P / "source" / ("manuscript_en.json" if EN else "manuscript.json")).read_text(
        encoding="utf-8"
    )
)
if EN:
    refs[-1]["venue"] = "Stage 2, accessed 14 December 2026"
