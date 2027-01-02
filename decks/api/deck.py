# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti API. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti API",
    "stem": "Drishti-API",
    "subject": "Drishti API: how to extend Drishti, in one place: contracts, kits and a Python client",
    "keywords": "Drishti; API; engine; module; SDK; kit; extension",
    "date": "2027-01-02",
    "date_text": "January 2027",
    "audience_line": "For developers who extend Drishti",
    "allowed_numbers": ["2026", "2027", "21"],
}

R = "README.md"
FACTS = [
    Fact("api-how", "API", R, 20, "How to extend Drishti"),
    Fact("api-contracts", "API", R, 20, "Everything here is a contract or a kit; the framework implements it"),
    Fact("api-summary", "API", R, (4, 6), "the module API"),
    Fact("api-summary2", "API", R, (5, 6), "the engine API with its kit (TCK) and reference host, and the Python SDK client"),
    Fact("api-notHere", "API", R, (35, 36), "Not here: the Lake storage API"),
    Fact("api-engines", "API", R, 69, "Engines by contract, proven with a JDK only"),
    Fact("api-engine-jar", "API", R, 71, "An engine is a JAR made somewhere else"),
    Fact("api-load", "API", R, 72, "loads it from its lib folder by ServiceLoader"),
    Fact("ap-forms", "API16", "CHANGELOG.md", 42, "Service actions and published reads (preview)"),
    Fact("ap-jobs", "API16", "CHANGELOG.md", 34, "Job, upload and notice contracts (preview"),
    Fact("ap-notices", "API16", "CHANGELOG.md", 26, "Notices for Java modules, a value shown once"),
    Fact("ap-sched", "API16", "CHANGELOG.md", (17, 20), "A module keeps no schedule parser of its own"),
    Fact("ap-jobsdoor", "API16", "CHANGELOG.md", (11, 12), "the door is for the server alone"),
    Fact("ap-routes", "API16", "CHANGELOG.md", (21, 24), "Drishti Jobs administration routes"),
    Fact("api-nocompile", "API", R, (73, 74), "No engine is compiled into a host"),
    Fact("api-folders", "API", R, (24, 30), "java/drishti-kernel-api"),
    Fact("api-folders2", "API", R, (28, 30), "the engine specification"),
    Fact("api-kernel-api", "API", R, 25, "what a module codes against"),
    Fact("api-sdk", "API", R, 26, "the parent POM a module project inherits and the archetype that starts one"),
    Fact("fw-modules", "FW", "README.md", 76, "passes the conformance checks"),
    Fact("api-engine-api", "API", R, 81, "Engine and Session (two interfaces, eight methods)"),
    Fact("api-caps", "API", R, 81, "Explaining, Incremental, Partitioned, Assembling"),
    Fact("api-states", "API", R, 82, "running, off, not configured, not installed, blocked"),
    Fact("api-versions", "API", R, (72, 73), "checks the versions it was built against, refuses in one sentence what does not fit"),
    Fact("api-frames", "API", "CHANGELOG.md", 109, "Frames for engines"),
    Fact("api-scratch", "API", "CHANGELOG.md", 110, "Scratch rows for kept-image builds"),
    Fact("api-queue", "API", "CHANGELOG.md", 111, "Build queue and kept-image disk hygiene"),
    Fact("api-mapped", "API", "CHANGELOG.md", 112, "Mapped inputs and results for pack functions"),
    Fact("api-funcs", "API", "CHANGELOG.md", 118, "The function catalogue API and host calls on the worker wire"),
    Fact("api-mathviews", "API", "CHANGELOG.md", 121, "Drishti Math access"),
    Fact("api-life", "API", R, 172, "the five lifecycle methods"),
    Fact("api-health", "API", R, 173, "health() (UP, DEGRADED, DOWN or SUSPENDED"),
    Fact("api-stats", "API", R, 174, "stats() (typed counters"),
    Fact("api-cheap", "API", R, 175, "Both are cheap, never block and never do I/O"),
    Fact("api-py", "API", R, 29, "drishti_client.py (REST) and drishti_flight.py (Arrow Flight)"),
    Fact("api-py-token", "API", "python/drishti_client.py", 28, "A token reads what its owner may read, and nothing else; every call is as that user"),
    Fact("api-kit-run", "API", R, 101, "It needs a JDK 25 and nothing else"),
    Fact("api-kit-bytes", "API", R, (102, 103), "two runs give the same bytes"),
    Fact("api-kit-cert", "API", R, 103, "when everything held, <jar>.certificate.json"),
    Fact("api-kit-laws", "API", R, 87, "the sixteen laws"),
    Fact("api-kit-groups", "API", R, (107, 117), "| delivery |"),
    Fact("api-guards", "API", R, 136, "EngineApiHasNoDependencyTest"),
    Fact("api-guards2", "API", R, 137, "NamesNoHostTest"),
    Fact("api-guards3", "API", R, 140, "NoMutableStaticsTest"),
    Fact("api-guards4", "API", R, 144, "Spring and servlet artifacts"),
    Fact("api-order", "API", R, 148, "Drishti Tools (tag) -> Rachana (tag) -> Drishti Lake (tag) -> Drishti API -> Drishti"),
    Fact("api-tag", "API", R, 149, "never against a branch"),
    Fact("api-pyengines", "API", R, 82, "a module's Python engines with no JAR"),
    Fact("api-build", "API", R, 152, "cd java && ./mvnw clean verify"),
    Fact("api-install", "API", R, 153, "install a release (tag only)"),
    Fact("api10-three", "API", R, 54, "API 1.0 is three surfaces, each pinned by a file a test keeps equal to the code"),
    Fact("api10-java", "API", R, 58, "the plugin SPI, the module API, the Analytics API and the engine API"),
    Fact("api10-py", "API", R, 59, "drishti_sdk.settings"),
    Fact("api10-http", "API", R, 60, "every route under /api/v1 with its stability"),
    Fact("api10-grow", "API", R, 62, "a minor release only adds"),
    Fact("api10-outside", "API", R, (62, 64), "Outside the promise"),
    Fact("api-docs", "API", R, 50, "spec/1/SPEC.md"),
    Fact("fw-docs-engine", "FW", "README.md", 191, "ENGINE_DEVELOPER_GUIDE.md"),
    Fact("fw-docs-module", "FW", "README.md", 188, "KERNEL_AND_MODULES.md"),
]


def build(d):
    d.title("Drishti API", "How to extend Drishti, in one place", facts=["api-how"], tagline="Contracts, kits and a Python client")
    d.summary([
        ("What it is", "Everything you need to extend Drishti, in one place: the module API, the plugin SPI, the Module SDK, the engine API with its kit, and a Python client."),
        ("How it is shaped", "Everything here is a contract or a kit. The framework implements the contracts and lives in its own repository."),
        ("Engines", "An engine is a JAR made somewhere else, or Python files a module names; a host loads it with no host build."),
        ("What is proven", "A kit with {fig:F-API-GROUPS} groups and {fig:F-API-LAWS} laws issues a certificate when everything held; two runs give the same bytes."),
        ("Where it is going", "Nothing in the promise is planned: it is three pinned surfaces. Preview packages and routes stay outside it."),
    ], ["api-how", "api-summary", "api-summary2", "api-contracts", "api-engines", "api-kit-laws", "api10-three", "api10-outside"],
        "Five questions: what it is, how it is shaped, engines, what is proven, where it is going.")
    d.chapter_opener("01", "Why", "Why: contracts and kits for extending Drishti, and engines proven with a JDK only.")
    d.bullets("Contracts and kits; the framework implements them", [
        "Everything here is a contract or a kit. The framework implements it and lives in the Drishti repository.",
        "Not here: the Lake storage API, the Rachana Sutra and Data Protocol, Elements and Drishti AI. Each stays with its product.",
        "The module runtime, the data engine and the engine binding stay in the framework."], ["api-contracts", "api-notHere"])
    d.bullets("Engines by contract, proven with a JDK only", [
        "An engine is a JAR made somewhere else.",
        "It compiles against the engine API, which has no dependency but the JDK. Its kit runs on a laptop with a JDK.",
        "A host loads it from its lib folder, checks the versions it was built against, and refuses in one sentence what does not fit.",
        "No engine is compiled into a host; adding or upgrading one needs no host build."], ["api-engines", "api-engine-jar", "api-load", "api-versions", "api-nocompile"])
    d.chapter_opener("02", "How it works", "How it works: the folders, the module API and SDK, the engine API, loading, obligations and the Python client.")
    d.table_slide("What is in it", ["Folder", "What"], [
        ["Analytics API", "the aggregation function, the model query and its port; the pivot view, plan and provider SPI as a preview"],
        ["Module API", "what a module codes against: services, module, home and explain SPIs"],
        ["Module SDK", "the parent POM a module project inherits and the archetype that starts one"],
        ["Plugin and connector SPI", "the source plugin, entity references, errors, lifecycle, resolution and pools"],
        ["Engine API and kit", "the engine API, its kit, the reference host, the command line and a sample"],
        ["Python SDK", "a REST client and an Arrow Flight client, one file each"],
        ["Specification", "the engine specification"],
    ], [3.4, 8.73], ["api-folders", "api-folders2", "api-kernel-api", "api-sdk"], size=14)
    d.two_col("The module API and the Module SDK",
              ("The module API", ["What a module codes against: services, module, home and explain SPIs.", "A module is written against it and nothing else of the kernel."]),
              ("The Module SDK", ["The parent POM a module project inherits.", "The archetype that starts one.", "A module passes the framework's conformance checks."]),
              ["api-kernel-api", "api-sdk", "fw-modules"])
    d.bullets("Actions, jobs, uploads and notices (preview)", [
        "A service action is a handler in a module: it types its inputs, checks, summarises and applies.",
        "A job action runs long and reports progress; an upload action checks each file by content on the server.",
        "A module raises the notices its manifest declares, and can show a value such as a token once.",
        "Published reads are tables whose rows come from a service, answered as the person.",
        "The server's one schedule reader checks a schedule text; Jobs administration routes are on the HTTP surface.",
        "Scheduled job definitions are for the server alone: a module schedules through its manifest."],
        ["ap-forms", "ap-jobs", "ap-notices", "ap-sched", "ap-routes", "ap-jobsdoor"])
    d.bullets("The engine API", [
        "Engine and Session: {fig:F-API-ENGINE-IFACES} interfaces and {fig:F-API-ENGINE-METHODS} methods in all.",
        "Four capabilities an engine may add: Explaining, Incremental, Partitioned and Assembling.",
        "What a host provides: the context, the inputs, batches, a vector sink, control and a memory budget.",
        "Values travel as requests, answers, stamps, explanations and changes."], ["api-engine-api", "api-caps"])
    d.bullets("What engines can do with data", [
        "Declared functions: a pack names its functions, and a catalogue lists and calls them, from Java or from a Python worker.",
        "Mapped inputs and results: a function reads a table in place from a mapped Arrow file, and answers as columns without a copy.",
        "Frames: an engine runs a plan over a table or a mapped input and reads the result in place.",
        "Drishti Math access: host vectors and columns are read as maths views, without a copy.",
        "Kept-image builds use scratch rows in the host's memory, and a build queue admits builds by cores and memory."],
        ["api-funcs", "api-mapped", "api-frames", "api-mathviews", "api-scratch", "api-queue"])
    d.bullets("How a host loads an engine", [
        "The host loads each JAR from its lib folder by ServiceLoader, with one class loader per JAR.",
        "It checks the versions the JAR was built against and refuses, in one sentence, what does not fit.",
        "A lib folder reports each engine in words: running, off, not configured, not installed or blocked.",
        "A module's Python engines need no JAR: their files are checked, hashed into one digest and pinned like a JAR."], ["api-load", "api-versions", "api-states", "api-pyengines"])
    d.cards("Lifecycle, health and stats are obligations", [
        ("Lifecycle", "{fig:F-API-LIFE} methods: init, start, suspend, resume and shutdown."),
        ("Health", "UP, DEGRADED, DOWN or SUSPENDED, in agreement with the lifecycle, with reasons in words."),
        ("Stats", "Typed counters: requests by outcome, latency, rows, bytes, caches, sessions and queue."),
    ], ["api-life", "api-health", "api-stats", "api-cheap"], card_h=3.1, size=18)
    d.two_col("The Python client",
              ("Two clients", ["A REST client and an Arrow Flight client, one file each.", "Installed only if you want it; Drishti never installs it."]),
              ("As the user", ["A token reads what its owner may read, and nothing else.", "Every call is made as that user."]),
              ["api-py", "api-py-token"])
    d.chapter_opener("03", "Evidence", "Evidence: the kit, and the guards that keep the API free of the host.")
    d.bullets("The kit", [
        "{fig:F-API-GROUPS} groups: delivery, scan, descriptor, contracts, cases, laws, explain, lifecycle and gates.",
        "{fig:F-API-LAWS} laws, including repeat, threads, batching, order, additivity, seed, explain and isolation.",
        "It needs a JDK and nothing else: no host, no network, no Drishti artifact.",
        "A certificate is written when everything held. Two runs give the same bytes."], ["api-kit-run", "api-kit-bytes", "api-kit-cert", "api-kit-laws", "api-kit-groups"])
    d.table_slide("Guards keep the API free of the host", ["Guard", "Rule"], [
        ["No dependency", "the engine API names no dependency and imports the JDK only"],
        ["Names no host", "no source, resource or case names the framework, a Drishti setting, Spring or a servlet type"],
        ["API surface", "each module's public surface is a file that only grows within a major version"],
        ["No mutable statics", "no static field that is not final, in any module"],
        ["Licence header and size", "a copyright header on every source and a cap on file length"],
        ["Build rules", "no framework, Spring or servlet artifact in any scope"],
    ], [3.2, 8.93], ["api-guards", "api-guards2", "api-guards3", "api-guards4"], size=15)
    d.chapter_opener("04", "Operating it", "Operating it: build order and tags.")
    d.flow("Build order and tags", [
        ("Tools", "from its tag"), ("Rachana", "from its tag"), ("Lake", "from its tag"), ("API", "installs every artefact"), ("Drishti", "the framework"),
    ], ["api-order", "api-tag", "api-build", "api-install"],
        note=["A consumer builds against a released tag, never against a branch.", "Build with a current JDK: cd java && ./mvnw clean verify."], box_h=2.2)
    d.chapter_opener("05", "Roadmap", "Roadmap: what the promise covers, and what stays outside it.")
    s = d.content("Three surfaces are promised; previews stay outside", ["api10-three", "api10-java", "api10-py", "api10-http", "api10-grow", "api10-outside"])
    s.text(T.MARGIN, 1.9, 12.1, 3.6, [
        "Java: the plugin SPI, the module API, the Analytics API and the engine API.",
        "Python: the SDK's settings and version helpers, and the client's error type and entity-path rule.",
        "HTTP: every route under the API prefix, each with its stability: stable, preview or console.",
        "Each surface is pinned by a file that a test keeps equal to the code; a minor release only adds.",
        "Outside the promise: preview packages and routes, and the engine contract level, which keeps its own number."],
           size=20, bullet=True, space_after=10, count_bullets=True, name="Promise notes")
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(facts=["api-kit-groups", "api-kit-laws"])
    d.related(["The engine specification", "The engine developer guide", "The module guide: writing a module", "The deck Drishti Platform Overview"],
              ["api-docs", "fw-docs-engine", "fw-docs-module"])
