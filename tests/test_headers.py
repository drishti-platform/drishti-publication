# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Every tracked .py, .md, .html and .json file carries the copyright header, and no header carries an e-mail address."""
import json
import os
import unittest

from tests._common import ROOT, tracked_files, read_text

PY = "# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved."
MD = "<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->"


class Headers(unittest.TestCase):
    def test_headers(self):
        bad = []
        for rel in tracked_files():
            ext = os.path.splitext(rel)[1]
            if ext not in (".py", ".md", ".html", ".json"):
                continue
            text = read_text(rel)
            first = text.splitlines()[0] if text else ""
            if ext == ".py":
                ok = first == PY or (first.startswith("#!") and text.splitlines()[1] == PY)
            elif ext in (".md", ".html"):
                ok = first == MD
            else:
                ok = next(iter(json.loads(text))) == "_copyright"
            if not ok:
                bad.append(rel)
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
