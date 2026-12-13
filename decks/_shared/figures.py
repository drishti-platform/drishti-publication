# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""The figures register. A slide may show only figures that are in this table.

Each figure has a display string, a source and a check:
  regex    the pattern must match within three lines of the cited line at the tag; its one group must equal `expect`
  derived  recomputed from other figures
and an optional `count` check over the repository tree. A derived or estimated figure gets a footnote marker and a row on the
"How the numbers were derived" slide.
"""
import re
from dataclasses import dataclass, field

from . import sources as S

WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
         "eleven": 11, "twelve": 12, "thirteen": 13, "sixteen": 16}
NUM_TOKEN = re.compile(r"(?<![A-Za-z\d.,])\d[\d,]*(?:\.\d+)?%?")


@dataclass(frozen=True)
class Figure:
    id: str
    display: str
    code: str = ""
    path: str = ""
    line: object = 0
    pattern: str = ""
    expect: str = ""
    kind: str = "regex"            # regex | derived
    estimate: bool = False
    derive: tuple = ()             # (kind, input figure ids...) for derived
    count: tuple = ()              # (code, path, "dirs"|"prefix:<p>", expected) optional tree count
    how: tuple = ()                # (what, formula, inputs, source document and section) for the derivation slide

    @property
    def marked(self) -> bool:
        return self.kind == "derived" or self.estimate

    def tokens(self):
        return NUM_TOKEN.findall(self.display)


def _canon(v: str) -> str:
    v = v.strip().lower()
    if v in WORDS:
        return str(WORDS[v])
    return v.replace(",", "")


def _f(id, display, code, path, line, pattern, expect, **kw):
    return Figure(id=id, display=display, code=code, path=path, line=line, pattern=pattern, expect=expect, **kw)


BM = "docs/admin/BENCHMARK.md"
RD = "README.md"
CG = "docs/guides/CLUSTER_GUIDE.md"
VG = "modules/banking/guides/VAR_GUIDE.md"

_LIST = [
    _f("F-FW-LOC-PRODUCT", "731k lines", "FW", RD, 216, r"(\d+)k lines of product code", "731"),
    _f("F-FW-LOC-TESTS", "281k lines", "FW", RD, 216, r"(\d+)k lines of tests", "281"),
    _f("F-FW-LOC-DOCS", "213k lines", "FW", RD, 216, r"(\d+)k lines of documentation", "213"),
    Figure(id="F-FW-TEST-SHARE", display="38%", kind="derived", derive=("share", "F-FW-LOC-TESTS", "F-FW-LOC-PRODUCT"),
           expect="38", code="FW", path=RD, line=216,
           how=("Share of test code", "lines of tests divided by lines of product code, rounded to a whole percent",
                "{fig:F-FW-LOC-TESTS} and {fig:F-FW-LOC-PRODUCT}", "Framework README, By the numbers")),
    _f("F-FW-TEST-FILES", "1,605", "FW", RD, 232, r"Test files \| ([\d,]+):", "1605"),
    _f("F-FW-ROUTES", "598", "FW", RD, 224, r"Console routes \| (\d+)", "598"),
    _f("F-FW-REST", "702", "FW", RD, 225, r"Server REST handlers \| (\d+)", "702"),
    _f("F-FW-PLUGINS", "13", "FW", RD, 229, r"(\d+) plugins \(a driver", "13"),
    _f("F-FW-BUILTIN", "9", "FW", RD, 229, r"and (\d+) built-in types", "9"),
    _f("F-BM-MACHINE", "12 cores, 24 threads, 61 GB", "FW", BM, (95, 96),
       r"(\d+) cores, \d+ hardware threads.*?Memory \| \d+ GB", "12"),
    _f("F-BM-PIVOT-ROWS", "10,000,000", "FW", BM, 208, r"([\d,]+) rows of the synthetic", "10000000"),
    _f("F-BM-PIVOT-COLD", "941 ms", "FW", BM, 222, r"x REGION.*?\| (\d+) ms \| \d+ ms \|", "941"),
    _f("F-BM-PIVOT-WARM", "582 ms", "FW", BM, 222, r"x REGION.*?\| \d+ ms \| (\d+) ms \|", "582"),
    _f("F-BM-CHART-COLD", "612 ms", "FW", BM, 223, r"Line chart of it.*?\| (\d+) ms \| \d+ ms \|", "612"),
    _f("F-BM-CHART-WARM", "561 ms", "FW", BM, 223, r"Line chart of it.*?\| \d+ ms \| (\d+) ms \|", "561"),
    _f("F-BM-HEAP-CAP", "384 MB", "FW", BM, 213, r"Java heap capped at (\d+) MB", "384"),
    _f("F-BM-PEAK-RSS", "601 MB", "FW", BM, 229, r"(\d+) MB resident", "601"),
    _f("F-BM-HEAP-USED", "327 MB", "FW", BM, 229, r"Java heap (\d+) MB used", "327"),
    _f("F-BM-GRID-ROWS", "1,000,000", "FW", BM, 324, r"grid engine at ([\d,]+) rows", "1000000"),
    _f("F-BM-GRID-FRAME-MED", "0.275 ms", "FW", BM, 337, r"worst of 10,000 \| ([\d.]+) / [\d.]+ / [\d.]+ ms", "0.275"),
    _f("F-BM-GRID-FRAME-P99", "0.642 ms", "FW", BM, 337, r"worst of 10,000 \| [\d.]+ / ([\d.]+) / [\d.]+ ms", "0.642"),
    _f("F-BM-GRID-FRAME-MAX", "3.563 ms", "FW", BM, 337, r"worst of 10,000 \| [\d.]+ / [\d.]+ / ([\d.]+) ms", "3.563"),
    _f("F-BM-GRID-SORT", "206.6 ms", "FW", BM, 335, r"sort by a number.*?\| ([\d.]+) /", "206.6"),
    _f("F-BM-GRID-HEAP", "313 MB", "FW", BM, 342, r"heap at the end \| (\d+) MB", "313"),
    _f("F-RA-MCP-TOOLS", "nine", "RA", RD, 53, r"(nine) MCP tools", "9"),
    _f("F-RA-CONF-AREAS", "thirteen", "RA", RD, 48, r"cases in (thirteen) areas", "13",
       count=("RA", "conformance/1", "dirs", 13)),
    _f("F-EL-LIBRARIES", "73", "EL", RD, 33, r"is (\d+) libraries in \d+ layers", "73",
       count=("EL", "elements", "prefix:drishti-", 73)),
    _f("F-API-LAWS", "sixteen", "API", RD, 61, r"the (sixteen) laws", "16"),
    _f("F-LK-STORES", "three", "LK", RD, 30, r"The (three) stores are feature-identical", "3"),
    _f("F-AWS-MACHINES", "three", "FW", CG, 552, r"is (three) identical machines", "3"),
    _f("F-VAR-BANK", "112,041,646", "BK", VG, 247, r"VaR 99% ([\d,]+) USD", "112041646"),
    _f("F-VAR-TRADES", "9,572", "BK", VG, 252, r"(\d+) trades in \d+ positions", "9572"),
    _f("F-VAR-POSITIONS", "7,993", "BK", VG, 252, r"trades in (\d+) positions", "7993"),
    _f("F-GN-SHOWCASE", "200,000", "GN", "docs/guide.md", 52, r"about ([\d,]+) synthetic rows", "200000"),
]
FIGURES = {f.id: f for f in _LIST}


def fig(fid: str) -> Figure:
    if fid not in FIGURES:
        raise KeyError(f"figure {fid} is not in the register")
    return FIGURES[fid]


def _captured(f: Figure) -> str:
    hay = S.window_text(f.code, f.path, f.line)
    m = re.search(f.pattern, hay)
    if not m:
        raise S.SourceError(f"figure {f.id}: pattern not found at {f.code} {f.path}:{f.line}")
    return _canon(m.group(1))


def _count(spec):
    code, path, how, expected = spec
    rows = S.git_ls_tree(code, path)
    if how == "dirs":
        n = sum(1 for t, _ in rows if t == "tree")
    elif how.startswith("prefix:"):
        p = how.split(":", 1)[1]
        n = sum(1 for _, name in rows if name.startswith(p))
    else:
        raise ValueError(how)
    return n, expected


def verify(f: Figure):
    """Return (ok, message)."""
    try:
        if f.kind == "derived":
            kind, *ins = f.derive
            vals = [float(_captured(FIGURES[i])) for i in ins]
            got = str(round(vals[0] / vals[1] * 100))
            if got != f.expect:
                return False, f"figure {f.id}: derived {got}, register says {f.expect}"
        else:
            got = _captured(f)
            if got != f.expect:
                return False, f"figure {f.id}: source says {got}, register says {f.expect}"
        if f.count:
            n, expected = _count(f.count)
            if n != expected:
                return False, f"figure {f.id}: tree count {n}, register says {expected}"
    except (S.SourceError, ValueError, KeyError) as e:
        return False, str(e)
    return True, "ok"


def verify_all(ids):
    bad = []
    for i in sorted(set(ids)):
        ok, msg = verify(fig(i))
        if not ok:
            bad.append(msg)
    return bad
