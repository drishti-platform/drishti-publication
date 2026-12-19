# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Math. Claims are Facts (checked at the product tags); figures come from the register."""
from _shared import theme as T
from _shared.sources import Fact

DECK = {
    "title": "Drishti Math",
    "stem": "Drishti-Math",
    "subject": "Drishti Math: the maths and statistics of Drishti in one place, on views over host-owned buffers",
    "keywords": "Drishti; maths; statistics; linear algebra; frames; native; parallel",
    "date": "2026-12-16",
    "date_text": "December 2026",
    "audience_line": "For quant developers",
    "allowed_numbers": ["2026", "21"],
}

R = "README.md"
FACTS = [
    Fact("ma-one-home", "MA", R, 14, "Drishti Math is a standalone Drishti product"),
    Fact("ma-summary", "MA", R, 4, "One home for the maths and statistics of Drishti"),
    Fact("ma-status", "MA", R, 6, "released (tag"),
    Fact("ma-nodep", "MA", R, (16, 17), "it never takes a trade, an instrument or a payoff, and it has no Drishti"),
    Fact("ma-takes", "MA", R, 16, "It takes numbers and returns numbers"),
    Fact("ma-noreg", "MA", R, 17, "It is not published to any registry: consumers build it from source"),
    Fact("ma-views", "MA", R, (14, 15), "(heap arrays, direct and memory-mapped buffers)"),
    Fact("ma-views2", "MA", R, 23, "Vec, Mat (strides: row-major, column-major, transpose, diagonal, slices)"),
    Fact("ma-java", "MA", R, 15, "pure-Java kernels that always work"),
    Fact("ma-natives", "MA", R, 16, "BLAS and LAPACK through OpenBLAS, with a switch back to Java"),
    Fact("ma-native-row", "MA", R, 33, "the Java kernels always serve when it cannot"),
    Fact("ma-pairwise", "MA", R, 24, "the same bits on every view kind and machine"),
    Fact("ma-reduce", "MA", R, 25, "sum, asum, dot, norm2, argmin, argmax, min, max"),
    Fact("ma-sort", "MA", R, 26, "under the IEEE total order, ties by lower index"),
    Fact("ma-blas", "MA", R, 27, "each cell equals the dot product bit for bit"),
    Fact("ma-decomp", "MA", R, 28, "Cholesky, LU with partial pivoting, solve"),
    Fact("ma-memory", "MA", R, 29, "Workspace (cap, pooled off-heap slabs, spill)"),
    Fact("ma-arrow", "MA", R, 29, "MappedArrowFile, an Arrow IPC file mapped read-only and read in place"),
    Fact("ma-parallel", "MA", R, 30, "on a bounded pool the host creates and closes, with the same bits as one thread and cancellation"),
    Fact("ma-applied", "MA", R, 31, "interpolation of curves and surfaces on supplied nodes"),
    Fact("ma-applied2", "MA", R, 31, "optimisation (Brent, Nelder-Mead, L-BFGS, Levenberg-Marquardt"),
    Fact("ma-applied3", "MA", R, 31, "simulation (factor draws, resampling, Brownian bridge"),
    Fact("ma-applied4", "MA", R, 31, "quadratic forms"),
    Fact("ma-frames", "MA", R, 32, "a lazy plan (LazyFrame) that checks every step"),
    Fact("ma-frames2", "MA", R, 32, "the Java frame engine (select, filter, with-columns, group-by"),
    Fact("ma-frames3", "MA", R, 32, "a second frame engine that sends the canonical plan and Arrow IPC files to a Polars worker"),
    Fact("ma-health", "MA", R, 34, "DrishtiMath.health(): UP, DEGRADED or DOWN with reasons in words"),
    Fact("ma-finance", "MA", R, 52, "Finance measures (value-at-risk, expected shortfall, backtests, SIMM, FRTB, exposure) are Drishti Quant's"),
    Fact("ma-tut", "MA", R, 47, "hands-on tutorials whose code and output are checked against math-examples"),
    Fact("ma-cook", "MA", R, 111, "twenty short recipes, checked against the code"),
    Fact("ma-seeds", "MA", R, 76, "Tests use fixed seeds and small sizes"),
    Fact("ma-build", "MA", R, 72, "java/mvnw -f java/pom.xml clean install"),
    Fact("ma-java21", "MA", R, 75, "Java 21 and a Maven cache"),
    Fact("ma-layers", "MA", R, 56, "ImportRulesTest keeps the layers and forbids cycles"),
    Fact("ma-pkg-core", "MA", R, 60, "depends on nothing"),
    Fact("ma-pkg-spi", "MA", R, 61, "the provider seam, the native registry, the mode switch and health"),
    Fact("ma-pkg-mem", "MA", R, 62, "spans, leases, mapped files, workspace"),
    Fact("ma-pkg-lin", "MA", R, 63, "decompositions, BLAS, nearest correlation"),
    Fact("ma-pkg-stat", "MA", R, 64, "statistics by job"),
    Fact("ma-pkg-sim", "MA", R, 65, "interpolation, optimisation, random streams and generators, simulation"),
    Fact("ma-pkg-par", "MA", R, 66, "the chunk pool and its rules"),
    Fact("ma-pkg-frame", "MA", R, 67, "frames and the lazy plan; the Polars-backed frame engine; Arrow views"),
    Fact("ma-pyrun", "MA", R, 42, "the Python runtime as built"),
    Fact("ma-pyflight", "MA", R, 43, "remote Python workers over Arrow Flight: design only"),
    Fact("ma-pyrun-doc", "MA", R, 94, "pack-declared Python functions as built"),
    Fact("ma-flight-doc", "MA", R, 95, "design only"),
    Fact("ma-docs-guides", "MA", R, 46, "the maths, the algorithm, accuracy and complexity of each family"),
    Fact("ma-docs-ref", "MA", R, 48, "generated from the sources"),
    Fact("ma-doc-choose", "MA", R, 112, "Choosing the right function"),
    Fact("ma-doc-pitfalls", "MA", R, 113, "Memory on large data, accuracy and pitfalls"),
]


def build(d):
    d.title("Drishti Math", "One home for the maths of Drishti", facts=["ma-one-home", "ma-summary"],
            tagline="Maths and statistics on views over buffers the host owns")
    d.summary([
        ("What it is", "One home for the maths and statistics of Drishti, on views over buffers the host owns."),
        ("What it takes", "Numbers in and numbers out: never a trade, an instrument or a payoff, and no Drishti dependency."),
        ("What works", "Views, reductions, sorting, BLAS, decompositions, memory beyond the heap, parallel chunks, applied maths and frames, in pure Java, with optional native libraries."),
        ("What is proven", "Documents: {fig:F-MA-TUTORIALS} tutorials and {fig:F-MA-RECIPES} recipes whose code and output are checked against the code."),
        ("Where the finance is", "Value-at-risk, expected shortfall and the other finance measures belong to Drishti Quant, not to this library."),
    ], ["ma-one-home", "ma-nodep", "ma-views", "ma-tut", "ma-cook", "ma-finance", "ma-frames", "ma-status"],
        "Five questions: what it is, what it takes, what works, what is proven, where the finance is.")
    d.chapter_opener("01", "Why", "Why: one home for the maths, with no trade in sight.")
    d.bullets("Numbers in, numbers out", [
        "It takes numbers and returns numbers.",
        "It never takes a trade, an instrument or a payoff.",
        "It has no Drishti dependency.",
        "It is not published to any registry: consumers build it from source."], ["ma-takes", "ma-nodep", "ma-noreg"])
    d.bullets("Finance sits one level up", [
        "Value-at-risk, expected shortfall, backtests, FRTB and exposure are Drishti Quant's.",
        "Drishti Quant lives in the risk product; this library stays free of finance words.",
        "A guard keeps finance terms out of every public name."], ["ma-finance", "ma-takes"])
    d.chapter_opener("02", "How it works", "How it works: views, one summation order, linear algebra, memory, parallel chunks, applied maths, frames and native libraries.")
    d.bullets("Views over buffers the host owns", [
        "Heap arrays, direct buffers and memory-mapped buffers are all viewed, not copied.",
        "Vectors and matrices have strides: row-major, column-major, transpose, diagonal and slices.",
        "Pure-Java kernels always work; native libraries sit behind the same functions."], ["ma-views", "ma-views2", "ma-java", "ma-natives"])
    d.bullets("One summation order", [
        "A fixed-block pairwise sum gives the same bits on every view kind and machine.",
        "Reductions: sum, absolute sum, dot, norm, argmin, argmax, min and max.",
        "Sorting follows the IEEE total order, with ties broken by the lower index."], ["ma-pairwise", "ma-reduce", "ma-sort"])
    d.bullets("Linear algebra, native or Java", [
        "BLAS routines, tiled, with each cell equal to the dot product bit for bit.",
        "Cholesky, LU with partial pivoting, and solve.",
        "OpenBLAS and LAPACK behind the same calls, with a live switch back to Java.",
        "The Java kernels always serve when the native library cannot."], ["ma-blas", "ma-decomp", "ma-natives", "ma-native-row"])
    d.bullets("Larger than the heap, and in parallel", [
        "Spans address chunks by a long; mapped files and a workspace with a cap, pooled off-heap slabs and spill.",
        "An Arrow IPC file is mapped read-only and read in place, with no copy.",
        "Chunks of one reduction run on a bounded pool the host creates and closes, with the same bits as one thread."], ["ma-memory", "ma-arrow", "ma-parallel"])
    d.bullets("Applied maths", [
        "Interpolation of curves and surfaces on supplied nodes.",
        "Optimisation, from Brent and Nelder-Mead to linear and quadratic programs.",
        "Simulation: factor draws, resampling, Brownian bridge and exact paths.",
        "Quadratic forms: the root, Euler shares and the two-level form."], ["ma-applied", "ma-applied2", "ma-applied3", "ma-applied4"])
    d.bullets("Frames", [
        "A frame, a column and an expression, with a lazy plan that checks every step.",
        "A plan that is written as canonical JSON.",
        "The Java frame engine: select, filter, group-by, joins, sort, pivot and windows.",
        "A second engine sends the plan and Arrow files to a Polars worker, so a frame larger than memory is answered in a bounded pool."],
        ["ma-frames", "ma-frames2", "ma-frames3"])
    d.chapter_opener("03", "Evidence", "Evidence: documents checked against the code.")
    d.bullets("Documents checked against the code", [
        "There are {fig:F-MA-TUTORIALS} hands-on tutorials whose code and output are checked against the examples.",
        "A cookbook of {fig:F-MA-RECIPES} short recipes, checked against the code.",
        "Guides give the maths, the algorithm, accuracy and complexity of each family.",
        "The reference is generated from the sources.",
        "Tests use fixed seeds and small sizes."], ["ma-tut", "ma-cook", "ma-docs-guides", "ma-docs-ref", "ma-seeds"])
    d.chapter_opener("04", "Operating it", "Operating it: build from source, and health in words.")
    d.bullets("Built from source, with health in words", [
        "Java only; a current JDK and a Maven cache are enough to build.",
        "Built from source with the Maven wrapper; no registry is involved.",
        "A health call reports UP, DEGRADED or DOWN, with reasons in words.",
        "A layer test keeps the packages in order and forbids cycles."], ["ma-build", "ma-java21", "ma-health", "ma-layers", "ma-noreg"])
    d.chapter_opener("05", "Roadmap", "Roadmap: the Python runtime as built, and the one piece that is design only.")
    s = d.content("The Python runtime and what is not built", ["ma-pyrun", "ma-pyrun-doc", "ma-pyflight", "ma-flight-doc"])
    s.text(T.MARGIN, 1.85, 12.1, 1.2, ["The Python runtime is described as built: pack-declared Python functions in worker pools, with the mapped Arrow hand-off between the host and the worker."],
           size=18, name="Python today")
    s.pill("NOT BUILT", T.MARGIN, 3.37)
    s.text(2.4, 3.3, 10.3, 0.5, "Remote Python workers over Arrow Flight: design only.", size=18, anchor="m", name="Not built item")
    d.chapter_opener("A", "Appendix", "Appendix: the packages, and related documents.")
    d.table_slide("Packages", ["Package", "What"], [
        ["Core", "views, reductions, sorting; depends on nothing"],
        ["Provider seam", "the provider seam, the native registry, the mode switch and health"],
        ["Memory", "spans, leases, mapped files, workspace"],
        ["Linear algebra and special", "decompositions, BLAS, nearest correlation; sparse; FFT; special functions"],
        ["Statistics", "descriptive, distributions, tests, regression, multivariate, robust, series, sketches"],
        ["Interpolation, optimisation, simulation", "interpolation, optimisation, random streams and generators, simulation"],
        ["Parallel", "the chunk pool and its rules"],
        ["Frames and Arrow", "frames and the lazy plan; the Polars-backed frame engine; Arrow views"],
    ], [4.0, 8.13], ["ma-pkg-core", "ma-pkg-spi", "ma-pkg-mem", "ma-pkg-lin", "ma-pkg-stat", "ma-pkg-sim", "ma-pkg-par", "ma-pkg-frame"], size=14)
    d.related(["The guides: numerics, statistics and applied maths", "The tutorials and the cookbook", "Choosing the right function", "Memory on large data, accuracy and pitfalls", "The reference"],
              ["ma-doc-choose", "ma-doc-pitfalls", "ma-pyrun-doc"])
