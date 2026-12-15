#!/usr/bin/env python3
"""Create a draft paper page from an arXiv ID.

    python3 scripts/new_paper.py 2504.18720
    python3 scripts/new_paper.py 2504.18720 --slug appa --venue "NeurIPS 2025"
    python3 scripts/new_paper.py 2504.18720 --dry-run     # print, write nothing

Fetches title, authors, date, abstract and BibTeX from the arXiv API and writes
content/papers/<slug>/index.md with `draft: true`. Then:
  1. add a banner to the folder (banner.png/.webp, or banner.mp4 + banner.webp),
  2. write the TL;DR and the "How it works" bullets,
  3. preview with `hugo server -D`, remove `draft: true`, push.
Standard library only.
"""

import argparse
import json
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

API = "https://export.arxiv.org/api/query?id_list={}"
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
ROOT = Path(__file__).resolve().parent.parent
STOPWORDS = {"a", "an", "the", "of", "for", "and", "with", "from", "by", "on", "in", "to", "via", "as"}


def fetch(arxiv_id):
    req = urllib.request.Request(API.format(arxiv_id), headers={"User-Agent": "new-paper-script"})
    with urllib.request.urlopen(req, timeout=30) as r:
        root = ET.fromstring(r.read())
    entry = root.find("a:entry", NS)
    if entry is None or entry.find("a:title", NS) is None:
        sys.exit(f"arXiv ID {arxiv_id!r} not found.")
    text = lambda tag: " ".join((entry.findtext(tag, "", NS) or "").split())
    return {
        "id": re.sub(r"v\d+$", "", arxiv_id),
        "title": text("a:title"),
        "authors": [a.findtext("a:name", "", NS).strip() for a in entry.findall("a:author", NS)],
        "date": text("a:published")[:10],
        "abstract": text("a:summary"),
        "doi": text("arxiv:doi"),
        "journal": text("arxiv:journal_ref"),
    }


def ascii_words(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9]+", s.lower())


def make_slug(title):
    # "Appa: Bending weather..." -> "appa"; otherwise the first meaningful words.
    head = title.split(":")[0]
    if ":" in title and len(head.split()) <= 3:
        return "-".join(ascii_words(head))
    words = [w for w in ascii_words(title) if w not in STOPWORDS]
    return "-".join(words[:3])


def bibtex(p):
    last = ascii_words(p["authors"][0].split()[-1])[0]
    first = next(w for w in ascii_words(p["title"]) if w not in STOPWORDS)
    year = p["date"][:4]
    authors = " and ".join(
        f"{n.split()[-1]}, {' '.join(n.split()[:-1])}" if len(n.split()) > 1 else n for n in p["authors"]
    )
    fields = [
        ("title", p["title"]),
        ("author", authors),
        ("journal", f"arXiv preprint arXiv:{p['id']}"),
        ("year", year),
    ]
    if p["doi"]:
        fields.append(("doi", p["doi"]))
    body = ",\n".join(f"  {k:<7} = {{{v}}}" for k, v in fields)
    return f"@article{{{last}{year}{first},\n{body}\n}}"


def shorten(s, n=155):
    if len(s) <= n:
        return s
    return s[: n - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def q(s):
    """YAML double-quoted string (JSON strings are valid YAML)."""
    return json.dumps(s, ensure_ascii=False)


def render(p, venue):
    abstract = p["abstract"]
    first_sentence = re.split(r"(?<=[.!?])\s", abstract, maxsplit=1)[0]
    indent = lambda s: "\n".join("  " + line for line in s.splitlines())
    return f"""---
title: {q(p["title"])}
date: {p["date"]}
draft: true
tags: []  # e.g. ["diffusion models", "data assimilation"]
author: [{", ".join(q(a) for a in p["authors"])}]
venue: {q(venue or "arXiv preprint")}
arxiv: {q(p["id"])}
description: {q(shorten(first_sentence))}  # for search engines, < 155 characters
summary: {q(first_sentence)}  # TODO: one-sentence teaser for the publications list
cover:
  image: "banner.png"     # TODO: add it to this folder (or banner.webp)
  # video: "banner.mp4"   # optional animated banner, `image` is then its poster
  alt: "TODO"
  hiddenInSingle: false
links:
  - {{name: Paper, url: "https://arxiv.org/abs/{p["id"]}"}}
  # - {{name: Code, url: "https://github.com/..."}}
  # - {{name: Slides, url: "slides.pdf"}}  # file in this folder
bibtex: |
{indent(bibtex(p))}
showToc: false
---

## TL;DR

TODO: two sentences: the problem, and what we do about it.

## How it works

- **TODO.** Key idea 1.
- **TODO.** Key idea 2.
- **TODO.** Key result.

## Abstract

{abstract}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arxiv_id", help="e.g. 2504.18720")
    ap.add_argument("--slug", help="folder name (default: derived from the title)")
    ap.add_argument("--venue", help='e.g. "NeurIPS 2025" (default: "arXiv preprint")')
    ap.add_argument("--dry-run", action="store_true", help="print the page instead of writing it")
    args = ap.parse_args()

    arxiv_id = re.sub(r"^(https?://arxiv\.org/(abs|pdf)/|arxiv:)", "", args.arxiv_id.strip(), flags=re.I)
    paper = fetch(arxiv_id.removesuffix(".pdf"))
    page = render(paper, args.venue)
    slug = args.slug or make_slug(paper["title"])

    if args.dry_run:
        print(f"# would write content/papers/{slug}/index.md\n")
        print(page)
        return

    for existing in (ROOT / "content" / "papers").glob("*/index.md"):
        if f'"{paper["id"]}"' in existing.read_text():
            sys.exit(f"Already on the site: {existing.relative_to(ROOT)}")
    target = ROOT / "content" / "papers" / slug / "index.md"
    if target.exists():
        sys.exit(f"{target.relative_to(ROOT)} already exists; pick another --slug.")
    target.parent.mkdir(parents=True)
    target.write_text(page)
    print(f"Created {target.relative_to(ROOT)} (draft)")
    print(f"  {paper['title']}\n  {', '.join(paper['authors'])}")
    print("Next: add a banner, write the TL;DR and bullets, preview with `hugo server -D`.")


if __name__ == "__main__":
    main()
