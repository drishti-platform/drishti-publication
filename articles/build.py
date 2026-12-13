# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Articles and posts: a fixed Markdown subset to HTML, word and character limits, and the figure check.

    python articles/build.py [--check-only]

Standard library only (the figure check imports the deck register, which reads the product tags with git).
The Markdown subset: headings, paragraphs, bold, italic, inline code, links, bullet and numbered lists, block quotes,
fenced code and images. An article is written inside that subset.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADER_MD = "<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->"

POST_LIMIT = 1300
WORDS_MIN, WORDS_MAX = 1800, 2500

# Each article names the register figures it shows. Every number in the text must come from those figures
# (or ALLOWED); every named figure must appear in the text and verify at its product tag.
ARTICLES = {
    "articles/medium/2026-12-a-figure-that-explains-itself.md": {
        "figures_used": [
            "F-RA-MCP-TOOLS", "F-LK-STORES", "F-VAR-SCENARIOS", "F-VAR-CONF-99", "F-VAR-HAND-VAR", "F-VAR-HAND-ES", "F-VAR-HAND-C1", "F-VAR-HAND-C2",
            "F-SM-EXAMPLE", "F-SM-STD", "F-SM-LOSSES", "F-VAR-BANK", "F-PV-VAR", "F-PV-GAP-PCT", "F-GN-SHOWCASE",
            "F-BM-MACHINE", "F-BM-PIVOT-ROWS", "F-BM-HEAP-CAP", "F-BM-PIVOT-COLD", "F-BM-PIVOT-WARM", "F-BM-PEAK-RSS",
            "F-BM-GRID-ROWS", "F-BM-GRID-FRAME-MED", "F-BM-GRID-FRAME-P99", "F-BM-GRID-HEAP", "F-LK-CASES",
        ],
        "allowed_numbers": ["80%"],
    },
}
POSTS = ["posts/linkedin/2026-12-drishti-platform.md"]


# -- Markdown subset -> HTML ---------------------------------------------------------------------------------
def _inline(text):
    """Escape, then apply inline code, images, links, bold and italic (in that order)."""
    codes = []

    def keep(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return "\x00%d\x00" % (len(codes) - 1)

    text = re.sub(r"`([^`]+)`", keep, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: '<img src="%s" alt="%s">' % (html.escape(m.group(2), True), html.escape(m.group(1), True)), text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: '<a href="%s">%s</a>' % (html.escape(m.group(2), True), m.group(1)), text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def strip_header(md):
    lines = md.splitlines()
    if lines and lines[0].strip() == HEADER_MD:
        lines = lines[1:]
    return "\n".join(lines).lstrip("\n")


def md_to_html_body(md):
    out, para, lines, i = [], [], strip_header(md).splitlines(), 0

    def flush():
        if para:
            out.append("<p>" + _inline(" ".join(s.strip() for s in para)) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            flush()
            lang = ln.strip()[3:].strip()
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            cls = ' class="language-%s"' % html.escape(lang, True) if lang else ""
            out.append("<pre><code%s>%s</code></pre>" % (cls, html.escape("\n".join(code), quote=False)))
            i += 1
            continue
        m = re.match(r"(#{1,4})\s+(.*)$", ln)
        if m:
            flush()
            n = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (n, _inline(m.group(2).strip()), n))
            i += 1
            continue
        if re.match(r"\s*>", ln):
            flush()
            quote = []
            while i < len(lines) and re.match(r"\s*>", lines[i]):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + "".join("<p>%s</p>" % _inline(p) for p in " ".join(quote).split("  ") if p.strip()) + "</blockquote>")
            continue
        m = re.match(r"\s*([-*]|\d+\.)\s+(.*)$", ln)
        if m:
            flush()
            ordered = m.group(1)[0].isdigit()
            items = []
            while i < len(lines):
                mm = re.match(r"\s*([-*]|\d+\.)\s+(.*)$", lines[i])
                if not mm or mm.group(1)[0].isdigit() != ordered:
                    break
                items.append(mm.group(2))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % _inline(t) for t in items), tag))
            continue
        if re.fullmatch(r"-{3,}", ln.strip()):
            flush()
            out.append("<hr>")
            i += 1
            continue
        if not ln.strip():
            flush()
        else:
            para.append(ln)
        i += 1
    flush()
    return "\n".join(out)


def md_to_html(md, title):
    body = md_to_html_body(md)
    return ("<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->\n<!DOCTYPE html>\n"
            '<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n</head>\n<body>\n%s\n</body>\n</html>\n'
            % (html.escape(title, quote=False), body))


# -- Checks ----------------------------------------------------------------------------------------------------
def prose(md):
    """The text a reader sees: no header, no fenced code, no link targets, no image sources."""
    text = strip_header(md)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return text


def word_count(md):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,%\-−]*", prose(md)))


def title_of(md):
    for ln in strip_header(md).splitlines():
        if ln.startswith("# "):
            return ln[2:].strip()
    return "Article"


def _decks():
    sys.path.insert(0, os.path.join(ROOT, "decks"))
    from _shared import figures, lint
    return figures, lint


def check_text_release(text, label, problems):
    _, lint = _decks()
    for pos, hit in lint.release_hits(prose(text) + "\n" + text):
        problems.append("%s: release-number pattern '%s'" % (label, hit))


def check_post(rel, problems):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        md = fh.read()
    body = strip_header(md).strip()
    if len(body) > POST_LIMIT:
        problems.append("%s: %d characters, limit %d" % (rel, len(body), POST_LIMIT))
    check_text_release(md, rel, problems)
    return len(body)


def check_article(rel, spec, problems):
    figures, lint = _decks()
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        md = fh.read()
    words = word_count(md)
    if not WORDS_MIN <= words <= WORDS_MAX:
        problems.append("%s: %d words, allowed %d to %d" % (rel, words, WORDS_MIN, WORDS_MAX))
    ids = spec["figures_used"]
    for msg in figures.verify_all(ids):
        problems.append("%s: %s" % (rel, msg))
    text = prose(md)
    allowed = set(spec.get("allowed_numbers", []))
    shown = set()
    for fid in ids:
        disp = figures.fig(fid).display
        shown.update(lint.NUM_TOKEN.findall(disp))
        if disp not in text:
            problems.append("%s: figure %s ('%s') is not in the text" % (rel, fid, disp))
    for tok in lint.NUM_TOKEN.findall(text):
        if tok not in shown and tok not in allowed:
            problems.append("%s: number '%s' is not from a register figure" % (rel, tok))
    check_text_release(md, rel, problems)
    return words, len(ids)


def main(argv):
    problems, lines, builds = [], [], []
    for rel in POSTS:
        n = check_post(rel, problems)
        lines.append("%s: %d characters (limit %d)" % (rel, n, POST_LIMIT))
    for rel, spec in ARTICLES.items():
        words, nfig = check_article(rel, spec, problems)
        lines.append("%s: %d words, %d figures verified" % (rel, words, nfig))
        builds.append(rel)
    for ln in lines:
        print(ln)
    if problems:
        for p in problems:
            print("FAILED: " + p)
        return 1
    if "--check-only" in argv:
        return 0
    for rel in builds:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            md = fh.read()
        target = os.path.join(ROOT, rel[:-3] + ".html")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(md_to_html(md, title_of(md)))
        print("built " + rel[:-3] + ".html")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
