# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Build one deck, or all: facts, figures, slides, lints, pptx, PDF, scans, figures.json.

    <python> decks/build.py <deck> | --all [--no-pdf] [--check-only]

The interpreter is the one that has python-pptx (see the plan); no interpreter path is written into any file.
There is no flag that skips the source check.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

try:
    import pptx  # noqa: F401
    import PIL  # noqa: F401
except ImportError:
    sys.stderr.write("python-pptx and Pillow are needed: run this with the interpreter that has them.\n")
    sys.exit(2)

from _shared import figures as FG  # noqa: E402
from _shared import lint as L  # noqa: E402
from _shared import pdf as PDF  # noqa: E402
from _shared import slides as SL  # noqa: E402
from _shared import sources as S  # noqa: E402
from _shared import theme as T  # noqa: E402

FIG_RX = re.compile(r"\{fig:([A-Z0-9-]+)\}")


def load(deck: str):
    path = os.path.join(HERE, deck, "deck.py")
    if not os.path.exists(path):
        raise SystemExit(f"no such deck: {deck}")
    spec = importlib.util.spec_from_file_location("deck_" + deck.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, path


def fail(msgs, deck):
    for m in msgs:
        sys.stderr.write(f"[{deck}] {m}\n")
    sys.stderr.write(f"[{deck}] FAILED: {len(msgs)} problem(s); nothing written\n")
    return 1


def build_deck(deck: str, pdf=True, check_only=False) -> int:
    mod, path = load(deck)
    meta = dict(mod.DECK)
    meta["facts"] = {f.id: f for f in mod.FACTS}
    meta["colour"] = T.DECK_COLOURS[deck]
    outdir = os.path.join(HERE, deck)

    # 1. facts
    bad = S.verify_facts(mod.FACTS)
    print(f"{len(mod.FACTS) - len(bad)} facts verified, {len(bad)} failed")
    if bad:
        return fail(bad, deck)

    # 2. figures (every placeholder in the deck script)
    src = open(path, encoding="utf-8").read()
    ids = sorted(set(FIG_RX.findall(src)))
    unknown = [i for i in ids if i not in FG.FIGURES]
    if unknown:
        return fail([f"figure {i} is not in the register" for i in unknown], deck)
    bad = FG.verify_all(ids)
    print(f"{len(ids) - len(bad)} figures verified, {len(bad)} failed")
    if bad:
        return fail(bad, deck)

    # 3. slides
    d = SL.Deck(meta)
    mod.build(d)
    # 4. lints
    late = [i for i in d.used_figs if i not in ids]
    bad = FG.verify_all(late)
    if bad:
        return fail(bad, deck)
    if late:
        print(f"{len(late)} more figures verified (used through the register's own rows), 0 failed")
    errs = L.check_deck(d.records(), set(meta.get("allowed_numbers", [])), set(meta["facts"]))
    
    marked = [i for i in d.used_figs if FG.FIGURES[i].marked]
    if marked and not any(r.kind in ("D", "DR") for r in d.records()):
        errs.append("a derived figure is used but the deck has no derivation slide")
    unused = [f.id for f in mod.FACTS if not any(f.id in r.facts for r in d.records())]
    errs += [f"fact {i} is declared but no slide uses it" for i in unused]
    print(f"slides: {len(d.records())}")
    if errs:
        return fail(errs, deck)
    if check_only:
        print("checks passed (no files written)")
        return 0

    # 5. save
    pptx_path = os.path.join(outdir, meta["stem"] + ".pptx")
    d.save(pptx_path)
    errs = L.scan_corpus(L.pptx_corpus(pptx_path), "pptx", release_allow=meta.get("release_allow", ()))
    pdf_path = ""
    if not errs and pdf:
        # 6. pdf
        pdf_path = PDF.to_pdf(pptx_path, outdir)
        pages = PDF.page_count(pdf_path)
        print(f"PDF pages: {pages}")
        if pages != len(d.records()):
            errs.append(f"PDF has {pages} pages, deck has {len(d.records())} slides")
        # 7. scans
        errs += L.scan_corpus(L.pdf_text(pdf_path), "pdf", release_allow=meta.get("release_allow", ()))
    if errs:
        for p in (pptx_path, pdf_path):
            if p and os.path.exists(p):
                os.remove(p)
        return fail(errs, deck)

    # 8. figures.json
    rows = []
    for fid in d.used_figs:
        f = FG.FIGURES[fid]
        rows.append({"id": f.id, "display": f.display, "source": f.code, "path": f.path,
                     "line": f.line if isinstance(f.line, int) else list(f.line),
                     "blob": S.blob_id(f.code, f.path), "check": f.kind + ("+count" if f.count else "")})
    with open(os.path.join(outdir, "figures.json"), "w", encoding="utf-8") as fh:
        json.dump({"_copyright": "Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.", "figures": rows},
                  fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"built {os.path.relpath(pptx_path, os.path.dirname(HERE))}")
    return 0


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    decks = sorted(k for k in T.DECK_COLOURS if os.path.exists(os.path.join(HERE, k, "deck.py"))) if "--all" in flags else args
    if not decks:
        sys.stderr.write("usage: build.py <deck> | --all [--no-pdf] [--check-only]\n")
        return 2
    rc = 0
    for dk in decks:
        rc |= build_deck(dk, pdf="--no-pdf" not in flags, check_only="--check-only" in flags)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
