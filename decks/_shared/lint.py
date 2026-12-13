# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Lints over a built deck: release numbers, stray numbers, shape, count, pills, facts, text fit, and the corpus scans.

Pure functions over plain data, so tests/test_lint.py can exercise each rule.
"""
import re
import subprocess
import zipfile
from collections import Counter
from dataclasses import dataclass, field

from . import guard
from . import theme as T

RELEASE_PATTERNS = [
    re.compile(r"\bv?\d+\.\d+\.\d+"),
    re.compile(r"\bi\d{1,2}[a-z]?\b"),
    re.compile(r"\bv\d+\.\d+"),
    re.compile(r"(Rachana|Elements|Lake|API|Risk|Banking|R[uū]paka|Genomics|Tools|AI|Math|sample|kit|level|contract|release)\s+v?\d+(\.\d+)+"),
]
NUM_TOKEN = re.compile(r"(?<![A-Za-z\d.,])\d(?:[\d,]*\d)?(?:\.\d+)?%?")

TITLE_MAX = 90
BULLETS_MAX = 6
SLIDES_MIN, SLIDES_MAX = 12, 25


@dataclass
class ShapeRec:
    name: str
    text: str = ""
    min_pt: float = 99
    footer: bool = False
    overflow: bool = False


@dataclass
class SlideRec:
    kind: str                     # T S O C D R DR
    chapter: str = ""
    title: str = ""
    shapes: list = field(default_factory=list)
    notes: str = ""
    facts: list = field(default_factory=list)
    figs: list = field(default_factory=list)
    fig_tokens: list = field(default_factory=list)
    pills: list = field(default_factory=list)
    bullets: int = 0
    needs_facts: bool = False

    def body_text(self) -> str:
        return "\n".join(s.text for s in self.shapes if not s.footer)


def release_hits(text: str):
    """Return the release-number patterns found in `text` (position and the matched text)."""
    out = []
    for rx in RELEASE_PATTERNS:
        for m in rx.finditer(text):
            out.append((m.start(), m.group()))
    return out


def stray_numbers(text: str, fig_tokens, allowed):
    """Number tokens in `text` that are neither a figure's rendering nor in `allowed`."""
    have = Counter(fig_tokens)
    stray = []
    for tok in NUM_TOKEN.findall(text):
        if have[tok] > 0:
            have[tok] -= 1
        elif tok in allowed:
            continue
        else:
            stray.append(tok)
    return stray


def check_deck(recs, allowed_numbers, fact_ids_known, markers_needed_ok=True):
    """Return a list of error strings (empty when the deck passes)."""
    errs = []
    n = len(recs)
    if not (SLIDES_MIN <= n <= SLIDES_MAX):
        errs.append(f"slide count {n} is outside {SLIDES_MIN} to {SLIDES_MAX}")
    # shape: openers in order, last slide related
    openers = [r for r in recs if r.kind == "O"]
    names = [r.chapter for r in openers]
    order = [c for c in T.CHAPTER_NAMES if c in names]
    if names != order:
        errs.append(f"chapter openers out of order: {names}")
    if recs and recs[0].kind != "T":
        errs.append("first slide is not the title slide")
    if len(recs) > 1 and recs[1].kind != "S":
        errs.append("second slide is not the executive summary")
    if recs and recs[-1].kind not in ("R", "DR"):
        errs.append("last slide is not the related-documents slide")
    if names and names[-1] != "Appendix":
        errs.append("the Appendix opener is missing or not last")
    for i, r in enumerate(recs, 1):
        where = f"slide {i}"
        if r.kind == "O":
            if [s.name for s in r.shapes] != ["Chapter background", "Chapter watermark", "Chapter name"]:
                errs.append(f"{where}: opener must hold exactly Chapter background, Chapter watermark, Chapter name")
            texts = [s.text for s in r.shapes]
            if texts[0] != "" or texts[2] != r.chapter or texts[1] not in {num for num, _ in T.CHAPTERS}:
                errs.append(f"{where}: opener text is not just the name and the number")
        if len(r.title) > TITLE_MAX:
            errs.append(f"{where}: title is {len(r.title)} characters (max {TITLE_MAX})")
        if r.bullets > BULLETS_MAX:
            errs.append(f"{where}: {r.bullets} bullets (max {BULLETS_MAX})")
        for p in r.pills:
            if p not in T.PILLS:
                errs.append(f"{where}: pill '{p}' is not allowed")
        for s in r.shapes:
            if s.min_pt < T.PT_MIN:
                errs.append(f"{where}: text below {T.PT_MIN} pt in '{s.name}'")
            if s.overflow:
                errs.append(f"{where}: text in '{s.name}' is estimated to overflow its box")
        if r.needs_facts and not r.facts:
            errs.append(f"{where}: content slide names no fact")
        for fid in r.facts:
            if fid not in fact_ids_known:
                errs.append(f"{where}: unknown fact id {fid}")
        if r.kind != "O":
            for tok in stray_numbers(r.body_text(), r.fig_tokens, allowed_numbers):
                errs.append(f"{where}: number '{tok}' is not a register figure")
            for pos, hit in release_hits(r.body_text() + "\n" + r.notes):
                errs.append(f"{where}: release number pattern near character {pos}")
    return errs


def pptx_corpus(path: str) -> str:
    """Text of every slide, notes page and document property, and every alt text, of a pptx."""
    from lxml import etree
    parts = []
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not (name.startswith("ppt/slides/slide") or name.startswith("ppt/notesSlides/") or name.startswith("docProps/")):
                continue
            if not name.endswith(".xml"):
                continue
            root = etree.fromstring(z.read(name))
            for el in root.iter():
                if isinstance(el.tag, str):
                    if el.text and el.text.strip():
                        parts.append(el.text)
                    for k in ("descr", "title"):
                        if el.get(k):
                            parts.append(el.get(k))
    return "\n".join(parts)


def pdf_text(path: str) -> str:
    r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("pdftotext failed: " + r.stderr.strip()[:200])
    return r.stdout


def scan_corpus(text: str, label: str, release_allow=()):
    """Release-number and banned-term scans of one text. Reports positions, never the matched term."""
    errs = []
    for pos, hit in release_hits(text):
        if hit in release_allow:
            continue
        errs.append(f"{label}: release number pattern near character {pos}")
    for kind, pos in guard.scan_text(text):
        errs.append(f"{label}: {kind} near character {pos}")
    return errs


# --- text-fit estimate -------------------------------------------------------------------------

def est_lines(text: str, width_in: float, pt: float, mono: bool = False) -> int:
    per_line = max(1, int(width_in * 72 / (pt * (0.60 if mono else 0.52))))
    lines = 0
    for par in text.split("\n"):
        lines += max(1, -(-len(par) // per_line))
    return lines


def est_height(text: str, width_in: float, pt: float, mono: bool = False, spacing: float = 1.2) -> float:
    return est_lines(text, width_in, pt, mono) * pt * spacing / 72
