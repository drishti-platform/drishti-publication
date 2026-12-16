# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck (c): Drishti on AWS. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti on AWS",
    "stem": "Drishti-on-AWS",
    "subject": "Running Drishti on AWS: the lake in S3, nodes on ECS with EFS, the daily load, operation, recovery and cost estimates",
    "keywords": "Drishti; AWS; S3; ECS; EFS; Delta; Iceberg",
    "date": "2026-12-13",
    "date_text": "December 2026",
    "audience_line": "For platform and infrastructure teams",
    "allowed_numbers": ["2026"],
}

CG = "docs/guides/CLUSTER_GUIDE.md"
FACTS = [
    Fact("cg-aws", "FW", CG, 1046, "Drishti runs in AWS on ECS with S3 and EFS"),
    Fact("cg-rule", "FW", CG, (1320, 1322), "Nothing of the lake is on EFS"),
    Fact("cg-efs-holds", "FW", CG, (1320, 1322), "must find again after a restart (configuration"),
    Fact("cg-compare", "FW", CG, (1328, 1332), "about USD 1,400 tiered by business date"),
    Fact("cg-compare2", "FW", CG, (1333, 1335), "Athena, Trino, Spark, EMR and Glue read the same Delta tables"),
    Fact("cg-compare3", "FW", CG, (1331, 1331), "every business_date=…/<partition column>=…/ folder is a prefix"),
    Fact("cg-built-for", "FW", CG, (1337, 1338), "Drishti's reads are built for object storage"),
    Fact("cg-access", "FW", CG, 1059, "EFS access point mounted at the same path"),
    Fact("cg-readonly", "FW", CG, 1060, "root file system is read-only"),
    Fact("cg-entry", "FW", CG, 1062, "entry point refuses to start"),
    Fact("cg-image", "FW", CG, 1063, "an image is a version in ECR, not data"),
    Fact("cg-s3-holds", "FW", CG, 1064, "S3 holds the lakes"),
    Fact("cg-service", "FW", CG, (1066, 1067), "One ECS service per Drishti node"),
    Fact("cg-buckets", "FW", CG, (1420, 1422), "every Delta table: data files and _delta_log"),
    Fact("cg-bucket-prot", "FW", CG, 1420, "Block Public Access"),
    Fact("cg-bucket-landing", "FW", CG, 1421, "the sources' dumps"),
    Fact("cg-layout", "FW", CG, (1428, 1432), "business_date="),
    Fact("cg-load-start", "FW", CG, 1470, "EventBridge Scheduler"),
    Fact("cg-load-pub", "FW", CG, (1326, 1326), "publishes one Delta commit with a conditional PUT"),
    Fact("cg-load-lock", "FW", CG, 1472, "another load, backfill or maintenance"),
    Fact("cg-load-scratch", "FW", CG, 1481, "scratch removed (always)"),
    Fact("cg-delta-default", "FW", CG, 1299, "Delta Lake stays the default"),
    Fact("cg-iceberg", "FW", CG, (1299, 1301), "the Iceberg twins of the Delta scripts"),
    Fact("cg-catalog", "FW", CG, (1302, 1304), "the AWS Glue Iceberg REST catalog"),
    Fact("cg-conditional", "FW", CG, (1304, 1306), "A path-based table commits by a conditional create of its next metadata file"),
    Fact("cg-glue-see", "FW", CG, (1306, 1306), "Athena and Spark see the same tables"),
    Fact("lk-iceberg-cat", "LK", "README.md", 42, "Iceberg catalogs: files, REST, S3 Tables, Glue"),
    Fact("cg-caches", "FW", CG, (1539, 1544), "file list of each table"),
    Fact("cg-nvme", "FW", CG, 1288, "the caches: rebuildable from the lake"),
    Fact("cg-s3-std", "FW", CG, 1293, "S3 Standard | 10–100 ms to the first byte"),
    Fact("cg-dry", "FW", CG, (1049, 1050), "takes --help and --dry-run, tested that way"),
    Fact("cg-env", "FW", CG, (1048, 1049), "it holds ids and names, never a secret"),
    Fact("cg-dry-print", "FW", CG, (1342, 1344), "Each script prints its AWS calls with --dry-run"),
    Fact("cg-glue-check", "FW", CG, (1311, 1313), "reads it back bit for bit and drops"),
    Fact("lk-matrix", "LK", "docs/TCK.md", (34, 35), "against an in-process S3 simulator"),
    Fact("lk-conform", "LK", "docs/TCK.md", (4, 6), "a store is conformant when its answer equals the others'"),
    Fact("lk-none", "LK", "docs/TCK.md", (5, 6), "which today declares none"),
    Fact("lk-identical", "LK", "README.md", (29, 31), "feature-identical"),
    Fact("cg-maintain", "FW", CG, (1509, 1511), "nightly"),
    Fact("cg-keep", "FW", CG, (1512, 1513), "about seven years"),
    Fact("cg-nocompact", "FW", CG, 1514, "each day arrives laid out and sorted"),
    Fact("cg-tiers", "FW", CG, (1520, 1522), "which is wrong for a restated or backfilled day"),
    Fact("cg-tier-img", "FW", CG, 1518, "Standard-IA to two years"),
    Fact("cg-drain", "FW", CG, (854, 855), "One action drains a node for a stop"),
    Fact("cg-drain-eff", "FW", CG, (855, 858), "turns readiness OUT_OF_SERVICE"),
    Fact("cg-roll", "FW", CG, (885, 886), "then the consoles last"),
    Fact("cg-roll-step", "FW", CG, (887, 888), "drain"),
    Fact("cg-roll-runner", "FW", CG, (888, 889), "The rolling upgrade runner"),
    Fact("cg-three", "FW", CG, (552, 553), "three identical machines"),
    Fact("cg-shared", "FW", CG, (561, 563), "RDS PostgreSQL Multi-AZ"),
    Fact("cg-notshared", "FW", CG, 567, "What is not shared: each machine's caches"),
    Fact("cg-reco", "FW", CG, (1281, 1282), "for three machines, plain EC2 with the systemd unit is as good and simpler"),
    Fact("cg-fargate-stop", "FW", CG, 1277, "at most 120 s"),
    Fact("cg-backup", "FW", CG, 1261, "daily at 01:00 kept 35 days, monthly kept 13 months"),
    Fact("cg-restore", "FW", CG, (1262, 1263), "Restore one node"),
    Fact("cg-lost", "FW", CG, 1264, "What is lost"),
    Fact("cg-region", "FW", CG, (1266, 1268), "RPO: the replication lag (minutes)"),
    Fact("cg-sizing", "FW", CG, (1604, 1605), "one commit a table a day"),
    Fact("cg-sizing2", "FW", CG, (1606, 1607), "3 to 6 server tasks"),
    Fact("cg-monthly", "FW", CG, (1608, 1610), "list prices, one Region"),
    Fact("cg-price-own", "FW", CG, 1295, "for your own sizing in the AWS Pricing Calculator"),
    Fact("lk-azure", "LK", "docs/ROADMAP.md", 20, "Azure and GCS as StorageProviders"),
    Fact("lk-expose", "LK", "docs/ROADMAP.md", (8, 8), "Let an outside engine read a Delta table as Iceberg"),
    Fact("cg-docs", "FW", CG, (1046, 1048), "deploy/aws/ecs"),
    Fact("cg-ops-guide", "FW", CG, 1051, "OPERATIONS_GUIDE.md"),
    Fact("cg-delta-conn", "FW", CG, 1338, "the Delta connector"),
]


def build(d):
    d.title("Drishti on AWS", "The lake in S3, Delta or Iceberg, on ECS", facts=["cg-aws"], tagline="Running the platform in your account")
    d.summary([
        ("The one rule", "The lake lives in Amazon S3: every table's data files and its log. EFS holds only what a node must find again after a restart."),
        ("What runs where", "ECS runs the server and console of each node, one service per node. EFS holds each node's state at identical paths. S3 holds the lake."),
        ("What is tested", "Every script has a dry run and is tested that way. The parity kit runs each case on local disk, memory and an S3 simulator."),
        ("What it costs", "An estimate for {fig:F-AWS-DATA}: about {fig:F-AWS-COST-S3} a month in S3 against {fig:F-AWS-COST-EFS} in EFS Standard, at list prices."),
        ("What is not built", "Azure and GCS storage back-ends.", "NOT BUILT"),
    ], ["cg-rule", "cg-service", "cg-dry", "cg-compare", "lk-azure"],
        "Five questions: the one rule, what runs where, what is tested, what it costs, what is not built.")
    d.chapter_opener("01", "Why", "Why S3: the lake is read in ranges and kept by business date; EFS keeps small per-node state.")
    d.two_col("The one rule: the lake lives in Amazon S3",
              ("In S3", ["Every table's Parquet data files and its Delta log.", "Business data needs no file system: the connectors read S3 directly."]),
              ("On EFS", ["Only what a node must find again after a restart: configuration, users and tokens, Drishti*net state and warm caches.",
                          "The loader's scratch folder: one day of one table, for the minutes of a load."]),
              ["cg-rule", "cg-efs-holds", "cg-s3-holds"])
    d.table_slide("Why S3 and not EFS", ["", "Amazon S3", "Amazon EFS"], [
        ["**{fig:F-AWS-DATA} a month**", "about {fig:F-AWS-COST-S3} tiered by business date; {fig:F-AWS-COST-S3-ALL} all Standard",
         "{fig:F-AWS-COST-EFS} in Standard; {fig:F-AWS-COST-EFS-IA} in IA, plus a charge on every byte read"],
        ["**Request rate**", "at least {fig:F-AWS-RATE-W} writes and {fig:F-AWS-RATE-R} reads a second per prefix; every business-date partition folder is a prefix",
         "one file system's limits, shared by every node, loader and job"],
        ["**One read**", "{fig:F-AWS-READ} to the first byte; Drishti reads one row group", "much faster to the first byte"],
        ["**Tiers**", "by business date, still read in milliseconds", "by last access only"],
        ["**Other readers**", "Athena, Trino, Spark, EMR and Glue read the same Delta tables", "only what mounts it"],
        ["**Writers**", "conditional writes make concurrent commits safe", "POSIX hard links"],
    ], [2.2, 5.5, 4.43], ["cg-compare", "cg-compare2", "cg-compare3", "cg-built-for"], size=14,
        below="Costs are list-price estimates, as the cluster guide states them.")
    d.chapter_opener("02", "How it works", "How it works: ECS, EFS and S3, the buckets, the daily load, Delta and Iceberg, caches and disks.")
    d.table_slide("ECS, EFS and S3: who holds what", ["Mechanism", "What it guarantees"], [
        ["Every written path is an EFS access point mounted at the same path", "a task that stops, restarts or gets a new image comes back to exactly its files"],
        ["The root file system is read-only", "a write anywhere else fails at once, naming the path, instead of being lost"],
        ["The entry point refuses to start if a writable path is not mounted or not NFS", "a task with a wrong mount never runs"],
        ["The image holds only what never changes", "an image is a version in ECR, not data"],
        ["S3 holds the lakes, read directly by the connectors", "business data needs no file system"],
    ], [5.6, 6.53], ["cg-access", "cg-readonly", "cg-entry", "cg-image", "cg-s3-holds", "cg-service"], size=14,
        below="One ECS service per Drishti node, each running one task with two containers, server and console. A node has a fixed name and its own EFS folders.")
    d.table_slide("Buckets and the table layout", ["Bucket", "Holds", "Protections and retention"], [
        ["Lake", "every Delta table: data files and its log", "versioning, encryption with managed keys, public access blocked, TLS only, reached through the VPC endpoint; noncurrent versions expire after {fig:F-AWS-NONCURRENT}"],
        ["Landing", "the sources' dumps", "the same protections; dumps expire after {fig:F-AWS-LANDING}"],
        ["Logs", "S3 access logs", "expire after {fig:F-AWS-LOGS}"],
    ], [1.8, 3.6, 6.73], ["cg-buckets", "cg-bucket-prot", "cg-bucket-landing", "cg-layout"], size=14,
        below="Each table is a folder per business date, then per partition column, so every date is its own prefix. The log keeps a checkpoint and stays in S3 Standard.")
    d.flow("The daily load", [
        ("Schedule", "EventBridge starts the loader task on its schedule."),
        ("Build", "The loader syncs the day's dump to EFS scratch and builds a scratch Delta table."),
        ("Sync", "It syncs the data files to the lake bucket."),
        ("Publish", "One Delta commit with a conditional PUT; then metrics."),
    ], ["cg-load-start", "cg-load-pub", "cg-load-lock", "cg-load-scratch", "cg-sizing"],
        note=["One commit a table a day. The scratch folder is removed, always.",
              "Another load, backfill or maintenance on the same table holds its lock: the second one stops."], box_h=2.4)
    d.two_col("Delta is the default; Iceberg per table",
              ("Delta, by default", ["Delta Lake stays the default for every table.",
                                     "A conditional PUT publishes each commit, which makes two writers safe."]),
              ("Iceberg, for chosen tables", ["A deployment lists the tables it keeps in Iceberg and runs the Iceberg twins of the Delta scripts.",
                                              "Path-based tables in S3 or the AWS Glue Iceberg REST catalogue; S3 Tables also work.",
                                              "A path-based table commits by a conditional create of its next metadata file. With Glue, Athena and Spark see the same tables."]),
              ["cg-delta-default", "cg-iceberg", "cg-catalog", "cg-conditional", "cg-glue-see", "lk-iceberg-cat", "cg-load-pub"])
    d.table_slide("Caches and disks", ["Cache", "Where", "After a restart"], [
        ["File list of each table", "heap", "re-read from the checkpoint"],
        ["Parquet footers", "heap", "re-read on first use, one ranged GET"],
        ["Id maps of days", "heap and disk", "memory-mapped from disk: no scan"],
        ["Documents", "heap and RocksDB on disk", "warm from disk"],
        ["Type-ahead", "heap and segment files", "rebuilt from the id maps"],
    ], [3.4, 3.6, 5.13], ["cg-caches", "cg-nvme", "cg-s3-std"], size=16,
        below="Instance-store NVMe suits the caches, which are rebuildable from the lake. S3 Standard, {fig:F-AWS-READ} to the first byte, holds the lake.")
    d.chapter_opener("03", "Evidence", "Evidence: dry runs on every script, and the same answers on every store.")
    d.bullets("Every script has a dry run and is tested that way", [
        "Every script reads one environment file of ids and names, never a secret, and takes --help and --dry-run.",
        "A dry run prints each AWS call before anything runs: run it first in a development account.",
        "The Glue check creates a database and a table written by Drishti's loader, reads it back bit for bit and drops it. A zero exit means Glue works end to end."],
        ["cg-dry", "cg-env", "cg-dry-print", "cg-glue-check"])
    d.bullets("The same answers on every store", [
        "A case is data. The parity kit runs it on each store: Delta, Iceberg, plain files, PostgreSQL and Aerospike.",
        "The same case runs again with the lake in memory and with the lake on S3, against an in-process S3 simulator.",
        "A store conforms when its answer equals the others'. No difference is declared today.",
        "The {fig:F-LK-STORES} stores are feature-identical; the file stores run on local disk, on S3 or in memory."],
        ["lk-matrix", "lk-conform", "lk-none", "lk-identical"])
    d.chapter_opener("04", "Operating it", "Operating it: maintenance, rolling upgrades, three machines, recovery and cost.")
    d.bullets("Maintenance and storage tiers by business date", [
        "Maintenance runs nightly, per table under its lock: checkpoint, retention and vacuum. There is no compaction, because each day arrives laid out and sorted.",
        "Retention keeps {fig:F-AWS-KEEP} business days, about seven years. The vacuum window is {fig:F-AWS-VACUUM}.",
        "Tiers follow the business date, not the write age: S3 Standard up to {fig:F-AWS-TIER-DAYS}, Standard-IA to two years, then Glacier Instant Retrieval.",
        "An age-since-writing rule is wrong for a restated or backfilled day, so lifecycle rules are written with dates and rewritten nightly."],
        ["cg-maintain", "cg-keep", "cg-nocompact", "cg-tiers", "cg-tier-img"])
    d.two_col("Zero downtime: drain, then roll one node at a time",
              ("Drain", ["One action drains a node for a stop.",
                         "Drishti*net stops forwarding to it, it hands its shards to their next owners and readiness turns OUT_OF_SERVICE.",
                         "The node reports when it is safe to stop; the settle time is {fig:F-AWS-SETTLE}."]),
              ("Roll", ["BI and data-serving first, then the servers that gather, then the servers that hold shards one zone at a time, then the consoles last.",
                        "Each node: drain, safe to stop, stop, upgrade, start, readiness, next.",
                        "A rolling upgrade runner does this from an inventory."]),
              ["cg-drain", "cg-drain-eff", "cg-roll", "cg-roll-step", "cg-roll-runner"])
    d.table_slide("Three machines; EC2, ECS or Fargate", ["Role", "Recommended"], [
        ["Servers with large local caches", "ECS with EC2 capacity, or Managed Instances, on NVMe instances, one task a host"],
        ["Consoles, scheduled loads and maintenance", "Fargate; a stop takes at most {fig:F-AWS-FARGATE-STOP}"],
        ["The smallest highly available layout", "plain EC2 with the systemd unit is as good and simpler"],
        ["Shared outside the machines", "the lake in S3; RDS PostgreSQL Multi-AZ; a load balancer across zones"],
    ], [4.4, 7.73], ["cg-three", "cg-shared", "cg-notshared", "cg-reco", "cg-fargate-stop"], size=16,
        below="The smallest highly available Drishti is {fig:F-AWS-MACHINES} identical machines, each with one server and one console. Each machine's caches are not shared.")
    d.table_slide("Backup and disaster recovery", ["Item", "Plan"], [
        ["Back-up", "AWS Backup: daily, kept {fig:F-AWS-BACKUP-D}; monthly, kept {fig:F-AWS-BACKUP-M}; the vault is locked against deletion"],
        ["Restore one node", "set the service to zero tasks, restore the node's folder from the recovery point to the same path, start the service"],
        ["Restore everything", "stop every service, restore the whole deployment folder, start the seeds first, then the rest"],
        ["What is lost", "changes since the recovery point; users, roles and tokens come back from the other nodes"],
    ], [2.8, 9.33], ["cg-backup", "cg-restore", "cg-lost", "cg-region"], size=15,
        below="A recovery Region holds replicas of the lake bucket and of EFS. The recovery point objective is the replication lag, minutes; the recovery time is tens of minutes.")
    s = d.content("Sizing and monthly cost, as estimates", ["cg-sizing", "cg-sizing2", "cg-monthly", "cg-price-own"])
    s.table(T.MARGIN, 1.85, 7.3, ["Line", "Per month"], [
        ["S3, {fig:F-AWS-DATA}, tiered", "about {fig:F-AWS-COST-S3}"],
        ["Requests", "{fig:F-AWS-REQ}"],
        ["Retrievals", "tens to a few hundred USD"],
        ["Three Fargate nodes", "{fig:F-AWS-FARGATE}"],
        ["Loader and maintenance", "{fig:F-AWS-LOADER-COST}"],
        ["EFS, for a terabyte", "about {fig:F-AWS-EFS-MONTH} plus throughput"],
        ["Monitoring, secrets, endpoints, balancer", "{fig:F-AWS-OTHER-COST}"],
    ], [4.2, 3.1], size=14, max_h=4.5)
    s.text(8.2, 1.85, 4.5, 4.6, [
        "Seven years of business days: about {fig:F-AWS-DAILY} of Parquet a day, about {fig:F-AWS-FILES-DAY} files a day, about {fig:F-AWS-FILES-LIVE} live files.",
        "{fig:F-AWS-TASKS} server tasks of {fig:F-AWS-TASK-SIZE}; a loader task of {fig:F-AWS-LOADER-SIZE}.",
        "List prices, one Region. Price your own sizing in the AWS Pricing Calculator."],
           size=T.PT_BODY_MIN, bullet=True, space_after=8, count_bullets=True, name="Sizing notes")
    d.chapter_opener("05", "Roadmap", "Roadmap: what is not built, and what is only proposed.")
    s = d.content("Not built", ["lk-azure", "lk-expose"])
    items = [("NOT BUILT", "Azure and GCS storage back-ends for the lake."),
             ("PROPOSED", "Showing a table in the other format, Delta as Iceberg or the reverse, without a copy.")]
    y = 2.0
    for pill, txt in items:
        s.pill(pill, T.MARGIN, y + 0.07)
        s.text(2.2, y, 10.5, 0.8, txt, size=20, anchor="m", name="Roadmap item")
        y += 1.0
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(facts=["cg-sizing", "cg-monthly"])
    d.related(["The cluster guide: the sections on Drishti on AWS and on the Delta lake in S3 at scale",
               "The data lake guide", "The operations guide", "The Delta and Iceberg connector READMEs",
               "The deployment scripts under deploy/aws", "The deck Drishti Platform Overview"], ["cg-docs", "cg-ops-guide", "cg-delta-conn"])
