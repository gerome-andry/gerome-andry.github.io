# gerome-andry.github.io

Personal academic website, built with [Hugo](https://gohugo.io) and a customized [PaperMod](https://github.com/adityatelange/hugo-PaperMod) theme (vendored in `themes/`), adapted from [hugo-website](https://github.com/pmichaillat/hugo-website).
Every push to `main` is built and deployed to GitHub Pages by [`.github/workflows/hugo.yml`](.github/workflows/hugo.yml).

## Run locally

```bash
brew install hugo      # once
hugo server            # http://localhost:1313, live reload
hugo server -D         # also show drafts
```

## Add a paper

```bash
python3 scripts/new_paper.py 2504.18720               # arXiv ID or URL
python3 scripts/new_paper.py 2504.18720 --slug appa --venue "NeurIPS 2025"
```

This creates `content/papers/<slug>/index.md` as a draft, with title, authors, date, abstract and BibTeX filled in from arXiv. Then:

1. Put a banner in the folder: `banner.png`, or a short `banner.mp4` with a `banner.webp` poster (see below).
2. Write the TL;DR and the "How it works" bullets, and set `summary` (the teaser shown in the list).
3. Preview with `hugo server -D`, delete the `draft: true` line, push.

Papers without an arXiv ID: `hugo new papers/<slug>/index.md`.

Front matter used by the paper pages:

| Field | Effect |
|---|---|
| `venue` | Shown after the authors, e.g. "NeurIPS 2024" |
| `links` | Row of links under the banner; a file name refers to a file in the page folder |
| `bibtex` | Citation block at the end of the page, plus a "BibTeX" link |
| `cover.image`, `cover.video` | Banner in the list and on the page; `image` is the video's poster |
| `cover.thumb` | Optional thumbnail for the publications list (about 3:2); otherwise the banner is cropped |
| `summary` | Teaser in the publications list |
| `math: true` | Loads KaTeX for `$...$` formulas on that page |

## Media tips

Prefer short MP4 videos to GIFs (typically 20–50× smaller). With [ffmpeg](https://ffmpeg.org):

```bash
ffmpeg -i anim.gif -movflags +faststart -pix_fmt yuv420p \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf 26 -an banner.mp4
ffmpeg -i anim.gif -frames:v 1 banner.webp          # poster frame
```

PNG and JPG images in a page folder are converted to WebP automatically at build time.

## Layout overrides

Theme files are overridden in `layouts/` and `assets/css/`. The site-specific additions:

- `layouts/partials/cover.html`: video banners, WebP covers
- `layouts/partials/paper_links.html`, `paper_citation.html`: links row and BibTeX block from front matter
- `layouts/_default/_markup/render-image.html`: WebP and dimensions for Markdown images
- `layouts/shortcodes/video.html`: `{{< video src="x.mp4" poster="x.webp" caption="..." >}}`
- `assets/css/extended/media.css`: styles for the above

## License

MIT, see [LICENSE.md](LICENSE.md).
