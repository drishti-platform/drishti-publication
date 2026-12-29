# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti GenUI Sample. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti GenUI Sample",
    "stem": "Drishti-GenUI-Sample",
    "subject": "Drishti GenUI Sample: an agent describes the screen, a checked description is painted",
    "keywords": "Drishti; generative UI; Sutra; MCP; Rachana; Elements",
    "date": "2026-12-29",
    "date_text": "December 2026",
    "audience_line": "For architects and security reviewers",
    "allowed_numbers": ["2026", "3.10", "3.13", "1", "2", "3", "4"],
}

R = "README.md"
M = "MEDIUM_POST.md"
FACTS = [
    Fact("gs-looks", "GS", "CHANGELOG.md", 18, "A chart panel may carry labelDensity, labelPosition, labelStyle, valueAxis, categoryAxis, legend, tones and multiples"),
    Fact("gs-map", "GS", "CHANGELOG.md", 17, "A map panel with interact: { as: filter, by: [..] } gives the place a click picks"),
    Fact("gs-chip", "GS", "CHANGELOG.md", 20, "shows one chip (Feed waiting, Feed stale, Feed off) in its head"),
    Fact("gs-keys", "GS", "CHANGELOG.md", 19, "the keyboard table and the in-place view"),
    Fact("gs-fit", "GS", "CHANGELOG.md", 22, "The line chart of a board is no longer empty"),
    Fact("gs-what", "GS", R, 4, "A standalone, full-featured sample of generative UI"),
    Fact("gs-synthetic", "GS", R, (6, 7), "Everything is synthetic. No model, no network, no Drishti server"),
    Fact("gs-tools", "GS", R, (4, 5), "assembles a Sutra"),
    Fact("gs-tools2", "GS", R, 5, "checks it, publishes it, and the page paints a working dashboard"),
    Fact("gs-flow", "GS", R, 12, "question --> mock agent (planner)"),
    Fact("gs-flow2", "GS", R, (13, 14), "publishes a BOARD: the Sutra + where its tables are read from"),
    Fact("gs-nocompute", "GS", R, 20, "The page computes nothing"),
    Fact("gs-control", "GS", R, (20, 21), "a drop-down is a Sutra control"),
    Fact("gs-rows", "GS", R, (21, 22), "Rows never pass through the agent"),
    Fact("gs-xfilter", "GS", R, 21, "A click on a bar sets a control the same way (cross-filtering)"),
    Fact("gs-run", "GS", R, 26, "the app never"),
    Fact("gs-run2", "GS", R, 27, "so there is no build step and no network use"),
    Fact("gs-demo", "GS", R, 55, "This is a demo credential"),
    Fact("gs-auth", "GS", R, (56, 57), "compared with hmac.compare_digest"),
    Fact("gs-cookie", "GS", R, (57, 58), "a signed (HMAC-SHA256) cookie"),
    Fact("gs-csrf", "GS", R, 59, "every POST must be same-origin"),
    Fact("gs-look", "GS", R, (64, 65), "The chrome is the Drishti console's"),
    Fact("gs-themes", "GS", R, (65, 66), "twelve themes"),
    Fact("gs-ladder", "GS", R, 74, "The start page lists the examples as numbered cards, from one number to a full page"),
    Fact("gs-ladder1", "GS", R, 78, "One number"),
    Fact("gs-ladder5", "GS", R, 82, "Drop-down filters"),
    Fact("gs-ladder6", "GS", R, 83, "Cross-filtering"),
    Fact("gs-ladder7", "GS", R, 84, "Tabs, drill, actions"),
    Fact("gs-ladder10", "GS", R, 88, "A full explain page"),
    Fact("gs-refine", "GS", R, 97, "Refinements keep working on the same screen"),
    Fact("gs-trace", "GS", R, 104, "The Agent trace tab shows every tool call with its JSON-RPC request and result"),
    Fact("gs-compat", "GS", R, 112, "Rachana (bundle, kit, libraries)"),
    Fact("gs-compat2", "GS", R, 113, "Drishti Elements"),
    Fact("gs-frag", "GS", "docs/REFERENCE.md", 227, "239 fragments in eleven libraries"),
    Fact("gs-frag2", "GS", "docs/REFERENCE.md", 227, "never from a recipe that names them"),
    Fact("gs-m-problem", "GS", M, 20, "Dashboards are slow to build"),
    Fact("gs-m-nobody", "GS", M, 24, "nobody reviewed it before it ran"),
    Fact("gs-m-rows", "GS", M, 25, "rows pass through the model"),
    Fact("gs-m-two", "GS", M, 26, "Two runs of the same question give two designs"),
    Fact("gs-m-smallest", "GS", M, 30, "what is the smallest thing an agent can safely hand over?"),
    Fact("gs-m-check", "GS", M, 84, "Each problem comes back with a code, a position and the names that were expected"),
    Fact("gs-m-bounded", "GS", M, 84, "attempts are bounded"),
    Fact("gs-m-publish", "GS", M, 85, "takes the checked Sutra and the table"),
    Fact("gs-m-page", "GS", M, 86, "The page compiles the same Sutra again, reads the rows through the Data Protocol"),
    Fact("gs-m-layers", "GS", M, 98, "Validation has two layers"),
    Fact("gs-m-v8", "GS", M, 98, "which compiles again before painting"),
    Fact("gs-m-host", "GS", M, 100, "acting as the token's owner with that owner's roles and masks"),
    Fact("gs-m-keys", "GS", M, 104, "A key written into the file is refused, and keys are scrubbed from traces and errors"),
    Fact("gs-m-paths", "GS", M, 114, "the Sutra text, problems, a board id"),
    Fact("gs-m-never", "GS", M, 115, "Passes through the model"),
    Fact("gs-m-noarrow", "GS", M, 118, "There is no arrow from the data to the agent"),
    Fact("gs-m-nocode", "GS", M, 124, "No generated code runs"),
    Fact("gs-m-csp", "GS", M, 124, "Content-Security-Policy"),
    Fact("gs-m-untrusted", "GS", M, 125, "The agent is an untrusted author"),
    Fact("gs-m-links", "GS", M, 126, "Links are made from data, not written"),
    Fact("gs-m-trusted", "GS", M, 127, "Trusted Types"),
    Fact("gs-m-roles", "GS", M, 128, "Roles are the host's"),
    Fact("gs-m-norights", "GS", M, 130, "is a full rights model"),
    Fact("gs-m-frames", "GS", M, 218, "Streamed frames from the Drishti server itself"),
    Fact("gs-m-today", "GS", M, 218, "the Drishti backend does not serve the three framed tools"),
    Fact("gs-m-outside", "GS", M, 219, "Outside agents with their own sign-in"),
    Fact("gs-m-measure", "GS", M, 220, "I have no benchmark of answer quality across models"),
    Fact("gs-m-mechanism", "GS", M, 220, "The sample is a way to look at the mechanism, not evidence about a model"),
    Fact("gs-m-remote", "GS", M, 96, "points it at a real MCP server instead"),
    Fact("gs-m-cfg", "GS", M, 104, "the agent (mock or live)"),
]


def build(d):
    img = lambda n: os.path.join(HERE, "img", n)
    d.title("Drishti GenUI Sample", "Let the agent describe the screen, not write it", facts=["gs-what"], tagline="A checked description, painted by the platform")
    d.summary([
        ("What it is", "A standalone sample of generative UI: you ask a question, an agent assembles a description of the screen, and the page paints a working dashboard."),
        ("The idea", "The agent hands over a description, a Sutra, never code. It is checked before it is published and again before it is painted."),
        ("The data", "Rows never pass through the agent. The page reads them itself, as the user, through the Data Protocol."),
        ("Safe to run", "No generated code runs, links are made from data, and the agent is treated as an untrusted author."),
        ("Not yet", "Frames streamed from the Drishti server itself are not served today.", "NOT BUILT"),
    ], ["gs-what", "gs-m-smallest", "gs-m-noarrow", "gs-m-nocode", "gs-m-frames"],
        "Five questions: what it is, the idea, the data, safe to run, not yet.")
    d.chapter_opener("01", "Why", "Why: two unsatisfying ways to get a dashboard, and the smallest thing an agent can safely hand over.")
    d.bullets("Two unsatisfying ways to get a dashboard", [
        "Dashboards are slow to build. Every new question becomes a change request.",
        "A model-written page runs in the browser with the user's session, and nobody reviewed it before it ran.",
        "To draw a chart the model needs numbers, so rows pass through the model.",
        "Two runs of the same question give two designs."], ["gs-m-problem", "gs-m-nobody", "gs-m-rows", "gs-m-two"])
    d.bullets("The design question", [
        "What is the smallest thing an agent can safely hand over?",
        "The answer here is a description of the screen: a Sutra, which is text in one grammar.",
        "The grammar has no place for script, HTML, CSS or handlers."], ["gs-m-smallest", "gs-m-nocode"])
    d.chapter_opener("02", "How it works", "How it works: the flow, the tools, the checks, the two paths and the examples.")
    d.image_side("From a question to a live screen", img("01-architecture-flow.png"), "Flow from a person through an agent, tools, a checked Sutra and the server to a painted page",
                 "From a question to a live screen: the agent never sees the rows.",
                 ["A person asks in words.", "The agent searches, composes and checks.", "Only the Sutra, which is text, is published.", "The server supplies the rows, never the agent."],
                 ["gs-flow", "gs-flow2", "gs-tools2"], img_w=7.3, side_size=16)
    d.bullets("What the agent does", [
        "It calls {fig:F-GS-TOOLS-BUILD} tools to build a screen, and {fig:F-GS-TOOLS-STREAM} more that write it panel by panel.",
        "The tools describe the data, search the fragment catalogue and read a fragment.",
        "It writes a Sutra from the fragments it found, mapped onto the columns it was told about.",
        "It checks the Sutra, then publishes the checked text with table sources, not rows."], ["gs-tools", "gs-m-publish"])
    d.bullets("The check", [
        "Each problem comes back with a code, a position and the names that were expected.",
        "The agent changes only the lines named, and the attempts are bounded.",
        "Validation has two layers: rules about the deployment, then the compiler about the language.",
        "The page compiles the same Sutra again before painting."], ["gs-m-check", "gs-m-bounded", "gs-m-layers", "gs-m-v8"])
    d.image_side("Two paths, kept apart", img("07-data-flow.png"), "Control path through agent, tools, check and board; data path from lake through server and Data Protocol to the page",
                 "Two paths: control and data. There is no arrow from the data to the agent.",
                 ["Control: fragment docs, table shapes, Sutra text, problems.", "Data: rows, as large as the table.", "Rows pass through the model: never."],
                 ["gs-m-paths", "gs-m-never", "gs-m-noarrow", "gs-m-page"], img_w=7.3, side_size=16)
    d.bullets("The page computes nothing", [
        "A drop-down is a Sutra control. Its value goes to the backend as a filter and every table is answered again.",
        "A click on a bar sets a control the same way: cross-filtering.",
        "Rows never pass through the agent; the page reads the rows itself.",
        "Refinements keep working on the same screen."], ["gs-nocompute", "gs-control", "gs-xfilter", "gs-rows", "gs-refine"])
    d.table_slide("A ladder of examples", ["Level", "What you get"], [
        ["One number", "a key figure with its change on the day"],
        ["A table", "a searchable, sortable table"],
        ["A chart", "a line chart of history"],
        ["Drop-down filters", "filters that re-answer every panel"],
        ["Cross-filtering", "a click on a bar filters the others"],
        ["Tabs, drill, actions", "a tab per desk, drill-down and actions"],
        ["A full explain page", "a written explanation with bridge and contributors"],
    ], [3.4, 8.73], ["gs-ladder", "gs-ladder1", "gs-ladder5", "gs-ladder6", "gs-ladder7", "gs-ladder10"], size=14)
    d.bullets("The agent can be watched", [
        "The Agent trace tab shows every tool call with its request and result.",
        "The Sutra tab shows the source, ready to copy.",
        "The agent can be a deterministic mock or a live model, set in the configuration.",
        "A key written into the configuration file is refused, and keys are scrubbed from traces and errors."], ["gs-trace", "gs-m-cfg", "gs-m-keys"])
    d.chapter_opener("03", "Evidence", "Evidence: why it is safe to run, and what the sample is built from.")
    d.cards("Why it is safe to run", [
        ("No generated code", "The grammar has no place for script, HTML, CSS or handlers; the page sends a content security policy."),
        ("Untrusted author", "The agent is checked when it writes and the page checks again; the page does not trust the kit either."),
        ("Links from data", "A Sutra that writes a link is refused; the data host declares which columns hold ids of which kind."),
    ], ["gs-m-nocode", "gs-m-csp", "gs-m-untrusted", "gs-m-links"], card_h=3.4, size=16)
    d.bullets("Roles belong to the host", [
        "A Sutra's row actions name the right they need; the page asks the host.",
        "Connected to a Drishti server with a personal API token, the sample reads as the token's owner, with that owner's roles and masks.",
        "One policy governs every HTML sink in the browser (Trusted Types).",
        "The sample does not show a full rights model; that belongs to the Drishti server."], ["gs-m-roles", "gs-m-host", "gs-m-trusted", "gs-m-norights"])
    d.bullets("The sample is standalone", [
        "Everything is synthetic: no model, no network, no Drishti server.",
        "The libraries it paints with are vendored, so there is no build step.",
        "The agent can be mock or live; a remote MCP server can replace the built-in tools.",
        "A demo sign-in ships so the sample runs at once; it says so on the sign-in page and is to be changed before anyone else reaches it.",
        "The session is a signed cookie, and every POST must be same-origin."], ["gs-synthetic", "gs-run", "gs-run2", "gs-auth", "gs-m-remote", "gs-demo", "gs-cookie", "gs-csrf"])
    d.bullets("What the painter draws on a board", [
        "A chart panel may carry its looks as words: label density, position and style, axes, legend, tones and small multiples.",
        "A map picks a place by a click and shades a zoomed country's regions.",
        "A grid, chart or live panel over a feed that is waiting, stale or off shows one chip in its head.",
        "A table can be read by the keyboard, and a view asked again is drawn in place.",
        "A chart that was drawn before its style sheet arrived fits its box and is no longer empty."],
        ["gs-looks", "gs-map", "gs-chip", "gs-keys", "gs-fit"])
    d.bullets("The look and the library", [
        "The chrome is the Drishti console's, with its {fig:F-GS-THEMES} themes.",
        "The agent composes every screen from fragments: {fig:F-GS-FRAGMENTS} fragments in {fig:F-GS-LIBRARIES} libraries.",
        "It never works from a recipe that names them.",
        "It paints with the vendored Rachana and Elements libraries."], ["gs-look", "gs-themes", "gs-frag", "gs-frag2", "gs-compat", "gs-compat2"])
    d.chapter_opener("04", "Roadmap", "Roadmap: what the sample does not do yet.")
    s = d.content("What is not built", ["gs-m-frames", "gs-m-today", "gs-m-outside", "gs-m-measure", "gs-m-mechanism"])
    s.pill("NOT BUILT", T.MARGIN, 1.95)
    s.text(2.4, 1.9, 10.3, 0.5, "Frames streamed from the Drishti server itself.", size=18, anchor="m", name="Not built 1")
    s.pill("NOT BUILT", T.MARGIN, 2.75)
    s.text(2.4, 2.7, 10.3, 0.5, "Outside agents with their own sign-in; one personal token is one person.", size=18, anchor="m", name="Not built 2")
    s.pill("NOT BUILT", T.MARGIN, 3.55)
    s.text(2.4, 3.5, 10.3, 0.5, "Measurement of answer quality across models.", size=18, anchor="m", name="Not built 3")
    s.text(T.MARGIN, 4.6, 12.1, 1.2, "The sample is a way to look at the mechanism, not evidence about a model.", size=20, name="Note")
    d.chapter_opener("A", "Appendix", "Appendix: related documents.")
    d.related(["The deployment guide", "The QA guide", "The reference: the agent, live data, the compiler and the fragment library", "The deck Drishti Rachana and Sutra"],
              ["gs-compat"])
