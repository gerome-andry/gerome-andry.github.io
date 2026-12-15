---
# hugo new blog/<slug>/index.md  (re-enable "Blog" in config.yml with the first post)
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ time.Now.Format "2006-01-02" }}
draft: true
tags: []
author: ["Gérôme Andry"]
description: ""      # for search engines, < 155 characters
summary: ""          # teaser for the list page
# cover:
#   image: "banner.png"
#   alt: ""
#   hiddenInSingle: false
# math: true         # load KaTeX for $...$ formulas
showToc: false
---

