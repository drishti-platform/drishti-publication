# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Helpers shared by the tests: repository root, tracked files, path set-up."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "decks"))

TEXT_EXT = {".py", ".md", ".html", ".json", ".txt", ".yaml", ".yml", ".toml", ".cfg", ".ini", ""}


def tracked_files():
    """Tracked files plus untracked ones that are not ignored (so a test also covers a file before it is committed)."""
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "--cached", "--others", "--exclude-standard"],
                         capture_output=True, text=True, check=True).stdout
    return sorted(set(out.splitlines()))


def read_text(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()
