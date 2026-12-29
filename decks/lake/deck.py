# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck: Drishti Lake. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Lake",
    "stem": "Drishti-Lake",
    "subject": "Drishti Lake: Delta, Iceberg and plain files, loaded and read as one lake",
    "keywords": "Drishti; Lake; Delta; Iceberg; Parquet; parity kit",
    "date": "2026-12-29",
    "date_text": "December 2026",
    "audience_line": "For data engineers and architects",
    "allowed_numbers": ["2026", "21", "3.13", "3.11"],
}

R = "README.md"
LB = "docs/BENCHMARK.md"
T_ = "docs/TCK.md"
FACTS = [
    Fact("lk-one", "LK", R, (22, 24), "One lake. Every store."),
    Fact("lk-what", "LK", R, 24, "Delta, Iceberg, plain files, PostgreSQL and Aerospike, loaded and read as one lake"),
    Fact("lk-official", "LK", R, (26, 28), "through the official libraries"),
    Fact("lk-loads", "LK", R, (28, 29), "loads JSON Lines (plain, gzip, zstd, zip, tar) and Parquet files concurrently"),
    Fact("lk-inbox", "LK", R, (28, 28), "takes hand-overs from an inbox"),
    Fact("lk-healthy", "LK", R, (28, 30), "retention, delete by date, undo of a load, relocation"),
    Fact("lk-one-cmd", "LK", R, (29, 30), "one maintenance command for every store"),
    Fact("lk-three", "LK", R, (30, 31), "feature-identical"),
    Fact("lk-notquery", "LK", R, 31, "It is not a query engine and not a catalog service"),
    Fact("lk-design", "LK", "docs/DESIGN.md", (9, 12), "not a format, not a query engine, and it prices nothing"),
    Fact("lk-design-pos", "LK", "docs/DESIGN.md", (9, 11), "a loading-and-table layer over the official libraries"),
    Fact("lk-parts", "LK", R, (37, 48), "lake-api"),
    Fact("lk-parts2", "LK", R, (42, 44), "Iceberg catalogs: files, REST, S3 Tables, Glue"),
    Fact("lk-load-part", "LK", R, 43, "the inbox (.ready hand-over, ledger, routes)"),
    Fact("lk-rowstore", "LK", R, 43, "the segment log both database stores keep a table in"),
    Fact("lk-dbstores", "LK", R, 44, "the two database stores on that log"),
    Fact("lk-io", "LK", R, 39, "S3 with TLS and proxies"),
    Fact("lk-memory", "LK", R, 44, "the in-memory lake (mem://) with a hard cap, retention and a replenish source"),
    Fact("lk-contracts", "LK", R, 45, "the reader and the row checker"),
    Fact("lk-python", "LK", R, (47, 47), "the Python path: the loader for Delta on the same configuration"),
    Fact("lk-python2", "LK", R, (56, 57), "runs the loader for Delta on the same lake file and holds the data contracts"),
    Fact("lk-tck-case", "LK", T_, (4, 6), "A case is data"),
    Fact("lk-tck-conf", "LK", T_, (4, 6), "a store is conformant when its answer equals the others'"),
    Fact("lk-tck-none", "LK", T_, (5, 6), "which today declares none"),
    Fact("lk-tck-fresh", "LK", T_, (4, 5), "in a fresh folder"),
    Fact("lk-tck-matrix", "LK", T_, (33, 36), "against an in-process S3 simulator"),
    Fact("lk-gate-1", "LK", T_, 56, "The build with every test and guard"),
    Fact("lk-gate-2", "LK", T_, (52, 53), "The Delta interop tests, both ways with delta-rs"),
    Fact("lk-gate-3", "LK", T_, 57, "The Python tests"),
    Fact("lk-gate-4", "LK", T_, 57, "The kit twice: the results must be identical"),
    Fact("lk-gate-5", "LK", T_, (53, 55), "every loader setting, loader flag, .ready key and LK- error code is used by some case"),
    Fact("lk-gate-6", "LK", T_, (55, 58), "every case equals its Delta case"),
    Fact("lk-bench-method", "LK", LB, (4, 13), "one table of 10,000 positions"),
    Fact("lk-bench-iceberg", "LK", LB, (15, 16), "the Iceberg rows stand, the Delta rows do not and are to be measured again"),
    Fact("lk-bench-vec", "LK", LB, 20, "206.8 ms (190..349)"),
    Fact("lk-bench-page", "LK", LB, 25, "one decode instead of 50"),
    Fact("lk-bench-ref", "LK", LB, (10, 11), "sides ref (Drishti's plugins"),
    Fact("lk-bench-delta", "LK", LB, (30, 31), "Delta and the files store's vector reads: to be measured on a quiet machine"),
    Fact("lk-cmd-verify", "LK", R, 73, "cd java && ./mvnw clean verify"),
    Fact("lk-cmd-tck", "LK", R, 77, "python3 tools/tck/tck.py --out results.jsonl"),
    Fact("lk-cmd-check", "LK", R, 78, "python3 tools/ci/check.py"),
    Fact("lk-cmd-install", "LK", R, 79, "install a release (on its tag only)"),
    Fact("lk-no-tree", "LK", R, 81, "Never install from a working tree"),
    Fact("lk-reqs", "LK", R, 65, "25 (the build refuses any other)"),
    Fact("lk-nodeps", "LK", R, (66, 67), "Drishti never makes a virtual environment"),
    Fact("lk-postgres", "LK", R, 102, "read a lake's Delta (or Iceberg) tables from PostgreSQL in place"),
    Fact("lk-rm-intro", "LK", "docs/ROADMAP.md", (4, 4), "Wanted, not built"),
    Fact("lk-rm-expose", "LK", "docs/ROADMAP.md", (8, 9), "Let an outside engine read a Delta table as Iceberg"),
    Fact("lk-rm-azure", "LK", "docs/ROADMAP.md", 20, "Azure and GCS as StorageProviders"),
    Fact("lk-rm-batch", "LK", "docs/ROADMAP.md", (22, 24), "A batch form of VectorSink"),
    Fact("lk-docs", "LK", R, (98, 106), "docs/GUIDE.md"),
    Fact("lk-docs2", "LK", R, (101, 105), "docs/POSTGRES.md"),
]


def build(d):
    d.title("Drishti Lake", "One lake, every store", facts=["lk-one"], tagline="Delta, Iceberg, plain files, PostgreSQL and Aerospike behind one interface")
    d.summary([
        ("What it is", "A loading-and-table layer over the official libraries: rows in as JSON Lines under a contract, standards-compliant tables out."),
        ("What is different", "The five stores (Delta, Iceberg, plain files, PostgreSQL and Aerospike) behave the same, and a kit proves it case by case."),
        ("What it does", "Loads, reads and keeps tables healthy: retention, delete by date, undo of a load, relocation and one maintenance command."),
        ("What is proven", "{fig:F-LK-CASES} parity cases, six gates, and a read API measured against the reference."),
        ("What is not built", "Azure and GCS back-ends and a batch sink. Showing a table in the other format is proposed.", "NOT BUILT"),
    ], ["lk-what", "lk-three", "lk-healthy", "lk-tck-conf", "lk-rm-azure"],
        "Five questions: what it is, what is different, what it does, what is proven, what is not built.")
    d.chapter_opener("01", "Why", "Why: one interface over the official libraries, and what Lake is not.")
    d.bullets("Five stores behind one interface", [
        "One library reads a lake file.",
        "It writes and reads Delta and Iceberg tables through the official libraries: Delta Kernel, iceberg-core and Parquet.",
        "Plain JSON Lines day files, PostgreSQL tables and Aerospike tables go through the same interface.",
        "The {fig:F-LK-STORES} stores are feature-identical."], ["lk-what", "lk-official", "lk-three"])
    d.two_col("What it is not",
              ("Not", ["Not a query engine and not a catalogue service.", "Not a format of its own, and it prices nothing."]),
              ("What it is", ["A loading-and-table layer over the official libraries.", "Rows in as JSON Lines under a contract, standards-compliant tables out.",
                              "The same behaviour in Delta, Iceberg, files, PostgreSQL and Aerospike, proven by a kit anyone can run."]),
              ["lk-notquery", "lk-design", "lk-design-pos"])
    d.chapter_opener("02", "How it works", "How it works: the parts, the loader and inbox, healthy tables, five stores, contracts and Python.")
    d.table_slide("What it is made of", ["Part", "What it does"], [
        ["lake-api", "the facade, the store interfaces and the read API"],
        ["lake-io", "storage: local disk, S3 with TLS and proxies, ranged reads, cached Parquet footers, codecs"],
        ["lake-config", "the lake file: tables, roots, partitions, locations, checks"],
        ["lake-delta, lake-iceberg, lake-files", "the three file stores, each on local disk, S3 and memory"],
        ["lake-rowstore", "the segment log both database stores keep a table in: atomic commits, undo by load, versions and time travel, compaction"],
        ["lake-postgres, lake-aerospike", "the two database stores on that log, loaded, read, undone, retained and maintained like the file stores"],
        ["lake-load", "the loader, undo, retention, check, and the inbox"],
        ["lake-memory", "the in-memory lake with a hard cap, retention and a replenish source"],
        ["lake-contracts", "data contracts: the reader and the row checker"],
        ["python/drishti_lake", "the Python path: the loader for Delta on the same configuration, contracts"],
        ["tck, tools", "the parity kit, its runner, the checks and the benchmark scripts"],
    ], [3.6, 8.53], ["lk-parts", "lk-rowstore", "lk-dbstores", "lk-io", "lk-memory", "lk-contracts", "lk-python"], size=12)
    d.two_col("The loader and the inbox",
              ("The loader", ["Loads JSON Lines (plain, gzip, zstd, zip and tar) and Parquet files.", "Loads concurrently.",
                              "Archives, child kinds, load modes and rejects."]),
              ("The inbox", ["Takes hand-overs from an inbox: .ready files, routed to the lake of the kind's connector.",
                             "A ledger and routes keep track of what arrived."]),
              ["lk-loads", "lk-inbox", "lk-load-part"])
    d.bullets("Keeping tables healthy", [
        "Retention, so a table keeps what it should.",
        "Delete by date, and undo of a load.",
        "Relocation of a table.",
        "One maintenance command for every store: compaction, checkpoint and vacuum."], ["lk-healthy", "lk-one-cmd"])
    d.cards("Local, on S3, in memory or in a database", [
        ("Local disk", "Each of the three file stores on local disk."),
        ("On S3", "Each store on S3, with TLS and proxies. Iceberg catalogues: files, REST, S3 Tables and Glue."),
        ("Memory, databases", "A memory lake with a hard cap, retention and a replenish source; PostgreSQL and Aerospike hold tables in a database."),
    ], ["lk-parts2", "lk-io", "lk-memory", "lk-three"], card_h=3.0, size=18)
    d.two_col("Data contracts and the Python package",
              ("Data contracts", ["A reader and a row checker.", "Rows are checked under a contract on the way in."]),
              ("The Python package", ["The loader for Delta, on the same lake file.", "The data contracts, and a front for the Java tools."]),
              ["lk-contracts", "lk-python", "lk-python2"])
    d.chapter_opener("03", "Evidence", "Evidence: the parity kit, six gates, and the read API against the reference.")
    d.bullets("The parity kit", [
        "A case is data. The kit runs each of the {fig:F-LK-CASES} cases on each store, in a fresh folder, and writes one result line per case.",
        "A store is conformant when its answer equals the others'.",
        "The same cases run again with the lake in memory, on an S3 simulator and through the Python path; the database stores run when their containers are reachable.",
        "A difference is declared or it is a failure, never a skip. Today the kit declares none."],
        ["lk-tck-case", "lk-tck-conf", "lk-tck-none", "lk-tck-fresh", "lk-tck-matrix"])
    d.table_slide("Six gates", ["Gate", "What it holds"], [
        ["Build", "the build with every test and guard"],
        ["Interop", "Delta tables read and written both ways with delta-rs, at pinned versions"],
        ["Python", "the Python tests"],
        ["The kit twice", "the two result sets must be identical"],
        ["Coverage", "every loader setting, flag, .ready key and error code is used by some case; the case list only grows"],
        ["Comparison", "every case equals its Delta case; the memory, S3 and Python rows equal the local row; results over the product equal the stored reference results"],
    ], [2.4, 9.73], ["lk-gate-1", "lk-gate-2", "lk-gate-3", "lk-gate-4", "lk-gate-5", "lk-gate-6"], size=15)
    d.table_slide("The read API against the reference", ["Read", "Reference", "Read API"], [
        ["Iceberg, vectors, one decoder", "{fig:F-LK-READ-VEC-REF}", "{fig:F-LK-READ-VEC-API}"],
        ["Iceberg, vectors of a page", "{fig:F-LK-READ-PAGE-REF}", "{fig:F-LK-READ-PAGE-API}"],
    ], [5.6, 3.3, 3.23], ["lk-bench-method", "lk-bench-iceberg", "lk-bench-vec", "lk-bench-page", "lk-bench-ref", "lk-bench-delta"], size=18,
        below="Iceberg rows only: the Delta rows were taken on a busy machine and do not stand. A page read costs one decode instead of fifty.")
    d.chapter_opener("04", "Operating it", "Operating it: build, check and install from a tag.")
    d.table_slide("Build, check, install from a tag", ["Task", "Command"], [
        ["Every module, test and guard", "cd java && ./mvnw clean verify"],
        ["The parity kit", "python3 tools/tck/tck.py --out results.jsonl"],
        ["The whole check", "python3 tools/ci/check.py"],
        ["Install a release", "on its tag only"],
    ], [4.5, 7.63], ["lk-cmd-verify", "lk-cmd-tck", "lk-cmd-check", "lk-cmd-install", "lk-no-tree", "lk-reqs", "lk-nodeps", "lk-postgres"], size=16,
        below="Never install from a working tree. Needs a current JDK and Python 3.13 (3.11 is the minimum). PostgreSQL can also read a lake's tables in place.")
    d.chapter_opener("05", "Roadmap", "Roadmap: wanted, not built.")
    s = d.content("Wanted, not built", ["lk-rm-intro", "lk-rm-expose", "lk-rm-azure", "lk-rm-batch"])
    items = [("PROPOSED", "Showing a table in the other format, Delta as Iceberg or the reverse, without a copy."),
             ("NOT BUILT", "Azure and GCS storage back-ends."),
             ("NOT BUILT", "A batch form of the vector sink, only if the benchmark shows it is needed.")]
    y = 2.0
    for pill, txt in items:
        s.pill(pill, T.MARGIN, y + 0.07)
        s.text(2.2, y, 10.5, 0.8, txt, size=20, anchor="m", name="Roadmap item")
        y += 1.0
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(extra_rows=[
        ("Parity cases {fig:F-LK-CASES}", "Counted, not derived: the lines of the case list that are not comments, at the release tag",
         "the case list", "Parity kit document, A case"),
        ("Read timings", "Measured, not derived: the median of ten rounds, one JVM per side and round",
         "one table of positions and scenarios", "Benchmark document, the read API"),
    ], facts=["lk-bench-method", "lk-tck-case"])
    d.related(["The guide: the stores, the loader and the inbox, the read API, data contracts, the Python package", "The design",
               "The parity kit", "Reading a lake's tables from PostgreSQL", "The benchmark document", "The roadmap", "The deck Drishti on AWS"],
              ["lk-docs", "lk-docs2"])
