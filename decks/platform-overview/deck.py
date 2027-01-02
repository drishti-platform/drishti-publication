# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck (a): the platform overview. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact, ORG

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Platform Overview",
    "stem": "Drishti-Platform-Overview",
    "subject": "An overview of the Drishti platform: what it is, how it works, the evidence, how it is run and what is planned",
    "keywords": "Drishti; platform; analytics; explainable; overview",
    "date": "2027-01-02",
    "date_text": "January 2027",
    "audience_line": "For architects, risk heads, developers and analysts",
    "allowed_numbers": ["2026", "2027", "99"],  # a year; "99th percentile",
}

R, D = "README.md", "docs/admin/BENCHMARK.md"
OG = "docs/guides/OPERATIONS_GUIDE.md"
UG = "docs/guides/USER_GUIDE.md"
AR = "docs/architecture/ARCHITECTURE.md"
VG = "modules/banking/guides/VAR_GUIDE.md"
EG = "modules/banking/guides/EXPOSURE_GUIDE.md"
FACTS = [
    Fact("pn-name", "FW17", "RELEASE_NOTES.md", 20, "under one public name"),
    Fact("pn-caller", "FW17", "RELEASE_NOTES.md", 33, "previews are read with only the modules that person is entitled to"),
    Fact("pn-pivot", "FW17", "RELEASE_NOTES.md", 33, "A module's pivot sources"),
    Fact("pn-limited", "FW17", "docs/OVERVIEW.md", 15, "limited availability"),
    Fact("pn-labels", "FW17", "docs/OVERVIEW.md", 29, "shows how a field is built on Drishti"),
    Fact("pn-back", "FW17", "docs/UPGRADE.md", 28, "This copy is your way back"),
    Fact("jb-page", "FW16", "RELEASE_NOTES.md", 47, "One page of everything the server does on a clock"),
    Fact("jb-one", "FW16", "RELEASE_NOTES.md", 59, "Everything timed is a job you can list"),
    Fact("ap-complete", "FW16", "RELEASE_NOTES.md", 48, "can run long jobs with progress, take file uploads, receive server notices"),
    Fact("fw-tagline", "FW", R, (14, 16), "Any data. Any domain. One grammar."),
    Fact("fw-sentinel", "FW", R, (14, 16), "Drishti is its sentinel."),
    Fact("fw-what", "FW", R, (20, 24), "explains every figure: where it came from, how it was calculated and why it moved"),
    Fact("fw-lives", "FW", R, (20, 22), "connects to data where it lives"),
    Fact("fw-described", "FW", R, (22, 23), "are described, not coded"),
    Fact("fw-access", "FW", R, (23, 24), "roles, masks, four eyes and an audit trail"),
    Fact("fw-never-invents", "FW", R, 24, "Drishti never invents a number"),
    Fact("fw-genui", "FW", R, (26, 29), "with no generated code to trust"),
    Fact("fw-alone", "FW", R, (29, 31), "The same parts work outside Drishti"),
    Fact("fw-field-module", "FW", R, (40, 42), "a field of your own is a new module"),
    Fact("fw-modules-ship", "FW", R, (40, 42), "Reference data, external data, news and events, and market data are the modules that ship"),
    Fact("fw-admin-modules", "FW", R, (42, 44), "An administrator adds and removes modules on a running single server and grants them to roles"),
    Fact("fw-app-own-repo", "FW", R, (57, 59), "A whole application of one field is its own repository"),
    Fact("fw-four-parts", "FW", R, 69, "It is built from four parts"),
    Fact("fw-kernel", "FW", R, 73, "domain-free"),
    Fact("fw-console", "FW", R, 74, "in front of one kernel or a cluster"),
    Fact("fw-engines", "FW", R, 75, "or written in Python and named in a module's module.yaml with no Java at all"),
    Fact("fw-modules", "FW", R, 76, "never brings connectors or credentials"),
    Fact("fw-no-install", "FW", R, (125, 126), "Drishti never makes an environment and never installs a package"),
    Fact("fw-production", "FW", R, (153, 157), "an upgrade switches one link and a rollback switches it back"),
    Fact("fw-docs", "FW", R, (177, 193), "DEPLOYMENT_AND_QA_GUIDE.md"),
    Fact("fw-counts", "FW", R, 201, "sample data and vendored libraries not counted"),
    Fact("fw-counts-table", "FW", R, (216, 233), "lines of product code"),
    Fact("bm-machine", "FW", D, 91, "measured on one developer workstation"),
    Fact("bm-pivot-limits", "FW", D, (204, 205), "other lanes running beside it"),
    Fact("bm-pivot-read", "FW", D, 232, "one run, one machine"),
    Fact("bm-pivot-chart", "FW", D, (228, 229), "the thinning together"),
    Fact("bm-grid", "FW", D, (328, 330), "One million synthetic rows of ten columns"),
    Fact("bm-grid-frame", "FW", D, (344, 345), "A frame costs well under a millisecond"),
    Fact("bm-grid-server", "FW", D, (347, 348), "in the console every total is the server's"),
    Fact("lv-stream", "FW", "RELEASE_NOTES.md", 41, "Every followed visual of every page and tab a person has open rides one stream"),
    Fact("cg-off", "FW", "docs/guides/CLUSTER_GUIDE.md", (57, 58), "It is off by default"),
    Fact("cg-three", "FW", "docs/guides/CLUSTER_GUIDE.md", (552, 553), "The smallest highly available Drishti is three identical machines"),
    Fact("ra-sutra", "RA", R, (25, 26), "Rachana compiles it with your data into a ViewModel"),
    Fact("ra-safe", "RA", R, (27, 28), "A Sutra holds no code and no pixels"),
    Fact("ra-compiler", "RA", R, 49, "byte-identical answers everywhere"),
    Fact("ra-conf", "RA", R, 48, "any runtime that passes them is Rachana"),
    Fact("ra-mcp", "RA", R, 53, "rows never pass through the model"),
    Fact("ra-registry", "RA", R, 68, "never from a package registry"),
    Fact("ra-two-paths", "RA", "docs/GENUI_ARCHITECTURE.md", (74, 75), "that absence is the design"),
    Fact("el-plain", "EL", R, (20, 23), "No framework, no build step, no CDN"),
    Fact("el-server", "EL", R, (22, 23), "The server computes every figure; Elements draws it"),
    Fact("lk-stores", "LK", R, (29, 31), "feature-identical"),
    Fact("lk-loads", "LK", R, 28, "concurrently"),
    Fact("lk-healthy", "LK", R, (28, 29), "relocation, and one maintenance command"),
    Fact("lk-not-query", "LK", R, 31, "It is not a query engine and not a catalog service"),
    Fact("lk-tck", "LK", "docs/TCK.md", (4, 6), "a store is conformant when its answer equals the others'"),
    Fact("lk-declared", "LK", "docs/TCK.md", (5, 6), "which today declares none"),
    Fact("api-engines", "API", R, (73, 74), "No engine is compiled into a host"),
    Fact("api-laws", "API", R, 87, "the sixteen laws"),
    Fact("api-same-bytes", "API", R, (102, 103), "two runs give the same bytes"),
    Fact("api-jdk", "API", R, 101, "It needs a JDK 25 and nothing else"),
    Fact("lk-rm-azure", "LK", "docs/ROADMAP.md", 20, "Azure and GCS as StorageProviders"),
    Fact("el-rm-1", "EL", "docs/ROADMAP.md", (21, 22), "Helpers for Python, Java and Node"),
    Fact("ma-flight", "MA", "README.md", 43, "remote Python workers over Arrow Flight: design only"),
    Fact("rk-jars", "RK", R, 41, "A host receives two files"),
    Fact("ai-optional", "AI", R, 12, "AI is optional by rule"),
    Fact("gn-sdk", "GN", "module.yaml", (16, 17), "built from the Module SDK alone"),
    Fact("gn-nomix", "GN", R, 14, "Genomics and Banking never mix in one install"),
    Fact("gn-invented", "GN", "docs/guide.md", (52, 54), "Everything is invented"),
    Fact("bk-app", "BK", R, (13, 15), "two modules on the one Drishti framework"),
    Fact("bk-var", "BK", "modules/banking/guides/VAR_GUIDE.md", (247, 252), "VaR 99% 112,041,646 USD"),
    Fact("bk-synthetic", "BK", R, 88, "synthetic"),
    Fact("org-what", "ORG", "", None, "explains every figure"),
    Fact("org-described", "ORG", "", None, "Screens are described, not coded."),
    Fact("org-safe", "ORG", "", None, "Nothing generated runs."),
    Fact("org-field", "ORG", "", None, "Banking risk is the first application, not the definition of the platform"),
    Fact("org-alone", "ORG", "", None, "The parts stand alone."),
    Fact("org-products", "ORG", "Repositories", None, "the Sutra language, its compiler"),
    Fact("org-apps", "ORG", "Repositories", None, "Drishti Genomics"),
    Fact("org-math", "ORG", "Repositories", None, "maths, statistics, optimisation, simulation and frames"),
    Fact("org-quant", "ORG", "Repositories", None, "and Drishti Quant, the finance formulas"),
    Fact("org-lake5", "ORG", "Repositories", None, "one storage API over Delta, Iceberg, PostgreSQL, Aerospike and memory"),
    Fact("hm-one", "FW", OG, (1102, 1103), "one file per date, mapped into memory"),
    Fact("hm-tiers", "FW", OG, 1109, "Resident"),
    Fact("hm-mapped", "FW", OG, 1110, "Mapped"),
    Fact("hm-cold", "FW", OG, 1111, "no file: the answer is read through the lake"),
    Fact("hm-stores", "FW", OG, (1105, 1106), "a reader never says which tier answered"),
    Fact("hm-fresh", "FW", OG, 1179, "Freshness"),
    Fact("hm-clean", "FW", OG, 1186, "hot files only, never the lake"),
    Fact("hm-node", "FW", OG, 1200, "node-local"),
    Fact("api10-three", "API", "README.md", 54, "API 1.0 is three surfaces, each pinned by a file a test keeps equal to the code"),
    Fact("api10-java", "API", "README.md", 58, "the plugin SPI, the module API, the Analytics API and the engine API"),
    Fact("api10-py", "API", "README.md", 59, "drishti_sdk.settings"),
    Fact("api10-http", "API", "README.md", 60, "every route under /api/v1 with its stability"),
    Fact("api10-grow", "API", "README.md", 62, "a minor release only adds"),
    Fact("lv-engine", "FW", UG, (1316, 1317), "a snapshot read from the durable store, then every change merged in by key and version"),
    Fact("lv-decl", "FW", UG, 1318, "A blotter is a declaration, a YAML file"),
    Fact("lv-noorders", "FW", UG, 1318, "a blotter sends no orders"),
    Fact("lv-grid", "FW", UG, 1342, "new rows ride in green"),
    Fact("lv-pivot", "FW", UG, 1346, "opens the Pivot on the same kind"),
    Fact("lv-rate", "FW", AR, (624, 625), "four grid writes and four pushed frames a second per table, newest row per key"),
    Fact("cs-moved", "BK", VG, 830, "causes that add up exactly to the change"),
    Fact("cs-predeal", "BK", EG, 453, "What does this trade do to the counterparty's PFE before I deal?"),
    Fact("cs-verdict", "BK", EG, 495, "the decision (approve, refer, decline)"),
    Fact("cs-country", "FW", R, 51, "A person opens a country, a series or a news item by its command word"),
    Fact("fw-pyfn", "FW", "README.md", 63, "Python functions in one catalogue with the engines' declared functions"),
    Fact("fw-frames", "FW", "README.md", 64, "is run as one plan over the tables the person may read, on the Java engine or on Polars"),
    Fact("fw-kept", "FW", "README.md", 65, "builds queue for a slot, so a second open waits and says so instead of failing"),
    Fact("fw-mcpfeed", "FW", "README.md", 66, "a live table can follow a SAJHA streaming tool"),
    Fact("new-homes", "FW15", "CHANGELOG.md", 318, "A module's own Home is offered to everyone the module is offered to"),
    Fact("new-play", "FW15", "CHANGELOG.md", 328, "opens any module's playground"),
    Fact("new-rows", "FW15", "CHANGELOG.md", 30, "no longer see rule-less tables unless the table declares rows: open"),
    Fact("new-chain", "FW15", "CHANGELOG.md", 214, "check, store, propose and approval"),
    Fact("new-sandbox", "FW15", "CHANGELOG.md", 219, "Code panels run in their own sandbox site, through a bridge that decides as the person"),
    Fact("new-events", "EV", "README.md", 41, "Signals between applications of one person (or one group)"),
    Fact("new-events-nodata", "EV", "README.md", 43, "Drishti Events never carries rows, views, frames or prices"),
    Fact("new-events-join", "EV", "README.md", 34, "off by default"),
]


def build(d):
    # 1 title
    d.title("Drishti: any data, any domain, one grammar", "Your data is a treasury; Drishti is its sentinel.",
            facts=["fw-tagline", "fw-sentinel"], tagline="Platform overview")
    # 2 summary
    d.summary([
        ("What it is", "A platform for live, explainable analytics on the data you already have, in any domain. It connects to data "
                       "where it lives, keeps it in one lake and explains every figure."),
        ("What is different", "Screens are described, not coded. An assistant can write one, a checker can refuse it, and nothing "
                              "generated runs."),
        ("What is in it", "A framework (kernel, console, engines, modules), the Rachana language, the Elements libraries, one lake "
                          "library, and applications on top."),
        ("Who it is for", "People who must explain a figure, and the architects, developers and analysts who build the screens, "
                          "engines and modules behind it."),
        ("Where it is going", "Not built yet: the designs listed in each product's roadmap. The API, with its Python SDK and published HTTP surface, is built.", "PLANNED"),
    ], ["org-what", "fw-what", "org-described", "org-safe", "api10-three"],
        "Five questions: what it is, what is different, what is in it, who it is for, and where it is going.")
    # 3 opener
    d.chapter_opener("01", "Why", "Why this exists: a new question should not need a new screen, a new copy and a new report.")
    # 4
    d.two_col("A new question should not need a new screen, a new copy and a new report",
              ("The usual route", ["A new question needs a new screen, a new copy of the data and a new report."]),
              ("The route Drishti takes", ["Screens, reports and dashboards are described, not coded, in one grammar.",
                                           "Data is read where it lives and kept in one lake.",
                                           "Every figure explains itself: where it came from, how it was calculated and why it moved.",
                                           "Platform first: banking risk is the first application, not the definition; genomics runs on the same framework."]),
              ["fw-described", "fw-what", "org-field", "fw-field-module", "gn-sdk", "fw-app-own-repo"], "Framing only. It makes no claim about any other product.")
    # 6 opener
    d.chapter_opener("02", "How it works", "How it works: connect, keep, aggregate, explain; then the parts that do it.")
    # 7
    d.flow("Connect, keep, aggregate, explain", [
        ("Connect", "Reads data where it lives: Delta and Iceberg lakes, files, databases, streams."),
        ("Keep", "Keeps it in one lake."),
        ("Aggregate", "On demand, for any scope: everything, down to a hand-picked handful of rows."),
        ("Explain", "Where each figure came from, how it was calculated and why it moved."),
    ], ["fw-what", "fw-lives", "fw-never-invents", "fw-access"],
        note=["Drishti never invents a number: it shows what its sources supply and says exactly what is missing.",
              "Many users at once, with roles, masks, four eyes and an audit trail, on one machine or a cluster."],
        box_h=2.6)
    # 8
    s = d.content("Four building blocks: kernel, console, engines, modules", ["fw-four-parts", "fw-kernel", "fw-console", "fw-engines", "fw-modules", "api-engines", "rk-jars", "fw-pyfn", "fw-frames", "fw-kept", "fw-mcpfeed", "fw-admin-modules", "fw-modules-ship"])
    s.table(T.MARGIN, 1.85, 12.13, ["Block", "What it is"], [
        ["**Kernel**", "The server, domain-free: connectors and lakes, screens in one grammar, the table layer and the pivot, Explain, the cluster and audit."],
        ["**Console**", "The web tier, in front of one kernel or a cluster. It draws what the server decides and speaks to the server through its API."],
        ["**Engines**", "Computations delivered as JARs built against a JDK-only API, or written in Python and named in a module with no Java; started, suspended and removed without touching the kernel. Compute stays on the server: pack functions, frames, queued builds and live feeds."],
        ["**Modules**", "Packages that bring a field: its data shapes, measures, screens and rules. A module never brings connectors or credentials. An administrator adds and removes modules on a running single server and grants them to roles."],
    ], [2.2, 9.93], size=16, max_h=4.7)
    # 9
    d.flow("Screens are described, not coded", [
        ("Sutra", "A short YAML file: what a screen shows and where each value comes from. No code, no pixels."),
        ("Rachana", "Compiles the Sutra with your data. Byte-identical answers from every runtime."),
        ("ViewModel", "Plain JSON: every title, figure, column and row worked out."),
        ("Elements", "{fig:F-EL-LIBRARIES} plain JavaScript libraries: a grid with a pivot, charts, maps, forms, live updates."),
    ], ["ra-sutra", "ra-safe", "ra-compiler", "el-plain", "el-server"],
        note=["A Sutra is safe to review, to keep in version control and to have an assistant write.",
              "No framework, no build step, no CDN. The server computes every figure; Elements draws it."],
        box_h=2.9)
    # 10
    s = d.content("One lake over five stores", ["lk-stores", "lk-loads", "lk-healthy", "lk-not-query"])
    s.box(T.MARGIN, 1.85, 12.13, 0.6, "FFFFFF", name="Interface banner", rounded=True, line=d.colour)
    s.text(T.MARGIN, 1.85, 12.13, 0.6, "One interface: read, write, load and keep healthy", size=18, bold=True, color=d.colour,
           align="c", anchor="m", name="Interface text")
    bw = 2.3
    gap = (12.13 - 5 * bw) / 4
    for i, (nm, sub) in enumerate([("Delta", "official libraries"), ("Iceberg", "official libraries"), ("Plain files", "JSON Lines day files"),
                                   ("PostgreSQL", "one table, one segment log"), ("Aerospike", "one table, one segment log")]):
        x = T.MARGIN + i * (bw + gap)
        s.box(x, 2.65, bw, 1.25, "F3DEE2", name="Store box", rounded=True)
        s.text(x, 2.7, bw, 0.55, nm, size=20, bold=True, color=d.colour, align="c", anchor="m", name="Store name")
        s.text(x, 3.22, bw, 0.65, sub, size=13, color=T.GREY, align="c", name="Store note")
    s.text(T.MARGIN, 4.15, 12.13, 2.4, [
        "The {fig:F-LK-STORES} stores are feature-identical, and a parity kit proves it case by case.",
        "Loads JSON Lines (plain, gzip, zstd, zip, tar) and Parquet files concurrently.",
        "Keeps tables healthy: retention, delete by date, undo of a load, relocation, one maintenance command.",
        "It is not a query engine and not a catalogue service."], size=20, bullet=True, space_after=8,
           count_bullets=True, name="Lake bullets")
    # live results and hot memory
    d.cards("Live results, over hot memory", [
        ("One engine", "A snapshot from the durable store, then every change merged by key and version. A blotter is a YAML declaration; it sends no orders."),
        ("The grid and the pivot", "New rows ride in green, amended rows in amber; the pivot opens on the same kind with the same filters."),
        ("Paced for the browser", "At most four grid writes and four pushed frames a second per table; a person's visuals ride one stream."),
        ("Hot files", "The newest dates a table holds are one mapped file each: resident, then mapped. Older dates are read through the lake."),
        ("Under the stores", "One service per node under the lake's stores; a reader never says which tier answered."),
        ("Kept fresh", "Checked on a load and on a timer; clean-up removes hot files only, never the lake."),
    ], ["lv-engine", "lv-decl", "lv-noorders", "lv-grid", "lv-pivot", "lv-rate", "lv-stream", "hm-one", "hm-tiers", "hm-mapped", "hm-cold", "hm-stores", "hm-fresh", "hm-clean", "hm-node"], card_h=2.15, size=16)
    # 12
    s = d.content("GenUI that is safe", ["fw-genui", "ra-mcp", "ra-two-paths", "org-safe", "new-chain", "new-sandbox", "ap-complete"])
    bw, aw = 2.45, 0.5
    names = [("AI assistant", "writes a Sutra"), ("MCP tools", "{fig:F-RA-MCP-TOOLS} tools"), ("Rachana", "checks and compiles"),
             ("Elements", "draws the screen")]
    s.text(T.MARGIN, 1.78, 6, 0.3, "Control path: names, shapes and the Sutra", size=12, bold=True, color=d.colour, name="Control label")
    for i, (a, b) in enumerate(names):
        x = T.MARGIN + i * (bw + aw + 0.17)
        s.box(x, 2.1, bw, 1.0, "F3DEE2", name="Path box", rounded=True, line=d.colour)
        s.text(x, 2.13, bw, 0.5, a, size=18, bold=True, color=d.colour, align="c", name="Path heading")
        s.text(x, 2.6, bw, 0.45, b, size=14, color=T.INK, align="c", name="Path text")
        if i < 3:
            s.arrow(x + bw + 0.08, 2.4, aw, 0.35)
    x3 = T.MARGIN + 2 * (bw + aw + 0.17)
    s.box(x3 + 0.35, 3.15, bw - 0.7, 0.7, T.LIGHT_GREY, name="Up arrow", shape=__import__("pptx.enum.shapes", fromlist=["MSO_SHAPE"]).MSO_SHAPE.UP_ARROW)
    s.box(x3, 3.9, bw + aw + 0.17 + bw, 0.75, T.LIGHT_GREY, name="Data box", rounded=True, line=T.GREY)
    s.text(x3, 3.9, bw + aw + 0.17 + bw, 0.75, "Data path: rows go from your data to Rachana and Elements", size=16, bold=True,
           color=T.INK, align="c", anchor="m", name="Data text")
    s.text(T.MARGIN, 3.9, x3 - T.MARGIN - 0.2, 0.75, "Rows never pass through the model.", size=16, bold=True, color=d.colour,
           align="r", anchor="m", name="Rows note")
    s.text(T.MARGIN, 4.95, 12.13, 1.6, [
        "The assistant writes a Sutra; Rachana checks it and Elements draws it. Nothing generated runs.",
        "There is no arrow from your data to the agent: that absence is the design.",
        "An application is approved on the server; it can run long jobs, take files and send notices. Code panels are a preview, off as shipped."],
           size=16, bullet=True, space_after=8, count_bullets=True, name="GenUI bullets")
    # what people meet
    d.cards("What people meet: doors, rows, signals and documents", [
        ("Doors", "A module's own Home is offered to everyone entitled to the module, and PLAY with a measure opens any module's playground."),
        ("Access", "Studio, previews and pivot sources use only the modules the person is entitled to. A row rule hides tables that have no rules."),
        ("Scheduled jobs", "One scheduler. Admin, Jobs lists each job: schedule, runs and health; run, pause, resume, skip. Needs GenUI on."),
        ("Drishti Events", "Signals between one person's applications, never rows or prices. Joining the console is off by default."),
        ("One name, clear labels", "One public name. A product module is supported; a sample carries no support promise. Limited availability."),
        ("Five documents", "Overview, install, upgrade with the way back, release notes and known limitations."),
    ], ["new-homes", "new-play", "new-rows", "jb-page", "jb-one", "new-events", "new-events-nodata", "new-events-join", "pn-caller", "pn-pivot", "pn-name", "pn-labels", "pn-back", "pn-limited"], card_h=2.15, size=16)
    # 13
    s = d.content("The products, and the parts that stand alone", ["org-products", "org-apps", "org-math", "org-quant", "org-lake5", "fw-alone", "org-alone", "api10-java", "api10-py", "api10-http", "api10-grow"])
    s.text(T.MARGIN, 1.75, 6.4, 0.4, "Products", size=18, bold=True, color=d.colour, name="Products heading")
    d.rows_list(s, T.MARGIN, 2.15, 6.4, [
        ("Drishti", "the framework: server, console, modules, lakes, cluster, pivot and BI, roles, masks, audit"),
        ("Rachana", "the Sutra language, its compiler, fragment libraries, the Data Protocol and Studio"),
        ("Elements", "plain JavaScript libraries for data-heavy screens, and the Sutra painter"),
        ("Lake", "one storage API over Delta, Iceberg, files, PostgreSQL, Aerospike and memory, with a parity kit"),
        ("Tools", "shared, domain-free Java utilities"),
        ("API", "how to extend Drishti, one stable promise: the module and engine APIs, the HTTP surface and the Python SDK"),
        ("Platform Engines", "the first-party engines: capacity, genomics workbench, indicators, query and Python"),
        ("Risk", "market and counterparty credit risk as engines, with Drishti Quant, the finance formulas"),
        ("AI", "model providers, guards, the MCP client and tool packs in one optional add-on"),
    ], 0.5, name_w=1.5)
    s.text(7.4, 1.75, 5.3, 0.4, "Applications", size=18, bold=True, color=d.colour, name="Applications heading")
    d.rows_list(s, 7.4, 2.2, 5.33, [
        ("Banking", "market and counterparty risk and the trading-system source modules, with Drishti Risk"),
        ("Genomics", "variants, genes, samples and cohorts, built on the Module SDK alone"),
        ("GenUI sample", "a standalone FastAPI application: ask, an agent writes a Sutra, the page paints it"),
        ("Rūpaka", "BI and GenBI on Sutra, installed as a module"),
        ("Math", "maths, statistics, optimisation, simulation and frames for large data"),
    ], 0.62, name_w=1.35)
    s.box(7.4, 5.5, 5.33, 1.0, "F3DEE2", name="Callout", rounded=True)
    s.text(7.5, 5.52, 5.13, 0.96, "The parts stand alone: Rachana and Elements in your own Flask or FastAPI application, Lake as a Delta "
           "and Iceberg library for Java or Python, Tools as shared Java utilities.", size=12, anchor="m", name="Callout text")
    # 14 opener
    d.chapter_opener("03", "Evidence", "Evidence: counted from the repository, measured on one workstation, and proven by kits.")
    # 15
    d.tiles("Counted from the repository", [
        ("of product code", "{fig:F-FW-LOC-PRODUCT}"),
        ("of tests, {fig:F-FW-TEST-SHARE} of the product code", "{fig:F-FW-LOC-TESTS}"),
        ("of documentation", "{fig:F-FW-LOC-DOCS}"),
        ("test files", "{fig:F-FW-TEST-FILES}"),
        ("console routes", "{fig:F-FW-ROUTES}"),
        ("server REST handlers", "{fig:F-FW-REST}"),
        ("connector plugins", "{fig:F-FW-PLUGINS}"),
        ("built-in connector types", "{fig:F-FW-BUILTIN}"),
    ], ["fw-counts", "fw-counts-table"],
        caption="Counted from the files the repository tracks; sample data and vendored libraries are not counted. A connector plugin is a driver or a native library each.")
    # 16 (pivot and grid)
    d.tiles("Measured: a pivot of {fig:F-BM-PIVOT-ROWS} rows, a grid of {fig:F-BM-GRID-ROWS}", [
        ("Pivot, first ask", "{fig:F-BM-PIVOT-COLD}"),
        ("The same pivot, median of three", "{fig:F-BM-PIVOT-WARM}"),
        ("Thinned line chart, first ask", "{fig:F-BM-CHART-COLD}"),
        ("The same chart, median of three", "{fig:F-BM-CHART-WARM}"),
        ("Java heap, capped for the run", "{fig:F-BM-HEAP-CAP}"),
        ("Peak memory of the whole run", "{fig:F-BM-PEAK-RSS}"),
        ("Grid scroll frame, median", "{fig:F-BM-GRID-FRAME-MED}"),
        ("Grid scroll frame, 99th percentile", "{fig:F-BM-GRID-FRAME-P99}"),
        ("Grid sort by a number", "{fig:F-BM-GRID-SORT}"),
        ("Grid heap at the end", "{fig:F-BM-GRID-HEAP}"),
    ], ["bm-pivot-limits", "bm-pivot-read", "bm-pivot-chart", "bm-machine", "bm-grid", "bm-grid-frame", "bm-grid-server"], cols=5, tile_h=1.45,
        caption="One run on one workstation ({fig:F-BM-MACHINE}) with other work beside it, on synthetic data; {fig:F-BM-HEAP-USED} of the peak was Java heap. The grid ran without a browser. It shows what one node needs, not what your data will do.")
    # cases
    d.cards("Three questions, three answers, one grammar", [
        ("Why did it move?", "Causes that add up exactly to the change, and who drove each one. Open the figure and the answer is one click away."),
        ("May we deal?", "A pre-deal check shows the counterparty's exposure with and without the trade, the limit use before and after, and a verdict: approve, refer or decline."),
        ("How is an economy?", "Open a country, a series or a news item by its command word; the answer opens to where it came from and how it was calculated."),
    ], ["cs-moved", "cs-predeal", "cs-verdict", "cs-country"], card_h=2.8, size=18,
        notes="Generic cases on the synthetic demo data. The first two are the Banking application, the third is the public-data modules; the same explain control sits behind each.")
    # 18
    d.image_side("Two fields on one framework", os.path.join(HERE, "img", "01-explorer-desk.jpg"),
                 "The Drishti VaR explorer for the rates desk of the demo bank, with synthetic data",
                 "The VaR explorer on a desk of the demo bank. The data is synthetic.",
                 ["**Banking risk**: market and counterparty risk as two modules on the framework. The demo bank's VaR is "
                  "{fig:F-VAR-BANK} USD, from {fig:F-VAR-TRADES} trades in {fig:F-VAR-POSITIONS} positions.",
                  "**Genomics**: variants, genes, samples and cohorts, built on the Module SDK alone, with no finance in it. "
                  "The showcase is about {fig:F-GN-SHOWCASE} synthetic rows; everything is invented.",
                  "One server and one console; genomics and banking never mix in one install."],
                 ["bk-app", "bk-var", "bk-synthetic", "gn-sdk", "gn-invented", "gn-nomix"], img_w=6.3)
    # 19
    d.cards("Parity is proven, not promised", [
        ("Lake parity kit", "A case is data. A store conforms when its answer equals the others'. No difference is declared today."),
        ("Rachana conformance suite", "Cases in {fig:F-RA-CONF-AREAS} areas: a Sutra plus data in, the exact result out. Any runtime that passes them is Rachana."),
        ("Engine kit", "The kit checks {fig:F-API-LAWS} laws and issues a certificate when everything held. Two runs give the same bytes. It needs only a JDK."),
    ], ["lk-tck", "lk-declared", "ra-conf", "api-laws", "api-same-bytes", "api-jdk"], card_h=2.8, size=20)
    # 20 opener
    d.chapter_opener("04", "Operating it", "Operating it: access, cluster, install, and what is optional.")
    # 21
    d.cards("One machine or a cluster; nothing from a registry or a CDN; AI is optional", [
        ("People and access", "Roles, masks, four eyes and an audit trail, for many users at once."),
        ("One machine or a cluster", "The cluster is off by default: a server with no cluster settings is a single server."),
        ("Three machines", "The smallest highly available layout is {fig:F-AWS-MACHINES} identical machines."),
        ("Production install", "From a binary package. An upgrade switches one link and a rollback switches it back."),
        ("No registry, no CDN", "Rachana installs from a checkout, never from a package registry, and Elements needs no CDN. Drishti never installs a package."),
        ("AI is optional", "Every product starts with no AI configured. Absence turns the AI features off and nothing else."),
    ], ["fw-access", "cg-off", "cg-three", "fw-production", "ra-registry", "el-plain", "fw-no-install", "ai-optional"],
        card_h=2.15)
    # 22 opener
    d.chapter_opener("05", "Roadmap", "Roadmap: planned work only; none of it is built.")
    # 23
    s = d.content("What comes next", ["lk-rm-azure", "el-rm-1", "ma-flight"])
    s.text(T.MARGIN, 1.8, 12.1, 0.4, "Not built yet:", size=18, bold=True, color=d.colour, name="Roadmap intro")
    items = [("NOT BUILT", "Azure and GCS storage back-ends for the lake."),
             ("NOT BUILT", "Helpers that build a screen's ViewModel from Python, Java and Node."),
             ("NOT BUILT", "Remote Python workers over Arrow Flight: a design only.")]
    y = 2.4
    for pill, it in items:
        s.pill(pill, T.MARGIN, y + 0.07)
        s.text(2.2, y, 10.5, 0.45, it, size=18, anchor="m", name="Roadmap item")
        y += 0.8
    # 24 opener
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    # 25
    d.derivation_related([
        ("Test share {fig:F-FW-TEST-SHARE}", "Lines of tests divided by lines of product code, rounded to a whole percent",
         "{fig:F-FW-LOC-TESTS} and {fig:F-FW-LOC-PRODUCT}", "Framework README, By the numbers"),
        ("Pivot and chart timings", "Measured, not derived: one run; first ask, then the median of three; Java heap capped",
         "{fig:F-BM-PIVOT-ROWS} synthetic rows", "Benchmark document, the pivot over ten million rows"),
        ("Grid timings", "Measured, not derived: one run of the grid engine without a browser",
         "{fig:F-BM-GRID-ROWS} synthetic rows", "Benchmark document, the grid engine at one million rows"),
    ], ["Framework README", "How it fits", "Deployment and QA guide", "Benchmark document", "Cluster guide"],
        ["Drishti Risk and Banking VaR", "Drishti on AWS", "Drishti Rachana and Sutra", "Drishti Elements", "Drishti Lake",
         "Drishti Rūpaka", "Drishti Genomics", "Drishti API", "Drishti GenUI sample", "Drishti Math"],
        ["fw-docs", "fw-counts-table", "bm-machine"],
        "Derivations and related documents. The other decks are named here; they are listed in the repository README.")
