<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
# Drishti publications

Decks, articles and posts about the Drishti platform and its products, with the sources that build them.

| Folder | What |
|---|---|
| `decks/<deck>/` | one deck: its build script, the `.pptx` and the `.pdf` |
| `articles/medium/` | the Medium articles: the updated edition of the GenUI one (Markdown source, the HTML to paste, `img/` with its five diagrams and their sources) and `DRAFT-` articles not yet published |
| `posts/linkedin/` | the LinkedIn posts (Markdown source); `DRAFT-` posts are not yet published |

The decks: Platform Overview (`platform-overview`), Risk and Banking VaR (`risk-and-banking-var`), Drishti on AWS (`drishti-on-aws`), Rachana and Sutra
(`rachana-and-sutra`), Elements (`elements`), Lake (`lake`), API (`api`), Math (`math`), Rupaka (`rupaka`), Genomics (`genomics`) and the GenUI sample
(`genui-sample`).

Build one deck or all, with an interpreter that has `python-pptx` and Pillow (LibreOffice makes the PDF): `python decks/build.py <deck>` or
`python decks/build.py --all`; `--check-only` runs the checks and writes nothing. Claims are checked at the release tags and commits listed in
`decks/_shared/sources.py`, in the clones under `DRISHTI_PLATFORM_HOME`. The article HTML is made with `python articles/build.py`.

Every deck is built from its script, so it can be rebuilt when the products change. Decks are arranged in chapters, carry no release
numbers, and footnote every estimated figure.

This repository describes the products; it is not one. Product versions are in the index repository's `COMPATIBILITY.md`.

<sub>Proprietary software. © 2026 Ashutosh Sinha. All rights reserved.</sub>
