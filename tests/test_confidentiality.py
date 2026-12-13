# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""The confidentiality guard: hashed banned terms and plain patterns over every file, file name, pptx, pdf and git log entry."""
import hashlib
import os
import re
import subprocess
import unittest

from tests._common import ROOT, TEXT_EXT, tracked_files, read_text

from _shared import guard, lint

# SHA-256 of the one e-mail address the repository's commits use
COMMIT_ADDRESS_HASH = "bc5ff94b305408fbf250aed3f5cfba0b7137f39859df82c4105c23ccc081570d"


def _report(rel, hits):
    return [f"{rel}: {kind} at character {pos}" for kind, pos in hits]


class Confidentiality(unittest.TestCase):
    def test_every_tracked_text_file_and_name(self):
        problems = []
        for rel in tracked_files():
            problems += _report("file name " + rel, guard.scan_text(rel))
            if os.path.splitext(rel)[1].lower() in TEXT_EXT and os.path.basename(rel) != "":
                try:
                    text = read_text(rel)
                except UnicodeDecodeError:
                    continue
                problems += _report(rel, guard.scan_text(text))
        self.assertEqual(problems, [])

    def test_pptx_and_pdf_content(self):
        problems = []
        for rel in tracked_files():
            full = os.path.join(ROOT, rel)
            if rel.endswith(".pptx"):
                problems += _report(rel, guard.scan_text(lint.pptx_corpus(full)))
            elif rel.endswith(".pdf"):
                problems += _report(rel, guard.scan_text(lint.pdf_text(full)))
        self.assertEqual(problems, [])

    def test_git_log(self):
        log = subprocess.run(["git", "-C", ROOT, "log", "--format=%an%n%ae%n%cn%n%ce%n%s%n%b%n--end--"],
                             capture_output=True, text=True).stdout
        problems = []
        for i, line in enumerate(log.splitlines()):
            if "@" in line and re.fullmatch(r"[\w.+-]+@[\w-]+\.[\w.]+", line.strip()):
                if hashlib.sha256(line.strip().encode()).hexdigest() != COMMIT_ADDRESS_HASH:
                    problems.append(f"git log line {i}: an author or committer address that the repository does not use")
                continue
            problems += _report(f"git log line {i}", [h for h in guard.scan_text(line)])
        self.assertEqual(problems, [])


class GuardMachinery(unittest.TestCase):
    def test_hash_lookup_fires_on_a_harmless_phrase(self):
        phrase = "purple walrus parade"
        h = guard.ngram_hash(phrase.split())
        old = guard.BANNED_HASHES
        guard.BANNED_HASHES = frozenset(set(old) | {h})
        try:
            hits = guard.scan_text("Intro. The PURPLE-walrus, parade! outro")
            self.assertEqual([k for k, _ in hits], ["banned term"])
            self.assertEqual(guard.scan_text("a purple walrus"), [])
        finally:
            guard.BANNED_HASHES = old

    def test_patterns_fire(self):
        for text in ("x" + "@" + "y.com", "/ho" + "me/someone", "~/Docu" + "ments/a", "Down" + "loads/a", "drishti-bench-" + "scratch"):
            self.assertTrue(guard.scan_text(text), text)

    def test_the_hash_list_is_well_formed(self):
        self.assertGreaterEqual(len(guard.BANNED_HASHES), 14)
        for h in guard.BANNED_HASHES:
            self.assertRegex(h, r"^[0-9a-f]{64}$")

    def test_every_hash_fires_when_the_private_term_list_is_present(self):
        """The list of terms is kept outside this repository; when it is available every hash is proven to fire."""
        path = os.environ.get("DRISHTI_GUARD_TERMS") or os.path.expanduser("~/" + "drishti-bench-" + "scratch/plans/publication-guard-terms.txt")
        if not os.path.exists(path):
            self.skipTest("private term list not available")
        terms = [t.strip() for t in open(path, encoding="utf-8") if t.strip()]
        self.assertEqual(len(terms), len(guard.BANNED_HASHES))
        for t in terms:
            self.assertTrue(guard.scan_text("before " + t + " after"), "a banned hash did not fire")


if __name__ == "__main__":
    unittest.main()
