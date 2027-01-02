# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Elements. Claims are Facts (checked at the product tags); figures come from the register."""
import os
import re

from _shared import theme as T
from _shared import sources as S
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Elements",
    "stem": "Drishti-Elements",
    "subject": "Drishti Elements: plain JavaScript libraries for data-heavy screens",
    "keywords": "Drishti; Elements; JavaScript; grid; charts; pivot; painter",
    "date": "2027-01-02",
    "date_text": "January 2027",
    "audience_line": "For front-end developers",
    "allowed_numbers": ["2026", "2027", "99", "260", "1250000", "340000", "560000"],  # the last four sit in the quick-start sample
}

R = "README.md"
B = "docs/admin/BENCHMARK.md"
FACTS = [
    Fact("el-what", "EL", R, 20, "plain JavaScript libraries for data-heavy screens"),
    Fact("el-plain", "EL", R, (21, 23), "No framework, no build step, no CDN, and no server needed"),
    Fact("el-kernel", "EL", R, (21, 22), "A small kernel and independent libraries: a page loads only the ones it uses"),
    Fact("el-server", "EL", R, (22, 23), "The server computes every figure; Elements draws it"),
    Fact("el-contents", "EL", R, (20, 21), "a grid with a pivot, charts and maps"),
    Fact("el-libs", "EL16", R, 44, "83 libraries in 7 layers"),
    Fact("el-layers", "EL", R, (54, 56), "A library requires only libraries of a lower layer"),
    Fact("el-guard", "EL", R, (55, 56), "a guard in the gate holds both"),
    Fact("el-each", "EL", R, (54, 55), "its own manifest"),
    Fact("el-fam1", "EL16", R, (48, 53), "| Foundation | 7 |"),
    Fact("el-fam2", "EL16", R, (54, 59), "| Grid | 18 |"),
    Fact("el-fam3", "EL16", R, (60, 65), "| Views | 12 |"),
    Fact("el-names", "EL16", R, (48, 65), "drishti-grid-view"),
    Fact("el-quick", "EL", R, (63, 77), "Drishti.elements.load('drishti-grid-view')"),
    Fact("el-quick2", "EL", R, 80, "new grid.Grid(document.getElementById('grid')"),
    Fact("el-painter", "EL", R, (20, 21), "whole screens painted from a ViewModel"),
    Fact("el-fits", "EL", R, 129, "Drishti Rachana paints its ViewModels with it, Drishti Rūpaka and the GenUI sample vendor it"),
    Fact("el-console", "EL", R, (129, 130), "Drishti serves its libraries to the console"),
    Fact("bm-pivot-server", "FW", B, (347, 348), "in the console every total is the server's"),
    Fact("bm-pivot-client", "FW", B, (347, 348), "The client-side pivot is for pages without a server"),
    Fact("bm-grid", "FW", B, (328, 330), "One million synthetic rows of ten columns"),
    Fact("bm-grid-frame", "FW", B, (344, 345), "A frame costs well under a millisecond"),
    Fact("bm-grid-cmd", "FW", B, (326, 327), "without a browser"),
    Fact("bm-machine", "FW", B, 91, "measured on one developer workstation"),
    Fact("el-bench", "EL", R, 192, "the grid at 100,000 and 1,000,000 rows"),
    Fact("el-rt", "EL", R, 93, "built from a tag, offline and reproducible"),
    Fact("el-rt2", "EL", R, 102, "every file's bytes and SHA-384 hash"),
    Fact("el-pack", "EL", R, 97, "two files with exactly the libraries you pick"),
    Fact("el-browsers", "EL", R, 125, "Chrome, Edge, Firefox and Safari"),
    Fact("el-tt", "EL", "docs/USING.md", 318, "A guard test reads the sources: no sink without the policy, and no eval or new Function"),
    Fact("el-rm-intro", "EL", "docs/ROADMAP.md", (16, 17), "Designed but not built"),
    Fact("el-rm-1", "EL", "docs/ROADMAP.md", (21, 22), "Helpers for Python, Java and Node"),
    Fact("el-rm-2", "EL", "docs/ROADMAP.md", (28, 30), "More patch operations on live frames"),
    Fact("el-rm-3", "EL", "docs/ROADMAP.md", (34, 36), "Speed budgets"),
    Fact("el-rm-4", "EL", "docs/ROADMAP.md", (40, 42), "belongs to the Sutra language"),
    Fact("el-old", "EL", R, (57, 59), "shows how to rename the libraries in an existing page"),
    Fact("el-looks", "EL", R, 64, "Charts take their looks as words of the panel"),
    Fact("el-looks2", "EL", R, 64, "the theme owns the colour"),
    Fact("el-maps", "EL", R, 65, "Maps zoom into a clicked country and draw a crumb back"),
    Fact("el-maps2", "EL", R, 65, "raise point for the place a reader picks"),
    Fact("el-tables", "EL", R, 66, "Tables are read by the keyboard"),
    Fact("el-live-chip", "EL", R, 66, "a live table shows a chip when its feed is waiting, stale or off"),
    Fact("el-inplace", "EL", R, 67, "A view asked again with the same shape is redrawn in place"),
    Fact("el-ondemand", "EL", R, 68, "Every library is loaded on demand, within its own size budget"),
    Fact("el-docs", "EL", R, 89, "docs/USING.md"),
    Fact("el-docs2", "EL", R, 107, "the docs site"),
    Fact("el-docs3", "EL", R, 193, "docs/RECIPES.md"),
    Fact("new-schema", "EL15", R, 33, "so a tool or a model can write options that are checked"),
    Fact("new-sandbox", "EL15", R, 34, "runs a reviewed script's drawing in a sandboxed frame with a closed vocabulary"),
    Fact("new-arrow", "EL15", R, 35, "Arrow stays columnar in the data library"),
    Fact("new-markup", "EL15", "CHANGELOG.md", 79, "no element writes HTML from an option"),
    Fact("run-lib", "EL16", R, 33, "draws the runs of a long job"),
    Fact("run-upload", "EL16", "CHANGELOG.md", (25, 28), "it sends no byte"),
    Fact("drag-lib", "EL16", R, 35, "reorder, reparent, move and drop"),
    Fact("drag-keys", "EL16", "CHANGELOG.md", (29, 33), "a right click or a long press"),
    Fact("rows-field", "EL16", "CHANGELOG.md", (37, 38), "line items as a live form over one list of records"),
    Fact("hindi-new", "EL16", "CHANGELOG.md", 41, "Hindi for every new label"),
    Fact("new-address", "EL15", "CHANGELOG.md", 89, "No address a Sutra writes"),
]


def _family_rows():
    """Family names and the library names of each, read from the README table at the tag."""
    text = S.git_show("EL16", R).splitlines()
    rows = []
    for ln in text[47:65]:
        m = re.match(r"\| (\w+) \| \d+ \| (.*) \|$", ln)
        names = re.findall(r"`drishti-([a-z0-9-]+)`", m.group(2))
        rows.append((m.group(1), names))
    return rows


def build(d):
    d.title("Drishti Elements", "Plain JavaScript libraries for data-heavy screens", facts=["el-what"],
            tagline="No framework, no build step, no CDN")
    d.summary([
        ("What it is", "A set of plain JavaScript libraries for data-heavy screens: a grid with a pivot, charts and maps, inputs and forms, linked and live views, and whole screens painted from a ViewModel."),
        ("What is different", "No framework, no build step, no CDN. A small kernel and independent libraries: a page loads only the ones it uses."),
        ("What is in it", "{fig:F-EL-LIBRARIES} libraries in {fig:F-EL-LAYERS} layers; a library requires only lower layers, and a guard holds it."),
        ("How it ships", "As a release tree built from a tag, offline, with every file's bytes and hash listed."),
        ("What is planned", "Helpers and a linter for the painter, more live-frame operations and speed budgets.", "PLANNED"),
    ], ["el-plain", "el-libs", "el-layers", "el-rt", "el-rm-intro"],
        "Five questions: what it is, what is different, what is in it, how it ships, what is planned.")
    d.chapter_opener("01", "Why", "Why: screens that load only what they use, with no framework and no build step, and a server that computes every figure.")
    d.bullets("No framework, no build step, no CDN", [
        "A small kernel and independent libraries: a page loads only the ones it uses.",
        "No framework, no build step, no CDN, and no server needed.",
        "The libraries cover a grid with a pivot, charts and maps, inputs and forms, a data client, trees, graphs, events, linked and live views, and a designer kit."],
        ["el-what", "el-kernel", "el-plain", "el-contents"])
    d.chapter_opener("02", "How it works", "How it works: libraries in layers, the families, a grid in a few lines, the painter, and the server that computes.")
    d.bullets("{fig:F-EL-LIBRARIES} libraries in {fig:F-EL-LAYERS} layers", [
        "Each library is ES modules, with one entry, one bundled classic script, its own manifest, its own size budget and its own page in the API reference.",
        "A library requires only libraries of a lower layer. A guard in the gate holds that rule.",
        "Nothing reaches into another library's source.",
        "A page loads only the libraries it names, and what those require."], ["el-libs", "el-each", "el-layers", "el-guard"])
    pairs = [("Foundation", "Chart"), ("Data", "Designer"), ("Events", "Graph"), ("Grid", "Inputs"), ("Linked", "Maps"), ("Modules", "Tables"), ("Tree", "Views"), ("Kits", "Locale"), ("Math", "Sandbox")]
    rows = [[a, "{fig:F-EL-FAM-%s}" % a.upper(), b, "{fig:F-EL-FAM-%s}" % b.upper()] for a, b in pairs]
    d.table_slide("The families", ["Family", "Libraries", "Family", "Libraries"], rows, [3.3, 2.75, 3.3, 2.78], ["el-fam1", "el-fam2", "el-fam3"], size=14,
                  below="The family counts add up to {fig:F-EL-SUM}, the number of libraries.")
    code = """<link rel="stylesheet" href="/vendor/drishti/css/drishti_tokens.css">
<script src="/vendor/drishti/elements/drishti-kernel/drishti_kernel.js"></script>
<div id="grid" style="height: 260px"></div>
<script>
  Drishti.elements.load('drishti-grid-view').then((grid) => {
    new grid.Grid(document.getElementById('grid'), {
      columns: [{ field: 'desk', header: 'Desk' },
                { field: 'pnl', header: 'P&L', type: 'number', format: 'amount0' }],
      rows: [{ desk: 'Rates', pnl: 1250000 }, { desk: 'Credit', pnl: -340000 },
             { desk: 'FX', pnl: 560000 }],
      getRowId: (r) => r.desk,
    });
  });
</script>"""
    d.code("A grid in a few lines", code, ["el-quick", "el-quick2"], size=14,
           notes="The quick start for a plain HTML page: serve a copy of the release tree, then load the grid's look with the libraries it requires.")
    d.bullets("What a painted view does", [
        "Charts take their looks as words of the panel: label density and position, label style, axes, legend, tones and small multiples. The theme owns the colour.",
        "Maps zoom into a clicked country, draw a crumb back and raise the place a reader picks, from a lazy library of their own.",
        "Tables are read by the keyboard; a live table shows a chip when its feed is waiting, stale or off.",
        "A view asked again with the same shape is redrawn in place: scroll position, selection and focus stay.",
        "Every library is loaded on demand, within its own size budget."],
        ["el-looks", "el-looks2", "el-maps", "el-maps2", "el-tables", "el-live-chip", "el-inplace", "el-ondemand"])
    d.bullets("Checked options, contained drawing", [
        "Every stable element has an option schema, so a tool or a model can write options that are checked.",
        "No element writes HTML from an option, and a Sutra writes no address.",
        "A new sandbox library, in preview, runs a reviewed script's drawing in a sandboxed frame with a closed vocabulary.",
        "Arrow stays columnar in the data library, and the high-contrast theme is part of the kernel."],
        ["new-schema", "new-markup", "new-address", "new-sandbox", "new-arrow"])
    d.bullets("Long jobs, files and bulk changes", [
        "A progress element draws the runs of a long job from the rows a server sends.",
        "A bulk save bar collects the changes made in a table or grid and saves them in one go.",
        "An upload list takes files by drag and drop and shows each file's progress and the server's checks; it sends no byte itself.",
        "A rows field edits line items as a live form, with add, remove and move.",
        "The progress element, bulk save bar and upload list are in preview. Every new label has Hindi."],
        ["run-lib", "run-upload", "rows-field", "hindi-new"])
    d.bullets("Drag, reorder and move", [
        "Tables, grids and ladders reorder rows by drag; a tree moves a node under another; boards and panels take a drop.",
        "Move also works from the keyboard, the right click and a long press.",
        "A moved item waits until the host answers; a refusal is shown in words.",
        "The drag layer is a library loaded only when asked for, in preview."],
        ["drag-lib", "drag-keys"])
    d.flow("The painter: whole screens from a ViewModel", [
        ("A ViewModel", "The finished description of a screen, built by a server or by Rachana."),
        ("The painter", "Paints whole screens from it: grids, charts, maps, forms and live updates."),
        ("Who uses it", "Rachana paints with it. Rūpaka and the GenUI sample vendor it. Drishti serves its libraries to the console."),
    ], ["el-painter", "el-fits", "el-console"], box_h=2.9)
    d.two_col("The server computes every figure; Elements draws it",
              ("The rule", ["The server computes every figure; Elements draws it.", "In the console every total is the server's."]),
              ("The one exception", ["The client-side pivot is for pages without a server."]),
              ["el-server", "bm-pivot-server", "bm-pivot-client"])
    d.chapter_opener("03", "Evidence", "Evidence: the grid engine at one million rows, measured without a browser.")
    d.tiles("The grid engine at {fig:F-BM-GRID-ROWS} rows", [
        ("synthetic rows in the page", "{fig:F-BM-GRID-ROWS}"),
        ("scroll frame, median", "{fig:F-BM-GRID-FRAME-MED}"),
        ("scroll frame, 99th percentile", "{fig:F-BM-GRID-FRAME-P99}"),
        ("scroll frame, the worst one", "{fig:F-BM-GRID-FRAME-MAX}"),
        ("sort by a number", "{fig:F-BM-GRID-SORT}"),
        ("heap at the end", "{fig:F-BM-GRID-HEAP}"),
    ], ["bm-grid", "bm-grid-frame", "bm-grid-cmd", "bm-machine", "el-bench"], cols=3,
        caption=["Measured without a browser, on one workstation: the visible window at a random position and the text of every drawn cell. One run.",
                 "A frame costs well under a millisecond."])
    d.chapter_opener("04", "Operating it", "Operating it: the release tree, the policy for markup and browser support.")
    d.bullets("The release tree", [
        "The one form Elements is handed over in: built from a tag, offline and reproducible, as a folder and a zip.",
        "It lists every file's bytes and SHA-{fig:F-EL-SHA} hash.",
        "Or pack just the libraries you pick into two files.",
        "A page may require Trusted Types: every place the libraries turn text into markup goes through one policy, and a guard test finds no sink without it and no eval.",
        "Browsers: the current and previous major versions of Chrome, Edge, Firefox and Safari."],
        ["el-rt", "el-rt2", "el-pack", "el-tt", "el-browsers"])
    d.chapter_opener("05", "Roadmap", "Roadmap: designs for the painter that are not part of the release.")
    s = d.content("What comes next", ["el-rm-intro", "el-rm-1", "el-rm-2", "el-rm-3", "el-rm-4", "el-old"])
    d.rows_list(s, T.MARGIN, 1.9, 12.13, [
        ("Producing a ViewModel", "Helpers for Python, Java and Node, a linter that explains a ViewModel's problems, a views playground and an upgrade tool between contract versions.", "PLANNED"),
        ("The contract", "More patch operations on live frames, safety and size limits in the contract, and actions from a panel to the host.", "PLANNED"),
        ("Handle and options", "More handle methods and options, and speed budgets for streaming in the browser.", "PLANNED"),
    ], 1.0, name_w=2.9, size=16)
    s.text(T.MARGIN, 5.1, 12.1, 1.3, ["Writing a few lines of Sutra for a live screen belongs to Rachana's roadmap.",
                                       "Already done: a page names the fine libraries it uses, and a scan renames the coarse names of an existing page."],
           size=16, bullet=True, space_after=6, count_bullets=True, name="Roadmap notes")
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, the libraries by family, and related documents.")
    d.derivation(extra_rows=[("Libraries {fig:F-EL-LIBRARIES}", "Counted, not derived: entries of the elements folder named drishti-, at the cited source",
                              "the repository tree", "Elements README, The libraries"),
                             ("Grid timings", "Measured, not derived: one run of the grid engine without a browser",
                              "{fig:F-BM-GRID-ROWS} synthetic rows", "Benchmark document, the grid engine at one million rows")],
                 facts=["el-libs", "bm-grid"])
    fams = _family_rows()
    merged = []
    small = []
    for n, names in fams:
        if len(names) <= 2:
            small.append((n, names))
        else:
            merged.append((n, names))
    merged.append((", ".join(n for n, _ in small), [x for _, nm in small for x in nm]))
    d.table_slide("The libraries by family (reference table)", ["Family", "Libraries (every name begins with drishti-)"],
                  [[n, ", ".join(names)] for n, names in merged], [2.2, 9.93], ["el-names"], size=10)
    d.related(["Using Elements: the widgets", "Views: the painter", "Events", "The libraries", "Design", "Recipes: how a host gets the libraries",
               "The gallery: every component live"], ["el-docs", "el-docs2", "el-docs3"])
