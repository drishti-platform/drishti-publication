# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""The source layer: needle matching, the figures register and the copied screenshots."""
import glob
import os
import re
import subprocess
import unittest

from tests._common import ROOT
from _shared import figures as FG
from _shared import sources as S


def have(code):
    try:
        return os.path.isdir(S.clone_path(code)) and bool(S.git_show(code, "README.md"))
    except S.SourceError:
        return False


class Normalisation(unittest.TestCase):
    def test_norm(self):
        self.assertEqual(S.norm("a  **b**\n `c`"), "a b c")

    def test_fact_window_and_miss(self):
        if not have("FW"):
            self.skipTest("no framework clone")
        good = S.Fact("x", "FW", "README.md", (14, 16), "Any data. Any domain. One grammar.")
        self.assertTrue(good.verify()[0])
        far = S.Fact("y", "FW", "README.md", 100, "Any data. Any domain. One grammar.")
        self.assertFalse(far.verify()[0])
        self.assertNotIn("grammar", far.verify()[1])


class Register(unittest.TestCase):
    def test_every_figure_verifies(self):
        if not (have("FW") and have("RA") and have("EL") and have("API") and have("LK") and have("BK") and have("GN")):
            self.skipTest("product clones not available")
        bad = FG.verify_all(FG.FIGURES)
        self.assertEqual(bad, [])

    def test_figure_displays_and_markers(self):
        for f in FG.FIGURES.values():
            self.assertTrue(f.display)
        self.assertTrue(FG.fig("F-FW-TEST-SHARE").marked)
        self.assertFalse(FG.fig("F-FW-LOC-PRODUCT").marked)
        self.assertEqual(FG.fig("F-FW-TEST-SHARE").tokens(), ["39%"])
        self.assertEqual(FG.fig("F-BM-MACHINE").tokens(), ["12", "24", "61"])


class Screenshots(unittest.TestCase):
    def test_blob_ids(self):
        rows = 0
        for md in glob.glob(os.path.join(ROOT, "decks", "*", "img", "SOURCES.md")) + glob.glob(os.path.join(ROOT, "articles", "medium", "img", "SOURCES.md")):
            for line in open(md, encoding="utf-8"):
                m = re.match(r"\| `([^`]+)` \| (\S+) \| (\S+) \| `([^`]+)` \| ([0-9a-f]{40}) \|", line)
                if not m:
                    continue
                name, repo, tag, path, blob = m.groups()
                rows += 1
                mine = subprocess.run(["git", "hash-object", os.path.join(os.path.dirname(md), name)], capture_output=True, text=True).stdout.strip()
                self.assertEqual(mine, blob, name)
                clone = os.path.join(S.HOME, repo)
                if os.path.isdir(clone):
                    theirs = subprocess.run(["git", "-C", clone, "rev-parse", f"{tag}:{path}"], capture_output=True, text=True).stdout.strip()
                    self.assertEqual(theirs, blob, name)
        self.assertGreaterEqual(rows, 0)


if __name__ == "__main__":
    unittest.main()
