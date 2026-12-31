# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Rachana and the Sutra language. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact, ORG

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Rachana and Sutra",
    "stem": "Drishti-Rachana-and-Sutra",
    "subject": "Rachana and the Sutra language: describe a screen, supply the data, get a UI",
    "keywords": "Drishti; Rachana; Sutra; ViewModel; GenUI; Studio",
    "date": "2026-12-31",
    "date_text": "December 2026",
    "audience_line": "For developers and analysts who write screens",
    "allowed_numbers": ["2026", "21", "20", "3.13", "3.10", "1", "3", "9"]  # the last three sit in the sample Sutra,
}

R = "README.md"
FACTS = [
    Fact("ra-tagline", "RA", R, 23, "Describe a screen. Supply the data. Get a fast, professional UI."),
    Fact("ra-sutra", "RA", R, (25, 26), "that says what a screen shows and where each value comes from"),
    Fact("ra-viewmodel", "RA", R, (25, 27), "plain JSON: every title, figure, column and row worked out"),
    Fact("ra-elements", "RA", R, (26, 27), "paints it with Drishti Elements"),
    Fact("ra-safe", "RA", R, (27, 28), "A Sutra holds no code and no pixels, so it is safe to review, to keep in version control and to have an AI assistant write"),
    Fact("ra-sample", "RA", R, (31, 39), "sutra: sales-overview"),
    Fact("ra-sample2", "RA", R, (38, 39), "group($.sales, 'region', 'revenue')"),
    Fact("org-safe", "ORG", "", None, "Nothing generated runs."),
    Fact("ra-compiler", "RA", R, 49, "one reference implementation in Java; built for JavaScript (TeaVM); Python runs that bundle on V8; byte-identical answers everywhere"),
    Fact("ra-protocol", "RA", R, 47, "tables as JSON, Arrow or NDJSON rows; paging, filters, grouping, graph sampling and distinct values; live keyed patches over SSE or WebSocket"),
    Fact("ra-libs", "RA", R, 52, "ten libraries, 192 fragments"),
    Fact("ra-libs-table", "RA", R, (158, 160), "Typed fragments"),
    Fact("ra-libs-domains", "RA", R, (161, 169), "regulatory"),
    Fact("ra-libs-doc", "RA", R, 104, "the ten libraries, the doc block"),
    Fact("ra-studio", "RA", R, 51, "a visual editor"),
    Fact("ra-studio-ed", "RA", "docs/WRITING_SUTRAS.md", 1066, "Studio is the visual editor of a folder of Sutras"),
    Fact("ra-passage", "RA", R, 102, "the passage of words the Studio turns into a Sutra"),
    Fact("ra-genui", "RA", R, 53, "rows never pass through the model"),
    Fact("ra-genui-nine", "RA", R, 53, "nine MCP tools"),
    Fact("ra-paths", "RA", "docs/GENUI_KIT.md", (46, 48), "table shapes (column names and types)"),
    Fact("ra-paths2", "RA", "docs/GENUI_KIT.md", (49, 50), "the agent names a table's source, the kit fetches it as the user"),
    Fact("ra-conf", "RA", R, 48, "any runtime that passes them is Rachana"),
    Fact("ra-conf-split", "RA", R, 48, "a generated split run that streams each sutra case in frames"),
    Fact("ra-older", "RA", R, 150, "A Sutra of an older level compiles byte for byte in a later release"),
    Fact("ra-modes", "RA", R, (58, 64), "Static | analysts"),
    Fact("ra-modes2", "RA", R, (62, 64), "Python app | Flask and FastAPI teams"),
    Fact("ra-install", "RA", R, 68, "never from a package registry"),
    Fact("ra-reqs", "RA", R, (72, 74), "Node | 20 or later"),
    Fact("ra-rm-intro", "RA", "docs/ROADMAP.md", (4, 6), "Everything here is a proposal"),
    Fact("ra-rm-additive", "RA", "docs/ROADMAP.md", (5, 6), "Growth inside major 1 is additive"),
    Fact("ra-rm-1", "RA", "docs/ROADMAP.md", (13, 15), "the same bytes in Java, JavaScript and Python"),
    Fact("ra-rm-2", "RA", "docs/ROADMAP.md", (77, 78), "none runs code"),
    Fact("ra-rm-3", "RA", "docs/ROADMAP.md", (124, 125), "the language has no AI key"),
    Fact("ra-rm-4", "RA", "docs/ROADMAP.md", (144, 145), "a Sutra is drawable as soon as its head"),
    Fact("ra-rm-5", "RA", "docs/ROADMAP.md", (151, 152), "writes a few lines of Sutra"),
    Fact("ra-lang18", "RA", R, 46, "levels 1.0 to 1.8"),
    Fact("ra-looks", "RA", "CHANGELOG.md", 62, "the looks of a chart"),
    Fact("ra-looks2", "RA", "CHANGELOG.md", 62, "never a hex colour: the theme owns colour"),
    Fact("ra-fmt", "RA", "CHANGELOG.md", 58, "a chart figure with its own format"),
    Fact("ra-map-drill", "RA", "CHANGELOG.md", 60, "drill: true"),
    Fact("ra-box", "RA", "CHANGELOG.md", 60, "a box chart's outliers"),
    Fact("ra-live-bucket", "RA", "CHANGELOG.md", 60, "a live chart's bucket"),
    Fact("ra-docs", "RA", R, (98, 114), "WRITING_SUTRAS.md"),
    Fact("ra-docs2", "RA", R, (108, 111), "PROTOCOL.md"),
    Fact("ra-docs3", "RA", R, (110, 111), "GENUI_KIT.md"),
    Fact("new-apps", "RA15", "README.md", 46, "pages linked by one application document, with flows in steps"),
    Fact("new-code", "RA15", "README.md", 47, "drawn by a reviewed script in a sandbox, with a static check"),
    Fact("new-tools", "RA15", "README.md", 48, "a tool-call log, off as shipped"),
    Fact("new-data", "RA15", "README.md", 49, "Data sources for SQL and REST tables from one file"),
]

SUTRA = """sutra: sales-overview
version: 1
title: { id: "'Sales overview'" }
data:
  sales: { table: sales, key: [region, product, month] }
panels:
  - { id: revenue, kind: metric, label: Revenue,
      value: "sum($.sales, 'revenue')", fmt: amount0, span: 3 }
  - { id: by-region, kind: hbar, title: Revenue by region,
      rows: "group($.sales, 'region', 'revenue')",
      label: label, value: value, span: 9 }"""


def build(d):
    img = lambda n: os.path.join(HERE, "img", n)
    d.title("Drishti Rachana and the Sutra language", "Describe a screen, supply the data, get a UI", facts=["ra-tagline"],
            tagline="Screens become assembly, not writing")
    d.summary([
        ("What it is", "A language, a compiler and a set of libraries. A Sutra, a short YAML file, says what a screen shows and where each value comes from."),
        ("How it works", "Rachana compiles the Sutra with your data into a ViewModel, plain JSON, and Drishti Elements paints it."),
        ("Why it is safe", "A Sutra holds no code and no pixels: it can be reviewed, kept in version control and drafted by an assistant, and a checker can refuse it."),
        ("What is in it", "The specification, the Data Protocol, a conformance suite, one compiler for three runtimes, {fig:F-RA-LIBRARIES} fragment libraries, a visual editor and a GenUI kit."),
        ("What is proposed", "Further growth of the expression language and the document model, as proposals only.", "PROPOSED"),
    ], ["ra-sutra", "ra-viewmodel", "ra-safe", "ra-libs", "ra-rm-intro"],
        "Five questions: what it is, how it works, why it is safe, what is in it, what is proposed.")
    d.chapter_opener("01", "Why", "Why: a screen is a short document, not a program; that makes it safe to review and to have an assistant write.")
    d.two_col("A screen is a short document, not a program",
              ("A Sutra says", ["What a screen shows.", "Where each value comes from."]),
              ("Rachana does the rest", ["It compiles the Sutra with your data into a ViewModel: every title, figure, column and row worked out.",
                                         "Drishti Elements paints the ViewModel: grids, charts, maps, pivots, forms and live updates."]),
              ["ra-sutra", "ra-viewmodel", "ra-elements"])
    d.bullets("Safe to review, to version and to have an assistant write", [
        "A Sutra holds no code and no pixels.",
        "So it is safe to review, to keep in version control and to have an AI assistant write.",
        "A checker can refuse a Sutra that is wrong; nothing generated runs."], ["ra-safe", "org-safe"])
    d.chapter_opener("02", "How it works", "How it works: one Sutra, one compiler, three runtimes, the Data Protocol, libraries, Studio and the GenUI kit.")
    d.code("A Sutra, end to end", SUTRA, ["ra-sample", "ra-sample2"],
           side=["The README's sample, without its first line: the language header carries a level number.",
                 "One table of sales, keyed by region, product and month.",
                 "Two panels: a figure and a bar chart, each value an expression over the data."], code_w=7.6, size=13)
    d.flow("One compiler, three runtimes, the same bytes", [
        ("Java", "The reference implementation of the compiler."),
        ("JavaScript", "The same compiler, built for JavaScript."),
        ("Python", "Python runs that bundle on V8."),
    ], ["ra-compiler"], note=["Byte-identical answers everywhere."], box_h=2.3)
    d.cards("The Data Protocol", [
        ("Tables", "Tables as JSON, Arrow or NDJSON rows."),
        ("Asking", "Paging, filters, grouping, graph sampling and distinct values."),
        ("Live", "Live keyed patches over SSE or WebSocket; an in-process bridge."),
    ], ["ra-protocol"], card_h=3.0, size=20)
    d.tiles("Fragment libraries", [("libraries", "{fig:F-RA-LIBRARIES}"), ("typed fragments", "{fig:F-RA-FRAGMENTS}")], ["ra-libs", "ra-libs-table", "ra-libs-doc", "ra-libs-domains"],
            cols=2, tile_h=1.5,
            caption=["Core, finance, market-risk, credit-risk, liquidity, treasury, regulatory, genomics, ops and ai.",
                     "Typed fragments, each with a doc block. Your own with rachana lib."])
    d.image_side("Studio", img("studio-canvas-b.jpg"), "Rachana Studio: fields, a passage of words, the page and its properties, with synthetic data",
                 "Studio on a page of figures and a bar chart. Synthetic data.",
                 ["A visual editor over the same Sutra.", "A palette of library fragments and a live preview.",
                  "The passage of words the Studio turns into a Sutra."], ["ra-studio", "ra-studio-ed", "ra-passage"], img_w=6.8, side_size=18)
    d.bullets("The language grows by adding, never by changing", [
        "Every language level is read by the compiler; a Sutra of an older level compiles byte for byte.",
        "A chart's looks are words of the panel: label density and position, label style, axes, legend, tones and small multiples. Tones are words, never a hex colour: the theme owns colour.",
        "A chart figure may carry its own format.",
        "A map drills into a clicked country; a box chart names the server's outliers and counts; a live chart asks for time buckets.",
        "The server works every figure out; the Sutra only says where it goes."],
        ["ra-lang18", "ra-looks", "ra-looks2", "ra-fmt", "ra-map-drill", "ra-box", "ra-live-bucket"])
    d.bullets("From one page to an application", [
        "Pages are linked by one application document, with flows in steps, edited tables that send change requests, what-if and preview.",
        "A code panel is drawn by a reviewed script in a sandbox, with a static check and one declaration hash.",
        "The GenUI kit's application tools describe, check, preview, drive, test and propose; their call log is off as shipped.",
        "SQL and REST tables come from one file, and a form's approval is stamped by the server."],
        ["new-apps", "new-code", "new-tools", "new-data"])
    d.table_slide("The GenUI kit", ["", "Control path", "Data path"], [
        ["**Carries**", "fragment docs, table shapes (column names and types), the Sutra text, problems, board ids", "rows"],
        ["**Through the model**", "yes", "never: the agent names a table's source, the kit fetches it as the user"],
        ["**Checked by**", "the compiler and the kit's rules", "the data tool's and Drishti's own rights, applied to the user"],
    ], [2.6, 5.0, 4.53], ["ra-genui", "ra-genui-nine", "ra-paths", "ra-paths2"], size=16,
        below="The kit has {fig:F-RA-MCP-TOOLS} MCP tools to write a screen, and application tools beside them, that let an agent build a checked, live screen from the libraries. Rows never pass through the model.")
    d.chapter_opener("03", "Evidence", "Evidence: a conformance suite defines the language.")
    d.bullets("The conformance suite defines the language", [
        "Cases in {fig:F-RA-CONF-AREAS} areas: a Sutra plus data in, the exact result out.",
        "A generated split run streams each sutra case in frames and checks it against the whole compile.",
        "Any runtime that passes the cases is Rachana.",
        "A Sutra of an older level compiles byte for byte in a later release."], ["ra-conf", "ra-conf-split", "ra-older"])
    d.chapter_opener("04", "Operating it", "Operating it: five ways to use Rachana, installed from the checkout.")
    d.table_slide("Five ways to use it; installed from the checkout", ["Mode", "For", "How"], [
        ["Static", "analysts", "Sutras plus CSV, JSON or Arrow files; one command writes a site that needs no backend"],
        ["Embedded", "app developers", "the view element plus a Sutra inside any web app, on your own Data Protocol endpoint"],
        ["Python app", "Flask and FastAPI teams", "mount Sutras, expose tables, stream changes"],
        ["Server", "teams", "Sutras over files, databases and REST; live updates, sign-in, edits with approvals"],
        ["Drishti", "enterprises", "the Drishti product, built on Rachana"],
    ], [2.0, 3.2, 6.93], ["ra-modes", "ra-modes2", "ra-install", "ra-reqs"], size=15,
        below="Installed from the checkout, never from a package registry. It needs a current JDK, Node 20 or later and Python 3.13 (3.10 is the minimum).")
    d.chapter_opener("05", "Roadmap", "Roadmap: proposals for later language growth, none of it built.")
    s = d.content("Proposed language growth", ["ra-rm-intro", "ra-rm-additive", "ra-rm-1", "ra-rm-2", "ra-rm-3", "ra-rm-4", "ra-rm-5"])
    s.pill("PROPOSED", T.MARGIN, 1.85)
    s.text(2.1, 1.8, 10.6, 0.4, "Every item is a proposal. Growth inside the first major version is additive.", size=16, anchor="m", name="Roadmap intro")
    rows = [("Expressions", "One expression language for a data screen: the same bytes in Java, JavaScript and Python, and a value that can explain how it was computed."),
            ("The document model", "Additions that an older painter ignores safely or refuses with words; none runs code."),
            ("MCP tools and evaluation", "What the GenUI kit still has to deliver; the language has no AI key."),
            ("Streaming", "A Sutra is drawable as soon as its head is complete, and each further panel arrives as it is written."),
            ("Sutra for everyone", "A few lines of Sutra, in a file or a playground, give a live screen.")]
    d.rows_list(s, T.MARGIN, 2.4, 12.13, rows, 0.82, name_w=3.3, size=16)
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(extra_rows=[
        ("Libraries {fig:F-RA-LIBRARIES} and fragments {fig:F-RA-FRAGMENTS}", "Counted, not derived: folders under the libraries folder, and fragment files under them, at the release tag",
         "the repository tree", "Rachana README, Libraries"),
        ("Conformance areas {fig:F-RA-CONF-AREAS}", "Counted, not derived: folders under the conformance folder at the release tag",
         "the repository tree", "Rachana README, What it is made of"),
    ], facts=["ra-libs", "ra-conf"])
    d.related(["The tutorial: four hands-on parts", "Writing Sutras: the language, libraries and Studio", "The specification",
               "The Data Protocol", "The conformance suite", "The GenUI kit", "The deck Drishti Elements"], ["ra-docs", "ra-docs2", "ra-docs3"])
