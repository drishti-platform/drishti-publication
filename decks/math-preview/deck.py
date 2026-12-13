# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Math (PREVIEW). Claims are Facts (checked at the product tags); figures come from the register."""
from _shared import theme as T
from _shared.sources import Fact

DECK = {
    "title": "Drishti Math (preview)",
    "stem": "Drishti-Math-Preview",
    "subject": "Drishti Math preview: the maths, statistics and quant maths of Drishti in one place",
    "keywords": "Drishti; maths; statistics; quant; linear algebra; preview",
    "date": "2026-12-13",
    "date_text": "December 2026",
    "audience_line": "For quant developers",
    "footer_note": "Preview: not yet used by any product.",
    "allowed_numbers": ["2026", "21"],
}

R = "README.md"
FACTS = [
    Fact("ma-one-home", "MA", R, 14, "Drishti Math is a standalone Drishti product"),
    Fact("ma-summary", "MA", R, 4, "One home for the maths, statistics and quant maths of Drishti"),
    Fact("ma-status", "MA", R, 6, "not released"),
    Fact("ma-preview", "ORG", "Recent releases", None, "not yet used by any product"),
    Fact("ma-nodep", "MA", R, (16, 17), "it never takes a trade, an instrument or a payoff, and it has no Drishti"),
    Fact("ma-takes", "MA", R, 16, "It takes numbers and returns numbers"),
    Fact("ma-noreg", "MA", R, 17, "It is not published to any registry: consumers build it from source"),
    Fact("ma-views", "MA", R, (14, 15), "(heap arrays, direct and memory-mapped buffers)"),
    Fact("ma-views2", "MA", R, 23, "Vec, Mat (strides: row-major, column-major, transpose, diagonal, slices)"),
    Fact("ma-java", "MA", R, 15, "pure-Java kernels that always work"),
    Fact("ma-natives", "MA", R, 15, "later, native libraries"),
    Fact("ma-pairwise", "MA", R, 24, "the same bits on every view kind and machine"),
    Fact("ma-reduce", "MA", R, 25, "sum, asum, dot, norm2, argmin, argmax, min, max"),
    Fact("ma-sort", "MA", R, 26, "under the IEEE total order, ties by lower index"),
    Fact("ma-blas", "MA", R, 27, "each cell equals the dot product bit for bit"),
    Fact("ma-decomp", "MA", R, 28, "Cholesky, LU with partial pivoting, solve"),
    Fact("ma-memory", "MA", R, 29, "Workspace (cap, pooled off-heap slabs, spill)"),
    Fact("ma-arrow", "MA", R, 29, "math-arrow views over Arrow float64 columns"),
    Fact("ma-quant", "MA", R, 30, "historical, weighted and filtered value-at-risk and expected shortfall"),
    Fact("ma-quant2", "MA", R, 30, "backtests with the traffic light"),
    Fact("ma-quant3", "MA", R, 30, "interpolation of curves and surfaces on supplied nodes"),
    Fact("ma-quant4", "MA", R, 30, "optimisation (Brent, Nelder-Mead, L-BFGS, Levenberg-Marquardt"),
    Fact("ma-quant5", "MA", R, 30, "simulation (factor draws, resampling, Brownian bridge"),
    Fact("ma-frames", "MA", R, 31, "a lazy plan (LazyFrame) that checks every step"),
    Fact("ma-frames2", "MA", R, 31, "the Java frame engine"),
    Fact("ma-health", "MA", R, 32, "DrishtiMath.health(): UP, DEGRADED or DOWN with reasons in words"),
    Fact("ma-tut", "MA", R, 43, "hands-on tutorials whose code and output are checked against math-examples"),
    Fact("ma-cook", "MA", R, 97, "twenty short recipes, checked against the code"),
    Fact("ma-seeds", "MA", R, 70, "Tests use fixed seeds and small sizes"),
    Fact("ma-build", "MA", R, 66, "java/mvnw -f java/pom.xml clean install"),
    Fact("ma-java21", "MA", R, 69, "Java 21 and a Maven cache"),
    Fact("ma-layers", "MA", R, 50, "ImportRulesTest keeps the layers and forbids cycles"),
    Fact("ma-pkg-core", "MA", R, 54, "depends on nothing"),
    Fact("ma-pkg-spi", "MA", R, 55, "the provider seam and health"),
    Fact("ma-pkg-mem", "MA", R, 56, "spans, leases, mapped files, workspace"),
    Fact("ma-pkg-lin", "MA", R, 57, "decompositions, BLAS, nearest correlation"),
    Fact("ma-pkg-stat", "MA", R, 58, "statistics by job"),
    Fact("ma-pkg-sim", "MA", R, 59, "interpolation, optimisation, random streams and generators, simulation"),
    Fact("ma-pkg-quant", "MA", R, 60, "value at risk and expected shortfall, backtests, aggregation"),
    Fact("ma-pkg-frame", "MA", R, 61, "frames and the lazy plan; Arrow views"),
    Fact("ma-pyrun", "MA", R, 40, "the Python runtime design note"),
    Fact("ma-pyflight", "MA", R, 41, "remote Python workers over Arrow Flight: design only"),
    Fact("ma-pyrun-doc", "MA", R, 80, "design only"),
    Fact("ma-next", "ORG", "What's next", None, "The native maths module grows from the Drishti Math preview"),
    Fact("ma-docs-guides", "MA", R, 42, "the maths, the algorithm, accuracy and complexity of each family"),
    Fact("ma-docs-ref", "MA", R, 44, "generated from the sources"),
    Fact("ma-doc-choose", "MA", R, 98, "Choosing the right function"),
    Fact("ma-doc-pitfalls", "MA", R, 99, "Memory on large data, accuracy and pitfalls"),
]


def build(d):
    d.title("Drishti Math (preview)", "One home for the maths of Drishti", facts=["ma-one-home", "ma-summary"],
            tagline="Preview: not yet used by any product", pill="PREVIEW")
    d.summary([
        ("What it is", "One home for the maths, statistics and quant maths of Drishti, on views over buffers the host owns."),
        ("What it takes", "Numbers in and numbers out: never a trade, an instrument or a payoff, and no Drishti dependency."),
        ("What works", "Views, reductions, sorting, BLAS, decompositions, memory beyond the heap, quant maths and frames, in pure Java."),
        ("What is proven", "Documents: {fig:F-MA-TUTORIALS} tutorials and {fig:F-MA-RECIPES} recipes whose code and output are checked against the code."),
        ("Status", "Not released, and not yet used by any product.", "PREVIEW"),
    ], ["ma-one-home", "ma-nodep", "ma-quant", "ma-tut", "ma-cook", "ma-status", "ma-preview", "ma-frames"],
        "Five questions: what it is, what it takes, what works, what is proven, status.")
    d.chapter_opener("01", "Why", "Why: one home for the maths, with no trade in sight.")
    d.bullets("Numbers in, numbers out", [
        "It takes numbers and returns numbers.",
        "It never takes a trade, an instrument or a payoff.",
        "It has no Drishti dependency.",
        "It is not published to any registry: consumers build it from source."], ["ma-takes", "ma-nodep", "ma-noreg"])
    d.chapter_opener("02", "How it works", "How it works: views, one summation order, linear algebra, memory, quant maths and frames.")
    d.bullets("Views over buffers the host owns", [
        "Heap arrays, direct buffers and memory-mapped buffers are all viewed, not copied.",
        "Vectors and matrices have strides: row-major, column-major, transpose, diagonal and slices.",
        "Pure-Java kernels always work; native libraries are to sit behind the same functions later."], ["ma-views", "ma-views2", "ma-java", "ma-natives"])
    d.bullets("One summation order", [
        "A fixed-block pairwise sum gives the same bits on every view kind and machine.",
        "Reductions: sum, absolute sum, dot, norm, argmin, argmax, min and max.",
        "Sorting follows the IEEE total order, with ties broken by the lower index."], ["ma-pairwise", "ma-reduce", "ma-sort"])
    d.bullets("Linear algebra", [
        "BLAS routines, tiled, with each cell equal to the dot product bit for bit.",
        "Cholesky, LU with partial pivoting, and solve.",
        "Both work on the same views as every other routine."], ["ma-blas", "ma-decomp", "ma-views2"])
    d.bullets("Larger than the heap", [
        "Spans address chunks by a long.",
        "Mapped files and a workspace with a cap, pooled off-heap slabs and spill.",
        "Views over Arrow float64 columns."], ["ma-memory", "ma-arrow"])
    d.bullets("Quant maths", [
        "Value-at-risk and expected shortfall: historical, weighted and filtered, with components.",
        "Backtests with the traffic light, and correlation aggregation.",
        "Interpolation of curves and surfaces on supplied nodes.",
        "Optimisation, from Brent and Nelder-Mead to linear and quadratic programs.",
        "Simulation: factor draws, resampling, Brownian bridge and exact paths."], ["ma-quant", "ma-quant2", "ma-quant3", "ma-quant4", "ma-quant5"])
    d.bullets("Frames", [
        "A frame, a column and an expression, with a lazy plan that checks every step.",
        "A plan that is written as canonical JSON.",
        "The Java frame engine, and a parity fixture every frame engine must meet."], ["ma-frames", "ma-frames2"])
    d.chapter_opener("03", "Evidence", "Evidence: documents checked against the code.")
    d.bullets("Documents checked against the code", [
        "There are {fig:F-MA-TUTORIALS} hands-on tutorials whose code and output are checked against the examples.",
        "A cookbook of {fig:F-MA-RECIPES} short recipes, checked against the code.",
        "Guides give the maths, the algorithm, accuracy and complexity of each family.",
        "The reference is generated from the sources.",
        "Tests use fixed seeds and small sizes."], ["ma-tut", "ma-cook", "ma-docs-guides", "ma-docs-ref", "ma-seeds"])
    d.chapter_opener("04", "Operating it", "Operating it: build from source, and health in words.")
    d.bullets("Built from source, with health in words", [
        "Java only; Java 21 and a Maven cache are enough to build.",
        "Built from source with the Maven wrapper; no registry is involved.",
        "A health call reports UP, DEGRADED or DOWN, with reasons in words.",
        "A layer test keeps the packages in order and forbids cycles."], ["ma-build", "ma-java21", "ma-health", "ma-layers", "ma-noreg"])
    d.chapter_opener("05", "Roadmap", "Roadmap: native libraries, the Python runtime and the platform's maths module.")
    s = d.content("What comes next", ["ma-natives", "ma-pyrun", "ma-pyflight", "ma-next"])
    rows = [("Native libraries behind the same functions.", 1.9), ("The Python runtime for pack-declared functions: design only.", 2.7),
            ("Remote Python workers over Arrow Flight: design only.", 3.5), ("Becoming the platform's native maths module.", 4.3)]
    for text, y in rows:
        s.pill("PLANNED", T.MARGIN, y + 0.05)
        s.text(2.4, y, 10.3, 0.5, text, size=18, anchor="m", name="Roadmap item")
    d.chapter_opener("A", "Appendix", "Appendix: the packages, and related documents.")
    d.table_slide("Packages", ["Package", "What"], [
        ["Core", "views, reductions, sorting; depends on nothing"],
        ["Provider seam", "the provider seam and health"],
        ["Memory", "spans, leases, mapped files, workspace"],
        ["Linear algebra and special", "decompositions, BLAS, nearest correlation; sparse; FFT; special functions"],
        ["Statistics", "descriptive, distributions, tests, regression, multivariate, robust, series, sketches"],
        ["Interpolation, optimisation, simulation", "interpolation, optimisation, random streams and generators, simulation"],
        ["Quant", "value at risk and expected shortfall, backtests, aggregation"],
        ["Frames and Arrow", "frames and the lazy plan; Arrow views"],
    ], [4.0, 8.13], ["ma-pkg-core", "ma-pkg-spi", "ma-pkg-mem", "ma-pkg-lin", "ma-pkg-stat", "ma-pkg-sim", "ma-pkg-quant", "ma-pkg-frame"], size=14)
    d.related(["The guides: numerics, statistics and quant maths", "The tutorials and the cookbook", "Choosing the right function", "Memory on large data, accuracy and pitfalls", "The reference"],
              ["ma-doc-choose", "ma-doc-pitfalls", "ma-pyrun-doc"])
