# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Rupaka. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Rūpaka",
    "stem": "Drishti-Rupaka",
    "subject": "Drishti Rūpaka: BI and GenBI on Sutra, one designer, numbers computed on the server",
    "keywords": "Drishti; Rupaka; BI; GenBI; Sutra; dashboards",
    "date": "2026-12-29",
    "date_text": "December 2026",
    "audience_line": "For analysts and BI leads",
    "allowed_numbers": ["2026", "99", "95", "3.10"],
}

R = "README.md"
B = "docs/admin/BENCHMARK.md"
FACTS = [
    Fact("ru-tag", "RU", R, 4, "BI and GenBI on Sutra: one dashboard document, one designer, numbers computed on the server"),
    Fact("ru-what", "RU", R, (6, 7), "You write it, drag it, or describe it in a passage"),
    Fact("ru-checked", "RU", R, (6, 7), "that is checked, live and explainable"),
    Fact("ru-two", "RU", R, (7, 8), "It runs in two forms from one code base"),
    Fact("ru-granted", "RU", R, 8, "granted per user or role"),
    Fact("ru-covers", "RU", R, 32, "Reports on a model, boards, governance, themes and Python visuals, served as Sutra"),
    Fact("ru-designer", "RU", R, 33, "The canvas of Rachana Studio"),
    Fact("ru-designer2", "RU", R, 32, "a report page with cross-filtering"),
    Fact("ru-passage", "RU", R, 34, "Passage to Design Brief to board, then tweak or design afresh, all from the UI; AI is optional"),
    Fact("ru-compute", "RU", R, 35, "push-down, thinning, streamed Arrow, honest caps"),
    Fact("ru-looks", "RU", R, 34, "Charts with their looks as words of the panel"),
    Fact("ru-histogram", "RU", R, 34, "a histogram of a numeric field with a drag brush that filters every other panel"),
    Fact("ru-matrix-map", "RU", R, 34, "matrices with a colour scale per figure, maps that zoom into a clicked country and box charts"),
    Fact("ru-live-chart", "RU", "CHANGELOG.md", 59, "The live chart leaves the old painter"),
    Fact("ru-map-filter", "RU", "CHANGELOG.md", 58, "A map filters by a click and shades a zoomed country's regions"),
    Fact("ru-functions", "RU", R, 36, "User Python and Java analytic functions on the pivot function contract"),
    Fact("ru-uploads", "RU", R, 37, "Per-user private uploads (CSV, JSON, Parquet) and sharing of boards and data"),
    Fact("ru-bedrock", "RU", R, 38, "Rachana and Elements as the bedrock"),
    Fact("ru-standalone", "RU", R, 57, "only through the published API"),
    Fact("ru-nocopy", "RU", R, 58, "It holds no copy of the data and works out no figure"),
    Fact("ru-user-rules", "RU", R, 59, "as the person the token names, with their row rules and masks"),
    Fact("ru-needs", "RU", R, 62, "Python 3.10 or later with PyYAML"),
    Fact("ru-noinstall", "RU", R, 62, "nothing is installed"),
    Fact("ru-token", "RU", R, 63, "a config file that holds a token is refused"),
    Fact("ru-controls", "RU", R, 84, "the host filters nothing itself"),
    Fact("ru-token-scope", "RU", R, 60, "a personal API token"),
    Fact("ru-exit", "RU", "CHANGELOG.md", 88, "The setting goes in i11 when the ported browser tests are green under sutra"),
    Fact("ru-nine", "RU", "CHANGELOG.md", 84, "Nine more visual types leave the old painter"),
    Fact("ru-matrix-box", "RU", "CHANGELOG.md", 62, "Matrix, map and box leave the old painter"),
    Fact("bm-pivot-limits", "FW", B, (204, 205), "other lanes running beside it"),
    Fact("bm-pivot-read", "FW", B, 232, "one run, one machine"),
    Fact("bm-pivot-chart", "FW", B, (228, 229), "the thinning together"),
    Fact("bm-machine", "FW", B, 91, "measured on one developer workstation"),
    Fact("bm-thinned", "FW", B, (229, 230), "the points in and out, the method, the rule in words"),
    Fact("bm-refused", "FW", B, (233, 233), "is refused, not cut"),
    Fact("bm-gate", "FW", B, (290, 292), "A small, always-on guard for the BI engine"),
    Fact("bm-gate-fig", "FW", B, (313, 318), "warm p95"),
    Fact("bm-gate-limits", "FW", B, (310, 311), "One run on the reference workstation"),
    Fact("ru-docs", "RU", R, 96, "QA_GUIDE.md"),
    Fact("ru-docs2", "RU", R, 98, "ARCHITECTURE_AND_DESIGN.md"),
    Fact("ru-docs3", "RU", R, 100, "own README, Help, guide and tutorial"),
]


def build(d):
    img = lambda n: os.path.join(HERE, "img", n)
    d.title("Drishti Rūpaka", "BI and GenBI on Sutra", facts=["ru-tag"], tagline="One dashboard document, one designer, numbers computed on the server")
    d.summary([
        ("What it is", "The business-intelligence product of the platform. You write a board, drag it, or describe it in a passage, and get a Sutra that is checked, live and explainable."),
        ("What is different", "One dashboard document, one designer, and numbers computed on the server."),
        ("What is in it", "Reports on a model, boards, governance, themes and Python visuals, served as Sutra; very large data handled on the server."),
        ("Two forms", "A module in Drishti, granted per user or role, and a standalone host that reads only through the published API."),
        ("Where it is going", "Matrix, map, box, live chart and the explorer views are now drawn by the Sutra painter. The old painter goes when its exit condition is met.", "PLANNED"),
    ], ["ru-tag", "ru-what", "ru-covers", "ru-two", "ru-matrix-box", "ru-nine", "ru-exit"],
        "Five questions: what it is, what is different, what is in it, the two forms, where it is going.")
    d.chapter_opener("01", "Why", "Why: one dashboard document, one designer, and numbers that the server computes.")
    d.bullets("One dashboard document, one designer, numbers computed on the server", [
        "One dashboard document: a board is a Sutra, the Rachana screen description.",
        "Design on the canvas of Rachana Studio or in the report designer, with a report page and cross-filtering.",
        "Numbers computed on the server, as the user, with their row rules and masks.",
        "Rachana and Elements are the bedrock."], ["ru-tag", "ru-designer", "ru-user-rules", "ru-bedrock"])
    d.chapter_opener("02", "How it works", "How it works: a board is a Sutra; write it, drag it or describe it; one designer; server-side compute; two forms.")
    d.bullets("A board is a Sutra", [
        "Reports on a model, boards, governance, themes and Python visuals are all served as Sutra.",
        "One BI dialect, with an analytic profile.",
        "A board is checked, live and explainable."], ["ru-covers", "ru-checked"])
    d.flow("Write it, drag it, or describe it in a passage", [
        ("Passage", "Describe the board in words."),
        ("Design Brief", "The passage becomes a brief."),
        ("Board", "The brief becomes a board: tweak it, or design afresh, all from the UI."),
    ], ["ru-what", "ru-passage"], note=["Or write the Sutra, or drag the board together in the designer.", "AI is optional."], box_h=2.3)
    d.image_side("The designer and the report page", img("report-cross-filter.jpg"), "A Rupaka report page with cross-filtering on the rates desk, synthetic data",
                 "A report page with a cross-filter on one desk. Synthetic data.",
                 ["The report designer, and the canvas of Rachana Studio, hosted in Drishti.", "Properties, rules and the passage flow.", "A report page with cross-filtering."],
                 ["ru-designer", "ru-designer2"], img_w=7.3, side_size=18)
    d.bullets("Charts, maps and live charts from the server's figures", [
        "A chart takes its looks as words of the panel: label density, position and style, value and category axes, legend, tone-word colours and small multiples.",
        "A histogram of a numeric field has a drag brush that filters every other panel.",
        "A matrix has a colour scale per figure; a map zooms into a clicked country, shades its regions and filters by a click; a box chart shows the server's outliers.",
        "A live chart is a plain line chart that keeps its points on the report page.",
        "All of it is drawn by the Elements painter from figures the server computed."],
        ["ru-looks", "ru-histogram", "ru-matrix-map", "ru-map-filter", "ru-live-chart"])
    d.bullets("Server-side compute for large data", [
        "Push-down, thinning, streamed Arrow and honest caps.",
        "A chart is thinned on the server, and its answer carries the points in and out, the method and the rule in words.",
        "A view that is too large is refused, not cut."], ["ru-compute", "bm-thinned", "bm-refused"])
    d.two_col("Two forms from one code base",
              ("A module in Drishti", ["Installed as a module and granted per user or role.", "Uses the framework's own server and rules."]),
              ("A standalone host", ["A thin process of its own that reads a Drishti server only through the published API.",
                                     "It holds no copy of the data and works out no figure: the server computes every number."]),
              ["ru-two", "ru-granted", "ru-standalone", "ru-nocopy"])
    d.two_col("Your own functions and your own data",
              ("Functions", ["User Python and Java analytic functions, on the pivot function contract."]),
              ("Data", ["Per-user private uploads: CSV, JSON and Parquet.", "Sharing of boards and data, managed from the UI."]),
              ["ru-functions", "ru-uploads"])
    d.chapter_opener("03", "Evidence", "Evidence: the framework's benchmark rows for a pivot and thinned charts, and the always-on speed gate.")
    d.tiles("Measured: a pivot and thinned charts over {fig:F-BM-PIVOT-ROWS} rows", [
        ("Pivot over {fig:F-BM-PIVOT-ROWS} rows, first ask", "{fig:F-BM-PIVOT-COLD}"),
        ("The same pivot, median of three asks", "{fig:F-BM-PIVOT-WARM}"),
        ("Java heap, capped for the run", "{fig:F-BM-HEAP-CAP}"),
        ("Thinned line chart of it, first ask", "{fig:F-BM-CHART-COLD}"),
        ("The same chart, median of three asks", "{fig:F-BM-CHART-WARM}"),
        ("Peak memory of the whole run; {fig:F-BM-HEAP-USED} of it Java heap", "{fig:F-BM-PEAK-RSS}"),
    ], ["bm-pivot-limits", "bm-pivot-read", "bm-pivot-chart", "bm-machine"], cols=3,
        caption=["One run on one workstation ({fig:F-BM-MACHINE}), with other work running beside it. These are the framework's benchmark rows; the chart is thinned on the server.",
                 "It shows what one node needs for this path, not what your data will do."])
    d.tiles("An always-on speed gate", [
        ("one model query, first ask", "{fig:F-BM-GATE-COLD}"),
        ("budget for the first ask", "{fig:F-BM-GATE-COLD-BUDGET}"),
        ("the same query again, 95th percentile", "{fig:F-BM-GATE-P95}"),
        ("budget for the repeat", "{fig:F-BM-GATE-P95-BUDGET}"),
    ], ["bm-gate", "bm-gate-fig", "bm-gate-limits"], cols=4,
        caption="A small guard for the BI engine that runs in every release check: it fails the build if the engine grows slower or hungrier than its budgets. One run on the reference workstation.")
    d.chapter_opener("04", "Operating it", "Operating it: access follows the user; the standalone host holds no token in a file.")
    d.bullets("Granted per user or role; the token carries the person's rules", [
        "As a module, Rūpaka is granted per user or role.",
        "The standalone host acts as the person the token names, with their row rules and masks.",
        "The token is a personal API token of the user. A config file that holds a token is refused: it comes from the environment.",
        "The host filters nothing itself: a slicer's list and its choices go through the server.",
        "It needs Python 3.10 or later with PyYAML; nothing is installed."], ["ru-granted", "ru-user-rules", "ru-token", "ru-token-scope", "ru-controls", "ru-needs", "ru-noinstall"])
    d.chapter_opener("05", "Roadmap", "Roadmap: more report visuals move to the Sutra painter; the old painter goes when its exit condition is met.")
    s = d.content("What comes next", ["ru-matrix-box", "ru-nine", "ru-exit"])
    s.text(T.MARGIN, 1.85, 12.1, 1.2, ["Matrix, map, box, live chart and the explorer views are now drawn by the Sutra painter, from the server's figures. The Studio canvas preview and the standalone host always use it."],
           size=18, name="Today")
    items = [("PLANNED", "The old painter and its setting go once the ported browser tests are green under the Sutra painter.")]
    y = 3.4
    for pill, txt in items:
        s.pill(pill, T.MARGIN, y + 0.07)
        s.text(2.2, y, 10.5, 0.8, txt, size=20, anchor="m", name="Roadmap item")
        y += 0.9
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(extra_rows=[
        ("Pivot and chart timings", "Measured, not derived: one run; first ask, then the median of three; Java heap capped",
         "{fig:F-BM-PIVOT-ROWS} synthetic rows", "Benchmark document, the pivot over ten million rows"),
        ("Speed gate", "Measured, not derived: one run of the gate on the reference workstation, against its budgets",
         "one model query", "Benchmark document, the BI scale gate")], facts=["bm-pivot-read", "bm-gate"])
    d.related(["Deployment guide", "QA guide", "IDE guide", "Architecture and design", "The module's guide and tutorial", "The deck Drishti Platform Overview"],
              ["ru-docs", "ru-docs2", "ru-docs3"])
