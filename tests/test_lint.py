# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""The lint rules, each on small plain data."""
import unittest

from tests import _common  # noqa: F401  (sets sys.path)

from _shared import lint as L
from _shared import theme as T


def opener(name, num):
    return L.SlideRec(kind="O", chapter=name, shapes=[L.ShapeRec("Chapter background", ""), L.ShapeRec("Chapter watermark", num),
                                                      L.ShapeRec("Chapter name", name)])


def content(title="T", facts=("f",), text="plain words"):
    return L.SlideRec(kind="C", title=title, facts=list(facts), needs_facts=True, shapes=[L.ShapeRec("Body", text)])


def good_deck():
    recs = [L.SlideRec(kind="T", title="t"), L.SlideRec(kind="S", title="s", facts=["f"], needs_facts=True)]
    for num, name in T.CHAPTERS:
        recs += [opener(name, num), content()]
    recs[-1].kind = "R"
    return recs


class Lints(unittest.TestCase):
    def test_release_patterns(self):
        for bad in ("version 2.9.11 here", "the i10b release", "Elements 4.0 is", "v1.8 text", "Rachana 1.7", "API 1.0", "tag v1.2.1"):
            self.assertTrue(L.release_hits(bad), bad)
        for ok in ("Java 21 and Python 3.10", "the first stable API", "12 cores", "0.275 ms", "in 2026"):
            self.assertFalse(L.release_hits(ok), ok)

    def test_stray_numbers(self):
        self.assertEqual(L.stray_numbers("941 ms and 7", ["941"], {"2026"}), ["7"])
        self.assertEqual(L.stray_numbers("on S3 in 2026", [], {"2026"}), [])
        self.assertEqual(L.stray_numbers("941 and 941", ["941"], set()), ["941"])

    def test_good_deck_passes_when_long_enough(self):
        recs = good_deck()
        self.assertEqual(L.check_deck(recs, set(), {"f"}), [])

    def test_count_limits(self):
        self.assertTrue(any("slide count" in e for e in L.check_deck(good_deck()[:6], set(), {"f"})))
        many = good_deck() + [content() for _ in range(20)]
        many[-1].kind = "R"
        self.assertTrue(any("slide count" in e for e in L.check_deck(many, set(), {"f"})))

    def test_opener_shape_and_order(self):
        recs = good_deck()
        recs[2].shapes.append(L.ShapeRec("Extra", ""))
        self.assertTrue(any("exactly" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[2], recs[4] = recs[4], recs[2]
        self.assertTrue(any("out of order" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[2].shapes[0].text = "words"
        self.assertTrue(any("opener text" in e for e in L.check_deck(recs, set(), {"f"})))

    def test_last_slide_and_pills(self):
        recs = good_deck()
        recs[-1].kind = "C"
        self.assertTrue(any("related-documents" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[3].pills = ["BUILT"]
        self.assertTrue(any("pill" in e for e in L.check_deck(recs, set(), {"f"})))

    def test_facts_text_fit_and_titles(self):
        recs = good_deck()
        recs[3].facts = []
        self.assertTrue(any("no fact" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[3].facts = ["nope"]
        self.assertTrue(any("unknown fact" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[3].shapes[0].min_pt = 9
        self.assertTrue(any("below" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[3].title = "x" * 91
        self.assertTrue(any("characters" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[3].bullets = 7
        self.assertTrue(any("bullets" in e for e in L.check_deck(recs, set(), {"f"})))

    def test_slide_text_numbers_and_releases_are_caught(self):
        recs = good_deck()
        recs[3].shapes[0].text = "we have 17 things"
        self.assertTrue(any("not a register figure" in e for e in L.check_deck(recs, set(), {"f"})))
        recs = good_deck()
        recs[3].shapes[0].text = "tag i10b"
        self.assertTrue(any("release number" in e for e in L.check_deck(recs, set(), {"f"})))

    def test_pill_words_and_lighten(self):
        self.assertEqual(T.PILLS, ("PLANNED", "NOT BUILT", "PROPOSED", "PREVIEW"))
        self.assertEqual(T.lighten("000000", 0.2), "333333")
        self.assertEqual(T.lighten("FFFFFF", 0.2), "FFFFFF")

    def test_corpus_scan_reports_positions_not_terms(self):
        errs = L.scan_corpus("a v1.2.3 b", "pptx")
        self.assertGreaterEqual(len(errs), 1)
        self.assertNotIn("1.2.3", errs[0])

    def test_text_estimate(self):
        self.assertEqual(L.est_lines("a" * 10, 5.0, 12), 1)
        self.assertGreater(L.est_lines("a" * 400, 5.0, 12), 3)


if __name__ == "__main__":
    unittest.main()
