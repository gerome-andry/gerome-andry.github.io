---
# For arXiv papers, prefer: python3 scripts/new_paper.py <arxiv-id>
# Otherwise: hugo new papers/<slug>/index.md
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ time.Now.Format "2006-01-02" }}
draft: true
tags: []
author: ["Gérôme Andry"]
venue: ""            # e.g. "NeurIPS 2025", shown in the meta line
description: ""      # for search engines, < 155 characters
summary: ""          # one-sentence teaser for the publications list
cover:
  image: "banner.png"     # in this folder
  # thumb: "thumb.png"    # optional crop for the publications list (about 3:2)
  # video: "banner.mp4"   # optional animated banner, `image` is then its poster
  alt: ""
  # caption: ""
  hiddenInSingle: false
links:
  - {name: Paper, url: ""}
  # - {name: Code, url: "https://github.com/..."}
  # - {name: Slides, url: "slides.pdf"}  # file in this folder
bibtex: |
  @article{key,
  }
showToc: false
---

## TL;DR

Two sentences: the problem, and what we do about it.

## How it works

- **Key idea 1.**
- **Key idea 2.**
- **Key result.**

## Abstract

