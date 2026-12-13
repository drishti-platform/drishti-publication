# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Genomics. Claims are Facts (checked at the product tags); figures come from the register. All data is synthetic."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Genomics",
    "stem": "Drishti-Genomics",
    "subject": "Drishti Genomics: variants, genes, samples and cohorts on the one Drishti framework, with no finance in it",
    "keywords": "Drishti; Genomics; variants; cohorts; module; synthetic data",
    "date": "2026-12-13",
    "date_text": "December 2026",
    "audience_line": "For architects and research informatics teams",
    "allowed_numbers": ["2026"],
}

R = "README.md"
G = "docs/guide.md"
FACTS = [
    Fact("gn-what", "GN", R, (13, 14), "variants, genes, samples and cohorts"),
    Fact("gn-oneframework", "GN", R, (13, 15), "on the one Drishti framework (one server, one console)"),
    Fact("gn-module", "GN", R, (14, 15), "It is a module"),
    Fact("gn-nomix", "GN", R, (15, 16), "Genomics and banking never mix in one install"),
    Fact("gn-oneway", "GN", R, 18, "the framework knows nothing of it"),
    Fact("gn-sdk", "GN", "module.yaml", (16, 17), "built from the Module SDK alone"),
    Fact("gn-third", "GN", "module.yaml", (27, 28), "it reaches no kernel internals"),
    Fact("gn-kernelapi", "GN", "module.yaml", 17, "drishti-kernel-api and the plugin API"),
    Fact("gn-packs", "GN", "module.yaml", (35, 39), "genomics-showcase: [study-gene"),
    Fact("gn-words", "GN", "module.yaml", 44, "{word: VARIANT}"),
    Fact("gn-functions", "GN", G, (18, 20), "VARIANT HX-A001"),
    Fact("gn-loader", "GN", G, (25, 28), "it reads VCF 4.x files (plain or gzipped) and gene, sample and cohort tables from its inbox, checks them against the contracts and writes the lake tables"),
    Fact("gn-noopen", "GN", G, (25, 26), "The module opens no VCF file"),
    Fact("gn-lake", "GN", G, (22, 24), "From the genomics lake"),
    Fact("gn-visuals", "GN", G, (36, 39), "Each is glue"),
    Fact("gn-visuals-t", "GN", G, (41, 48), "genomics.lollipop"),
    Fact("gn-visuals-t2", "GN", G, (46, 48), "protein.landscape"),
    Fact("gn-showcase", "GN", G, (52, 54), "a cohort of patients that points at one gene"),
    Fact("gn-showcase2", "GN", G, (53, 54), "redesigned over eight rounds"),
    Fact("gn-invented", "GN", G, (52, 54), "Everything is invented"),
    Fact("gn-select", "GN", G, (63, 64), "One selection runs through every card"),
    Fact("gn-select2", "GN", G, 63, "never a recount in the page"),
    Fact("gn-explain", "GN", G, (70, 72), "Every mark opens the server's Explain"),
    Fact("gn-explain2", "GN", G, (70, 71), "the steps with their tables and row counts"),
    Fact("gn-demo", "GN", G, (27, 28), "120 variants, 24 samples in two cohorts, eight genes"),
    Fact("gn-synthetic", "GN", R, 55, "Every sample and variant shipped is synthetic"),
    Fact("en-wb", "EN", R, 29, "genomics-workbench"),
    Fact("en-wb-in", "EN", R, 29, "nine contracts of the genomics and protein packs"),
    Fact("en-status", "EN", R, 9, "all five engines are built and pass their unit tests and the whole kit"),
    Fact("en-recorded", "EN", R, (48, 49), "expected tables from Drishti's committed answers.json"),
    Fact("en-fixture", "EN", R, 48, "60 samples, 300 variants"),
    Fact("en-installs", "EN", R, 34, "genomics-workbench is installed by the Drishti Genomics application into its own engines folder"),
    Fact("gn-install", "GN", R, (49, 51), "writes the application's own folder"),
    Fact("gn-install2", "GN", R, (50, 51), "genomics.ini"),
    Fact("gn-never", "GN", R, (50, 51), "are never written"),
    Fact("gn-run", "GN", R, (53, 54), "Genomics and Banking never mix in one install"),
    Fact("org-next", "ORG", "What's next", None, "the console runs on the published client, and API 1.0 is declared"),
    Fact("ra-research", "RA", R, 167, "for research and clinical-research display only"),
    Fact("gn-docs", "GN", R, (45, 47), "Deployment"),
    Fact("gn-docs2", "GN", R, (45, 47), "QA"),
    Fact("gn-docs3", "GN", R, (54, 54), "To load your own files"),
    Fact("gn-docs4", "GN", G, (25, 27), "Load your own genomics files"),
]


def build(d):
    d.title("Drishti Genomics", "Variants, genes, samples and cohorts on one framework", facts=["gn-what"],
            tagline="A second field, with no finance in it. All data is synthetic.")
    d.summary([
        ("What it is", "A domain application for Drishti: variants, genes, samples and cohorts, a cohort showcase and a protein workbench, on the one framework."),
        ("Why it exists", "A second field tests the platform. It is built from the Module SDK alone, and the framework knows nothing of it."),
        ("What it brings", "{fig:F-GN-PACKS} packs, {fig:F-GN-KINDS} kinds and {fig:F-GN-WORDS} command words; a loader for VCF files and tables; six visuals; Explain on every mark."),
        ("What is proven", "About {fig:F-GN-SHOWCASE} synthetic, seeded rows, and an engine that passes the engine kit on a recorded fixture."),
        ("What is planned", "No genomics-specific plan is published; two platform items apply.", "PLANNED"),
    ], ["gn-oneframework", "gn-sdk", "gn-packs", "gn-showcase", "org-next"],
        "Five questions: what it is, why it exists, what it brings, what is proven, what is planned. Everything shown is synthetic.")
    d.chapter_opener("01", "Why", "Why: a second field tests that the platform is not about finance.")
    d.two_col("A second field tests the platform",
              ("Built from the SDK alone", ["The module is built from the Module SDK alone, as a third party's module would be.",
                                            "It uses the kernel API and the plugin API and nothing else of the kernel."]),
              ("The framework knows nothing of it", ["Dependencies run one way: this repository needs the framework; the framework knows nothing of it.",
                                                     "Genomics and banking never mix in one install."]),
              ["gn-module", "gn-sdk", "gn-third", "gn-kernelapi", "gn-oneway", "gn-nomix"])
    d.chapter_opener("02", "How it works", "How it works: packs and kinds, the loader, six visuals, the showcase, one selection, Explain.")
    d.tiles("What the module brings", [("packs", "{fig:F-GN-PACKS}"), ("kinds: {fig:F-GN-K1} + {fig:F-GN-K2} + {fig:F-GN-K3}", "{fig:F-GN-KINDS}"), ("command words", "{fig:F-GN-WORDS}")],
            ["gn-packs", "gn-words", "gn-functions"], cols=3,
            caption=["Three packs of kinds: variants, samples, genes and cohorts; a showcase's kinds; the protein work's kinds.",
                     "The command words are VARIANT, GENE, COHORT, GWAS, PROTEIN and DESIGNS."])
    d.flow("From VCF files to lake tables", [
        ("Inbox", "VCF files, plain or gzipped, and gene, sample and cohort tables."),
        ("Loader", "The genomics loader checks them against the contracts."),
        ("Lake", "It writes the lake tables: variant, sample, gene and cohort."),
        ("Pages", "The module's pages read the tables through the kernel's bindings."),
    ], ["gn-loader", "gn-noopen", "gn-lake"], note=["The module opens no file and has no folder of its own to drop one in."], box_h=2.5)
    d.table_slide("Six visuals, each a thin layer over a generic Elements kind", ["Kind", "Built on"], [
        ["genomics.lollipop", "the lollipop, coloured by impact or by the scan's effect"],
        ["genomics.manhattan", "segmented: chromosomes as segments, thresholds, the peaks' genes"],
        ["genomics.oncoprint", "a matrix of category cells, with clinical tracks"],
        ["protein.dms", "a diverging heatmap with tracks and an overview strip"],
        ["protein.backbone", "a three-dimensional trace, flat where WebGL is off"],
        ["protein.landscape", "a scatter with a surface and frames: play the rounds"],
    ], [3.6, 8.53], ["gn-visuals", "gn-visuals-t", "gn-visuals-t2"], size=16,
        below="Each is glue: drawing, tooltips, Explain, the data table, export and the keyboard are the generic library's.")
    d.two_col("The showcase",
              ("The linked board", ["A cohort of patients that points at one gene.", "The association plot, the cohort matrix, the map of samples, the lollipop and the records."]),
              ("The protein workbench", ["That gene's protein, measured change by change and redesigned over {fig:F-GN-ROUNDS} rounds.", "The scan, the structure, the design campaign, the leaderboard."]),
              ["gn-showcase", "gn-showcase2", "gn-invented"])
    d.bullets("One selection runs through every card", [
        "A selection is a filter of the server's next call, never a recount in the page.",
        "A peak or a matrix row picks the gene; a rectangle drawn on the map of samples picks samples.",
        "A cell of the scan picks a residue, a round or a design: the structure, the campaign and the leaderboard follow."], ["gn-select", "gn-select2"])
    d.bullets("Explain on every mark", [
        "Every mark opens the server's Explain: the sentence, the steps with their tables and row counts, and the records behind it.",
        "The records fill the Records grid: for a lollipop head, its carriers joined to the scan's score of that change."], ["gn-explain", "gn-explain2"])
    d.chapter_opener("03", "Evidence", "Evidence: synthetic, seeded data; and an engine that passes the engine kit.")
    d.tiles("About {fig:F-GN-SHOWCASE} synthetic rows, seeded", [
        ("synthetic rows in the showcase", "{fig:F-GN-SHOWCASE}"), ("variants in the small demo set", "{fig:F-GN-VARIANTS}"),
        ("samples in the demo set", "{fig:F-GN-SAMPLES}"), ("cohorts in the demo set", "{fig:F-GN-COHORTS}"),
        ("genes in the demo set", "{fig:F-GN-GENES}"), ("design rounds in the showcase", "{fig:F-GN-ROUNDS}"),
    ], ["gn-invented", "gn-demo", "gn-synthetic"], cols=3,
        caption="Everything is invented and every page says so. Every sample and variant shipped is synthetic.")
    d.bullets("The workbench engine passes the engine kit", [
        "The genomics-workbench engine reads nine contracts of the genomics and protein packs.",
        "All five platform engines are built and pass their unit tests and the whole kit.",
        "Its kit cases come from a recorded fixture of {fig:F-EN-SAMPLES} samples and {fig:F-EN-VARIANTS} variants, with the expected tables from committed answers.",
        "The application installs the engine into its own engines folder."], ["en-wb", "en-wb-in", "en-status", "en-recorded", "en-fixture", "en-installs"])
    d.chapter_opener("04", "Operating it", "Operating it: its own folder and one settings file.")
    d.bullets("Its own folder and one settings file", [
        "The install writes the application's own folder and one file of the settings folder, genomics.ini.",
        "The framework install and the base and secret settings are never written.",
        "Genomics and Banking never mix in one install."], ["gn-install", "gn-install2", "gn-never", "gn-run"])
    d.chapter_opener("05", "Roadmap", "Roadmap: no genomics-specific plan is published.")
    s = d.content("What comes next", ["org-next", "ra-research"])
    s.text(T.MARGIN, 1.85, 12.1, 0.9, "No genomics-specific plan is published. Two platform items apply to every application:", size=18, name="Roadmap intro")
    y = 2.9
    for txt in ["The console runs on the published client.", "The first stable API is declared."]:
        s.pill("PLANNED", T.MARGIN, y + 0.07)
        s.text(2.2, y, 10.5, 0.5, txt, size=20, anchor="m", name="Roadmap item")
        y += 0.9
    s.text(T.MARGIN, 5.0, 12.1, 0.9, "The genomics fragments are for research and clinical-research display only.", size=16, color=T.GREY, name="Roadmap note")
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(extra_rows=[("Rows and the demo set", "Stated by the guide, not derived: the showcase is seeded and invented",
                              "{fig:F-GN-SHOWCASE} synthetic rows", "Genomics guide, the showcase")], facts=["gn-packs", "gn-demo"])
    d.related(["The guide", "Loading your own genomics files: the bring-your-data pages", "The deployment guide", "The QA guide", "The deck Drishti Platform Overview"],
              ["gn-docs", "gn-docs2", "gn-docs3", "gn-docs4"])
