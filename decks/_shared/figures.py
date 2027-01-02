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
         "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "sixteen": 16}
NUM_TOKEN = re.compile(r"(?<![A-Za-z\d.,])\d(?:[\d,]*\d)?(?:\.\d+)?%?")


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
    _f("F-FW-LOC-PRODUCT", "736k lines", "FW", RD, 215, r"(\d+)k lines of product code", "736"),
    _f("F-FW-LOC-TESTS", "290k lines", "FW", RD, 215, r"(\d+)k lines of tests", "290"),
    _f("F-FW-LOC-DOCS", "213k lines", "FW", RD, 215, r"(\d+)k lines of documentation", "213"),
    Figure(id="F-FW-TEST-SHARE", display="39%", kind="derived", derive=("share", "F-FW-LOC-TESTS", "F-FW-LOC-PRODUCT"),
           expect="39", code="FW", path=RD, line=215,
           how=("Share of test code", "lines of tests divided by lines of product code, rounded to a whole percent",
                "{fig:F-FW-LOC-TESTS} and {fig:F-FW-LOC-PRODUCT}", "Framework README, By the numbers")),
    _f("F-FW-TEST-FILES", "1,665", "FW", RD, 231, r"Test files \| ([\d,]+):", "1665"),
    _f("F-FW-ROUTES", "599", "FW", RD, 223, r"Console routes \| (\d+)", "599"),
    _f("F-FW-REST", "704", "FW", RD, 224, r"Server REST handlers \| (\d+)", "704"),
    _f("F-FW-PLUGINS", "12", "FW", RD, 228, r"(\d+) plugins \(a driver", "12"),
    _f("F-FW-BUILTIN", "11", "FW", RD, 228, r"and (\d+) built-in types", "11"),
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
    _f("F-RA-CONF-AREAS", "fourteen", "RA", RD, 48, r"cases in (fourteen) areas", "14",
       count=("RA", "conformance/1", "dirs", 14)),
    _f("F-EL-LIBRARIES", "83", "EL16", RD, 44, r"is \*?\*?(\d+) libraries\*?\*? in \d+ layers", "83",
       count=("EL16", "elements", "prefix:drishti-", 83)),
    _f("F-API-LAWS", "sixteen", "API", RD, 84, r"the (sixteen) laws", "16"),
    _f("F-LK-STORES", "five", "LK", RD, 30, r"The (five) stores \(Delta, Iceberg, files, PostgreSQL, Aerospike\)", "5"),
    _f("F-AWS-MACHINES", "three", "FW", CG, 552, r"is (three) identical machines", "3"),
    _f("F-VAR-BANK", "112,041,646", "BK", VG, 247, r"VaR 99% ([\d,]+) USD", "112041646"),
    _f("F-VAR-TRADES", "9,572", "BK", VG, 252, r"(\d+) trades in \d+ positions", "9572"),
    _f("F-VAR-POSITIONS", "7,993", "BK", VG, 252, r"trades in (\d+) positions", "7993"),
    _f("F-GN-SHOWCASE", "200,000", "GN", "docs/guide.md", 52, r"about ([\d,]+) synthetic rows", "200000"),
]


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
    if how.startswith("rfiles:"):
        # recursive file count: files under `path` whose full path matches the regular expression after the colon
        rx = re.compile(how.split(":", 1)[1])
        return sum(1 for n in S.git_ls_tree_r(code, path) if rx.search(n)), expected
    rows = S.git_ls_tree(code, path)
    if how == "dirs":
        n = sum(1 for t, _ in rows if t == "tree")
    elif how.startswith("prefix:"):
        p = how.split(":", 1)[1]
        n = sum(1 for _, name in rows if name.startswith(p))
    else:
        raise ValueError(how)
    return n, expected


EXTRA = {}  # name -> callable returning (ok, message); custom recomputations of derived figures


def extra(name):
    def deco(fn):
        EXTRA[name] = fn
        return fn
    return deco


def _num(fid):
    return float(_captured(FIGURES[fid]))


def verify(f: Figure):
    """Return (ok, message)."""
    try:
        if f.kind == "count_lines":
            text = S.git_show(f.code, f.path)
            n = sum(1 for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#"))
            if str(n) != f.expect:
                return False, f"figure {f.id}: {n} lines counted, register says {f.expect}"
            return True, "ok"
        if f.kind == "derived":
            kind, *ins = f.derive
            if kind == "share":
                got = str(round(_num(ins[0]) / _num(ins[1]) * 100))
                if got != f.expect:
                    return False, f"figure {f.id}: derived {got}, register says {f.expect}"
            elif kind == "ceil":
                import math
                got = str(math.ceil(_num(ins[0]) * ins[1]))
                if got != f.expect:
                    return False, f"figure {f.id}: derived {got}, register says {f.expect}"
            elif kind == "custom":
                ok, msg = EXTRA[ins[0]]()
                if not ok:
                    return False, f"figure {f.id}: {msg}"
            if f.pattern:
                got = _captured(f)
                if got != f.expect:
                    return False, f"figure {f.id}: source says {got}, register says {f.expect}"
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


# --- Risk and Banking VaR figures --------------------------------------------------------------
def _d(id, display, line, pattern, expect, **kw):
    return _f(id, display, "BK", VG, line, pattern, expect, **kw)


_DESKS = [("COMM", "17,514,512", 269), ("CREDIT", "130,670,864", 270), ("EQD", "35,827,767", 271), ("FI", "33,274,561", 272),
          ("FX", "24,060,533", 273), ("INFL", "24,933,130", 274), ("MM", "15,446,375", 275), ("RATES", "74,633,680", 276),
          ("SFT", "1,536,322", 277), ("STRUCT", "9,987,431", 278)]

_LIST += [
    _f("F-LK-CASES", "92", "LK", "tck/cases.txt", 0, "", "92", kind="count_lines"),
    _d("F-VAR-SCENARIOS", "509", 156, r"each of (\d+) historical scenario days", "509"),
    _d("F-VAR-CONF-99", "99%", 150, r"at (99)% confidence", "99"),
    _d("F-VAR-CONF-ES", "97.5%", 182, r"\u03b1 = (97\.5)%: the mean", "97.5"),
    _d("F-VAR-K99", "6th", 181, r"\u03b1 = 99%: the (\d+)(?:th|st|nd|rd) worst", "6", kind="derived", derive=("ceil", "F-VAR-SCENARIOS", 0.01), how=("Tail ranks", "the number of scenarios times one percent (for VaR) and times two and a half percent (for ES), each rounded up", "{fig:F-VAR-SCENARIOS} scenarios", "VaR guide, the measures")),
    _d("F-VAR-K975", "13", 182, r"mean of the (\d+) worst \(509", "13", kind="derived", derive=("ceil", "F-VAR-SCENARIOS", 0.025), how=("Tail ranks", "", "", "")),
    _d("F-VAR-HAND-VAR", "6", 212, r"minus the 2nd worst: \u2212v\[4\] \| (6) \|", "6"),
    _d("F-VAR-HAND-ES", "6.5", 213, r"/ 2 \| (6\.5) \|", "6.5"),
    _d("F-VAR-HAND-C1", "1.2632", 217, r"= 1\.3333 \u00d7 c \| (1\.2632) \|", "1.2632"),
    _d("F-VAR-HAND-C2", "4.7368", 218, r"= 5 \u00d7 c \| (4\.7368) \|", "4.7368", kind="derived", derive=("custom", "hand"), how=("The ten-scenario book", "the two components add up to the VaR, to four decimals", "{fig:F-VAR-HAND-C1} and the second component", "VaR guide, by hand")),
    _d("F-VAR-BANK-M", "112.0m", 280, r"the bank's is (112\.0) million", "112.0"),
    _d("F-VAR-STANDALONE", "130,101,896", 250, r"standalone sum ([\d,]+)", "130101896"),
    _d("F-VAR-DIVERS", "18,060,250", 250, r"diversification ([\d,]+)", "18060250"),
    _d("F-VAR-DESKS-N", "ten", 265, r"The (ten) desks", "10"),
    _d("F-VAR-DESKS-SUM", "367.9m", 280, r"add up to (367\.9) million", "367.9", kind="derived", derive=("custom", "desks_sum"), how=("The ten desks", "the ten desk VaRs added, shown in millions", "the desk VaRs of the table", "VaR guide, the worked bank")),
    _d("F-VAR-RATES-VAR", "74,633,680", 286, r"VaR ([\d,]+) ES", "74633680"),
    _d("F-VAR-RATES-C1", "30,612,282", 289, r"BOOK-RATES-1 [\d,]+ ([\d,]+) ", "30612282"),
    _d("F-VAR-RATES-C2", "25,280,825", 290, r"BOOK-RATES-2 [\d,]+ ([\d,]+) ", "25280825"),
    _d("F-VAR-RATES-C3", "18,740,573", 291, r"BOOK-RATES-3 [\d,]+ ([\d,]+) ", "18740573", kind="derived", derive=("custom", "rates"), how=("The rates desk", "the three books' components add up to the desk's VaR", "the three components of the table", "VaR guide, components add up")),
    _d("F-VAR-RATES-INCR1", "\u22125,131,638", 289, r"BOOK-RATES-1 [\d,]+ [\d,]+ [\d.]+ (-[\d,]+) ", "-5131638"),
    _d("F-SM-DECAY", "0.5", 3473, r"(0\.5) as shipped", "0.5"),
    _d("F-SM-RANGE", "0.20 to 0.80", 3473, r"\u03bb \((0\.20 to 0\.80),", "0.20 to 0.80"),
    _d("F-SM-WINDOW", "6", 3472, r"W = min\(k, (6)\)", "6"),
    _d("F-SM-WEIGHTS", "32 : 16 : 8 : 4 : 2 : 1 over 63", 3479, r"weights are (32 : 16 : 8 : 4 : 2 : 1) over 63", "32 : 16 : 8 : 4 : 2 : 1",
       kind="derived", derive=("custom", "weights"), how=("Smoothing weights", "powers of the decay scaled to whole numbers; the VaR day's share is the heaviest weight over the sum of weights", "decay {fig:F-SM-DECAY}, window {fig:F-SM-WINDOW}", "VaR guide, the smoothed tail point")),
    _d("F-SM-SHARE", "50.8%", 3479, r"VaR day weighs (50\.8)%", "50.8", kind="derived", derive=("custom", "share"), how=("Smoothing weights", "", "", "")),
    _d("F-SM-EXAMPLE", "59.047619", 3487, r"= (59\.047619) \(standard 50\)", "59.047619", kind="derived", derive=("custom", "example"), how=("Worked smoothed VaR", "the weighted sum of the six tail losses over the sum of weights, for the six worst losses of the worked example", "the weights above", "VaR guide, the smoothed tail point")),
    _d("F-SM-STD", "50", 3487, r"\(standard (50)\)", "50"),
    _d("F-SM-SCREEN-S", "86.51m", 3505, r"is (86\.51m) against", "86.51m"),
    _d("F-SM-SCREEN-STD", "74.63m", 3505, r"against (74\.63m) on Standard", "74.63m"),
    _d("F-PV-Z99", "2.3263", 4027, r"(2\.3263) at 99%", "2.3263", kind="derived", derive=("custom", "z99"), how=("Parametric VaR and its gap", "z is the inverse normal at the confidence; VaR is z times the standard deviation, minus the mean P&L; the gap is historical minus parametric, in percent the gap over the parametric VaR", "{fig:F-VAR-BANK}, {fig:F-PV-SIGMA}, {fig:F-PV-MU}", "VaR guide, parametric VaR")),
    _d("F-PV-SIGMA", "53,901,012", 6835, r"\u00d7 ([\d,]+) \u2212 \(", "53901012"),
    _d("F-PV-MU", "3,261,595", 6835, r"\u2212 \(([\d,]+)\)", "3261595"),
    _d("F-PV-VAR", "122,130,910", 6835, r"parametric VaR ([\d,]+) USD", "122130910", kind="derived", derive=("custom", "pv"), how=("Parametric VaR and its gap", "", "", "")),
    _d("F-PV-GAP", "\u221210,089,265", 6835, r"fat-tail gap (-[\d,]+) ", "-10089265", kind="derived", derive=("custom", "gap"), how=("Parametric VaR and its gap", "", "", "")),
    _d("F-PV-GAP-PCT", "\u22128.3%", 6835, r"fat-tail gap -[\d,]+ \((-[\d.]+)%\)", "-8.3", kind="derived", derive=("custom", "gap_pct"), how=("Parametric VaR and its gap", "", "", "")),
    _d("F-MEM-POS", "1,000,000", 4996, r"T = P = ([\d,]+)", "1000000"),
    _d("F-MEM-HEAP", "6 GB", 5001, r"-Xmx(6)g", "6"),
    _d("F-MEM-FORMULA", "0.77 GB", 4997, r"\u2248 (0\.77) GB a book", "0.77", estimate=True, how=("Memory at scale", "by formula: the sum of the terms for columns, nodes, scenarios and names; measured: the mean of the two dates' heap after collection", "{fig:F-MEM-POS} positions, {fig:F-MEM-A} and {fig:F-MEM-B}", "VaR guide, memory and scale")),
    _d("F-MEM-A", "0.58 GB", 4999, r"took (0\.58) and 0\.86 GB", "0.58"),
    _d("F-MEM-B", "0.86 GB", 4999, r"0\.58 and (0\.86) GB", "0.86"),
    _d("F-MEM-AVG", "0.72 GB", 4999, r"(0\.72) GB a date on average", "0.72", kind="derived", derive=("custom", "mem"), how=("Memory at scale", "", "", "")),
]
for _n, _v, _l in _DESKS:
    _LIST.append(_d("F-VAR-DESK-" + _n, _v, _l, r"\| " + _n + r" \| ([\d,]+) \|", _v.replace(",", "")))
FIGURES = {f.id: f for f in _LIST}



def _cap(fid):
    return float(_captured(FIGURES[fid]))


@extra("hand")
def _hand():
    ok = abs(_cap("F-VAR-HAND-C1") + _cap("F-VAR-HAND-C2") - _cap("F-VAR-HAND-VAR")) < 1e-4
    return ok, "the two components do not add up to the VaR"


@extra("bank_m")
def _bank_m():
    return round(_cap("F-VAR-BANK") / 1e6, 1) == 112.0, "bank VaR in millions is not 112.0"


@extra("divers")
def _divers():
    return abs(_cap("F-VAR-STANDALONE") - _cap("F-VAR-BANK") - _cap("F-VAR-DIVERS")) <= 1, "standalone minus bank is not the diversification"


@extra("desks_sum")
def _desks_sum():
    total = sum(float(_captured(FIGURES["F-VAR-DESK-" + n])) for n, _, _ in _DESKS)
    return round(total / 1e6, 1) == 367.9, "the desks do not add up to 367.9m"


@extra("rates")
def _rates():
    t = _cap("F-VAR-RATES-C1") + _cap("F-VAR-RATES-C2") + _cap("F-VAR-RATES-C3")
    return abs(t - _cap("F-VAR-RATES-VAR")) <= 1, "the books' components do not add up to the desk's VaR"


@extra("weights")
def _weights():
    w = [2 ** i for i in range(5, -1, -1)]
    return w == [32, 16, 8, 4, 2, 1] and sum(w) == 63, "weights are not powers of one half scaled"


@extra("share")
def _share():
    return round(32 / 63 * 100, 1) == 50.8, "32/63 is not 50.8%"


@extra("example")
def _example():
    losses = [100, 90, 80, 70, 60, 50]
    # rank 1 (100) has the lowest weight; the VaR day (50) the highest
    v = sum(a * b for a, b in zip(losses, [1, 2, 4, 8, 16, 32])) / 63
    return f"{v:.6f}" == "59.047619", "the worked smoothed VaR is not 59.047619"


@extra("z99")
def _z99():
    from statistics import NormalDist
    return round(NormalDist().inv_cdf(0.99), 4) == 2.3263, "z at 99% is not 2.3263"


@extra("pv")
def _pv():
    from statistics import NormalDist
    z = NormalDist().inv_cdf(0.99)
    v = z * _cap("F-PV-SIGMA") - _cap("F-PV-MU")
    return abs(v - _cap("F-PV-VAR")) <= 2, "parametric VaR is not z*sigma - mu"


@extra("gap")
def _gap():
    return abs((_cap("F-VAR-BANK") - _cap("F-PV-VAR")) - _cap("F-PV-GAP")) <= 1, "the gap is not historical minus parametric"


@extra("gap_pct")
def _gap_pct():
    return round(_cap("F-PV-GAP") / _cap("F-PV-VAR") * 100, 1) == _cap("F-PV-GAP-PCT"), "the gap percent is not gap over parametric"


@extra("mem")
def _mem():
    return round((_cap("F-MEM-A") + _cap("F-MEM-B")) / 2, 2) == 0.72, "the mean is not 0.72"


# --- Drishti on AWS figures (cluster guide) -----------------------------------------------------
def _a(id, display, line, pattern, expect, **kw):
    return _f(id, display, "FW", CG, line, pattern, expect, **kw)


_COST = ("Monthly cost and sizing", "estimates as the cluster guide states them: list prices, one Region, for {fig:F-AWS-DATA} of Parquet "
         "kept seven years; the guide says to price your own sizing", "{fig:F-AWS-DATA}", "Cluster guide, sizing and cost")
_NOHOW = ("Monthly cost and sizing", "", "", "")
_LIST2 = [
    _a("F-AWS-COST-S3", "USD 1,400", 1330, r"about USD ([\d,]+) tiered", "1400", estimate=True, how=_COST),
    _a("F-AWS-COST-S3-ALL", "USD 4,600", 1330, r"; ([\d,]+) all Standard", "4600", estimate=True, how=_NOHOW),
    _a("F-AWS-COST-EFS", "USD 60,000", 1330, r"USD ([\d,]+) in Standard", "60000", estimate=True, how=_NOHOW),
    _a("F-AWS-COST-EFS-IA", "USD 3,200", 1330, r"; ([\d,]+) in IA", "3200", estimate=True, how=_NOHOW),
    _a("F-AWS-REQ", "USD 500 to 700", 1608, r"requests USD (500–700)", "500–700", estimate=True, how=_NOHOW),
    _a("F-AWS-FARGATE", "USD 650 to 750", 1609, r"three Fargate nodes USD (650–750)", "650–750", estimate=True, how=_NOHOW),
    _a("F-AWS-LOADER-COST", "USD 50 to 150", 1609, r"loader and maintenance USD (50–150)", "50–150", estimate=True, how=_NOHOW),
    _a("F-AWS-EFS-MONTH", "USD 300", 1609, r"about USD (300) plus throughput", "300", estimate=True, how=_NOHOW),
    _a("F-AWS-OTHER-COST", "USD 200 to 400", 1610, r"balancer USD (200–400)", "200–400", estimate=True, how=_NOHOW),
    _a("F-AWS-DATA", "200 TB", 1604, r"(\d+) TB of Parquet kept seven years", "200", estimate=True,
       how=("Data volume", "the daily volume times the business days of seven years comes to about this total, within one percent of the guide's own",
            "{fig:F-AWS-DAILY} and {fig:F-AWS-DAYS} business days", "Cluster guide, sizing")),
    _a("F-AWS-DAILY", "113 GB", 1604, r"about (\d+) GB of Parquet a business day", "113"),
    _a("F-AWS-FILES-DAY", "350", 1605, r"about (\d+) files a day", "350"),
    _a("F-AWS-FILES-LIVE", "620,000", 1605, r"about ([\d,]+) live files", "620000"),
    _a("F-AWS-DAYS", "1,764", 1604, "", "1764", kind="derived", derive=("custom", "aws_days"),
       how=("Business days", "seven years of business days; times the daily volume it reproduces the guide's total to within one percent",
            "{fig:F-AWS-DAILY}", "Cluster guide, sizing")),
    _a("F-AWS-TASKS", "3 to 6", 1606, r"(3 to 6) server tasks", "3 to 6"),
    _a("F-AWS-TASK-SIZE", "6 vCPU and 16 GB", 1606, r"\((6 vCPU, 16 GB) with the console", "6 vcpu 16 gb"),
    _a("F-AWS-LOADER-SIZE", "4 vCPU and 30 GB", 1607, r"\((4 vCPU, 30 GB),", "4 vcpu 30 gb"),
    _a("F-AWS-RATE-W", "3,500", 1331, r"at least ([\d,]+) writes", "3500"),
    _a("F-AWS-RATE-R", "5,500", 1331, r"and ([\d,]+) reads a second", "5500"),
    _a("F-AWS-READ", "10 to 30 ms", 1332, r"(10–30) ms to the first byte", "10–30"),
    _a("F-AWS-NONCURRENT", "14 days", 1420, r"expire after (14) days", "14"),
    _a("F-AWS-LANDING", "30 days", 1421, r"dumps expire after (30) days", "30"),
    _a("F-AWS-LOGS", "400 days", 1422, r"expire after (400) days", "400"),
    _a("F-AWS-KEEP", "1,800", 1512, r"LAKE_KEEP_BUSINESS_DAYS \((\d+),", "1800"),
    _a("F-AWS-VACUUM", "168 hours", 1513, r"LAKE_VACUUM_HOURS \((\d+);", "168"),
    _a("F-AWS-TIER-DAYS", "90 days", 1518, r"S3 Standard up to (90) days", "90"),
    _a("F-AWS-BACKUP-D", "35 days", 1261, r"kept (35) days", "35"),
    _a("F-AWS-BACKUP-M", "13 months", 1261, r"monthly kept (13) months", "13"),
    _a("F-AWS-SETTLE", "5 s", 858, r"settle-seconds, (5) s", "5"),
    _a("F-AWS-FARGATE-STOP", "120 s", 1277, r"at most (120) s", "120"),
]
_LIST += _LIST2
FIGURES.update({f.id: f for f in _LIST2})


@extra("aws_days")
def _aws_days():
    return abs(113 * 1764 - 200000) / 200000 < 0.01, "113 GB times 1,764 days is not within one percent of 200 TB"


# --- Rachana and Sutra figures ------------------------------------------------------------------
_RA = [
    _f("F-RA-LIBRARIES", "ten", "RA", RD, 52, r"(ten) libraries, \d+ fragments", "10", count=("RA", "libraries", "dirs", 10)),
    _f("F-RA-FRAGMENTS", "192", "RA", RD, 52, r"ten libraries, (\d+) fragments", "192",
       count=("RA", "libraries", r"rfiles:/fragments/[^/]+\.ya?ml$", 192)),
]
_LIST += _RA
FIGURES.update({f.id: f for f in _RA})


# --- Elements figures ----------------------------------------------------------------------------
_EL_FAMS = [("Foundation", 7, 48), ("Chart", 8, 49), ("Data", 2, 50), ("Designer", 3, 51), ("Events", 5, 52), ("Graph", 2, 53), ("Grid", 18, 54), ("Inputs", 8, 55), ("Kits", 1, 56), ("Linked", 4, 57), ("Locale", 1, 58), ("Maps", 1, 59), ("Math", 2, 60), ("Modules", 1, 61), ("Sandbox", 1, 62), ("Tables", 1, 63), ("Tree", 6, 64), ("Views", 12, 65)]
_EL = [_f("F-EL-FAM-" + n.upper(), str(c), "EL16", RD, ln, r"\| " + n + r" \| (\d+) \|", str(c)) for n, c, ln in _EL_FAMS]
_EL += [
    _f("F-EL-LAYERS", "7", "EL16", RD, 44, r"libraries\*?\*? in (\d+) layers", "7"),
    _f("F-EL-SHA", "384", "EL", RD, 102, r"SHA-(384) hash", "384"),
    Figure(id="F-EL-SUM", display="83", kind="derived", derive=("custom", "el_sum"), expect="83", code="EL16", path=RD, line=(48, 65),
           how=("Libraries by family", "the eighteen family counts of the table added up", "the family counts", "Elements README, The libraries")),
]
_LIST += _EL
FIGURES.update({f.id: f for f in _EL})


@extra("el_sum")
def _el_sum():
    return sum(c for _, c, _ in _EL_FAMS) == 83 and all(_cap("F-EL-FAM-" + n.upper()) == c for n, c, _ in _EL_FAMS), \
        "the family counts do not add up to 83"


# --- Lake figures (benchmark document) -------------------------------------------------------------
LB = "docs/BENCHMARK.md"
_LKF = [
    _f("F-LK-READ-VEC-REF", "206.8 ms", "LK", LB, 20, r"1 decoder \| (206\.8) ms", "206.8"),
    _f("F-LK-READ-VEC-API", "193.6 ms", "LK", LB, 20, r"1 decoder \| 206\.8 ms \(\d+\.\.\d+\) \| (193\.6) ms", "193.6"),
    _f("F-LK-READ-PAGE-REF", "273.6 ms", "LK", LB, 25, r"a page of 50 \| (273\.6) ms", "273.6"),
    _f("F-LK-READ-PAGE-API", "14.9 ms", "LK", LB, 25, r"a page of 50 \| 273\.6 ms \| (14\.9) ms", "14.9"),
]
_LIST += _LKF
FIGURES.update({f.id: f for f in _LKF})


# --- speed gate figures (benchmark document) ---------------------------------------------------------
_GATE = [
    _f("F-BM-GATE-COLD", "590 ms", "FW", BM, 315, r"\| cold \| (\d+) ms \|", "590"),
    _f("F-BM-GATE-COLD-BUDGET", "3,000 ms", "FW", BM, 315, r"\| cold \| \d+ ms \| ([\d,]+) ms", "3000"),
    _f("F-BM-GATE-P95", "18.1 ms", "FW", BM, 317, r"warm p95 \| ([\d.]+) ms", "18.1"),
    _f("F-BM-GATE-P95-BUDGET", "100 ms", "FW", BM, 317, r"warm p95 \| [\d.]+ ms \| (\d+) ms", "100"),
]
_LIST += _GATE
FIGURES.update({f.id: f for f in _GATE})


# --- Genomics figures ----------------------------------------------------------------------------------
GD = "docs/guide.md"
_GN_HOW = ("Module counts", "counted from the manifest: the packs listed, the kinds listed for each pack (added up), and the command words", "the module manifest",
           "Genomics module manifest, what the module provides")
_GN_NOHOW = ("Module counts", "", "", "")


def _gn_counts():
    import re as _re
    text = S.git_show("GN", "module.yaml")
    kinds = {m.group(1): len([x for x in m.group(2).split(",") if x.strip()])
             for m in _re.finditer(r"^\s+(genomics|genomics-showcase|protein-engineering): \[(.*?)\]", text, _re.M)}
    packs = _re.search(r"packs: \{folder: packs, list: \[(.*?)\]", text).group(1).split(",")
    words = len(_re.findall(r"\{word: [A-Z]+\}", text))
    return kinds, len(packs), words


def _gn_fig(id, display, what):
    return Figure(id=id, display=display, kind="derived", derive=("custom", what), expect=display, code="GN", path="module.yaml", line=(36, 44),
                  how=_GN_HOW if id == "F-GN-PACKS" else _GN_NOHOW)


_GN = [
    _gn_fig("F-GN-PACKS", "3", "gn_packs"), _gn_fig("F-GN-KINDS", "18", "gn_kinds"), _gn_fig("F-GN-WORDS", "6", "gn_words"),
    _gn_fig("F-GN-K1", "4", "gn_k1"), _gn_fig("F-GN-K2", "7", "gn_k2"), _gn_fig("F-GN-K3", "7", "gn_k3"),
    _f("F-GN-VARIANTS", "120", "GN", GD, 28, r"(\d+) variants, \d+ samples", "120"),
    _f("F-GN-SAMPLES", "24", "GN", GD, 28, r"(\d+) samples in two cohorts", "24"),
    _f("F-GN-COHORTS", "two", "GN", GD, 28, r"samples in (two) cohorts", "2"),
    _f("F-GN-GENES", "eight", "GN", GD, 28, r"cohorts, (eight) genes", "8"),
    _f("F-GN-ROUNDS", "eight", "GN", GD, 53, r"redesigned over (eight) rounds", "8"),
    _f("F-EN-SAMPLES", "60", "EN", RD, 48, r"\((\d+) samples, \d+ variants", "60"),
    _f("F-EN-VARIANTS", "300", "EN", RD, 48, r"samples, (\d+) variants", "300"),
]
_LIST += _GN
FIGURES.update({f.id: f for f in _GN})


def _chk(fn):
    def run():
        return fn(), "the manifest counts do not match the register"
    return run


EXTRA["gn_packs"] = _chk(lambda: _gn_counts()[1] == 3)
EXTRA["gn_kinds"] = _chk(lambda: sum(_gn_counts()[0].values()) == 18)
EXTRA["gn_words"] = _chk(lambda: _gn_counts()[2] == 6)
EXTRA["gn_k1"] = _chk(lambda: _gn_counts()[0].get("genomics") == 4)
EXTRA["gn_k2"] = _chk(lambda: _gn_counts()[0].get("genomics-showcase") == 7)
EXTRA["gn_k3"] = _chk(lambda: _gn_counts()[0].get("protein-engineering") == 7)


# --- API figures -----------------------------------------------------------------------------------------
def _api_groups():
    lines = S.git_show("API", RD).splitlines()
    i = next(n for n, ln in enumerate(lines) if ln.startswith("| Group | What it proves"))
    n = 0
    for ln in lines[i + 2:]:
        if not ln.startswith("|"):
            break
        n += 1
    return n


EXTRA["api_groups"] = lambda: (_api_groups() == 9, "the kit's groups are not nine")
_API = [
    _f("F-API-ENGINE-IFACES", "two", "API", RD, 78, r"\((two) interfaces, eight methods\)", "2"),
    _f("F-API-ENGINE-METHODS", "eight", "API", RD, 78, r"two interfaces, (eight) methods", "8"),
    _f("F-API-LIFE", "five", "API", RD, 169, r"the (five) lifecycle methods", "5"),
    _f("F-API-OBS", "two", "API", RD, 170, r"and (two) observability methods", "2"),
    Figure(id="F-API-GROUPS", display="nine", kind="derived", derive=("custom", "api_groups"), expect="9", code="API", path=RD, line=(86, 96),
           how=("Kit groups", "the rows of the kit's table of groups counted at the release tag", "the table in the Drishti API README",
                "Drishti API README, The kit")),
]
_LIST += _API
FIGURES.update({f.id: f for f in _API})


# --- GenUI sample figures --------------------------------------------------------------------------------
_GS = [
    _f("F-GS-FRAGMENTS", "239", "GS", "docs/REFERENCE.md", 227, r"(239) fragments in eleven libraries", "239"),
    _f("F-GS-LIBRARIES", "eleven", "GS", "docs/REFERENCE.md", 227, r"239 fragments in (eleven) libraries", "11"),
    _f("F-GS-THEMES", "twelve", "GS", "README.md", (65, 66), r"and the (?:\*\*)?(twelve)(?:\*\*)? themes", "12"),
    _f("F-GS-TOOLS-BUILD", "five", "GS", "README.md", 5, r"with (five) MCP tools", "5"),
    _f("F-GS-TOOLS-STREAM", "three", "GS", "README.md", 5, r"and (three) that write the screen", "3"),
]
_LIST += _GS
FIGURES.update({f.id: f for f in _GS})


# --- Math figures ----------------------------------------------------------------------------------------
_MA = [
    _f("F-MA-TUTORIALS", "fourteen", "MA", "README.md", 110, r"Tutorial (14)", "14",
       count=("MA", "docs/tutorials", "prefix:", 14)),
    _f("F-MA-RECIPES", "twenty", "MA", "README.md", 111, r"Cookbook\]\(docs/COOKBOOK.md\): (twenty) short recipes", "twenty"),
]
_LIST += _MA
FIGURES.update({f.id: f for f in _MA})
# --- Medium article figures (GenUI sample streaming limits; framework GenUI board life) ---------------------
_ART = [
    _f("F-GS-STR-PANELS", "60 panels", "GS", "docs/REFERENCE.md", 345, r"(60) panels", "60"),
    _f("F-GS-STR-HEAD", "32 KB", "GS", "docs/REFERENCE.md", 345, r"head of (32) KB", "32"),
    _f("F-GS-STR-PANEL", "16 KB", "GS", "docs/REFERENCE.md", 345, r"panel of (16) KB", "16"),
    _f("F-GS-STR-TOTAL", "64 KB", "GS", "docs/REFERENCE.md", 345, r"(64) KB in all", "64"),
    _f("F-GS-STR-QUIET", "30 seconds", "GS", "docs/REFERENCE.md", 345, r"(30) s quiet", "30"),
    _f("F-GS-STR-TOTAL-TIME", "5 minutes", "GS", "docs/REFERENCE.md", 346, r"(5) minutes in all", "5"),
    _f("F-FW-GENUI-TTL", "24 hours", "FW", "docs/guides/GENUI_GUIDE.md", 48, r"expiring after (24) hours", "24"),
]
_LIST += _ART
FIGURES.update({f.id: f for f in _ART})
