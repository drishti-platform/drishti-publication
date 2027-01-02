# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Product sources at their release tags: read-only git access and the fact check.

Every claim on a slide is a Fact: a source code, a path, a line (or range) and a needle that must be found within three lines of it.
Nothing here fetches, checks out or builds in a product clone: only `git show`, `git ls-tree` and `git rev-parse`.
"""
import os
import re
import subprocess
from dataclasses import dataclass
from functools import lru_cache

HOME = os.path.expanduser(os.environ.get("DRISHTI_PLATFORM_HOME", "~/IdeaProjects/drishti-platform"))
MATH_HOME = os.path.expanduser(os.environ.get("DRISHTI_MATH_HOME") or os.path.normpath(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "..", "drishti-math")))   # the drishti-math folder beside this repository

# code -> (clone folder name or absolute path, tag)
REPOS = {
    "FW": ("drishti", "v2.9.11.i_13"),
    "RA": ("drishti-rachana", "v1.10.1"),
    "EL": ("drishti-elements", "v4.2.1"),
    "LK": ("drishti-lake", "v0.11.1"),
    "API": ("drishti-api", "v1.1.0"),
    "AI": ("drishti-ai", "v0.10.1"),
    "EN": ("drishti-engines", "v0.6.0"),
    "RK": ("drishti-risk", "v0.6.0"),
    "RU": ("drishti-rupaka", "v0.13.0"),
    "BK": ("drishti-banking", "v1.6.0"),
    "BK2": ("drishti-banking", "v1.6.0"),
    "GN": ("drishti-genomics", "v0.2.1"),
    "GS": ("drishti-genui-sample", "v1.5.1"),
    "IX": ("drishti-platform", "s13"),
    "MA": (MATH_HOME, "v0.3.0"),
    # the newest sources, pinned by commit
    "FW15": ("drishti", "7579f1cd38"),
    "RA15": ("drishti-rachana", "df86c15c"),
    "EL15": ("drishti-elements", "d26f29f6"),
    "EV": ("drishti-events", "3279b85"),
    "FW16": ("drishti", "73022965ed"),
    "EL16": ("drishti-elements", "5e668f2a7e"),
    "API16": ("drishti-api", "44241c973b"),
    "FW17": ("drishti", "7f41b0a717"),
}
ORG = "ORG"
WINDOW = 3  # a needle may sit this many lines from the cited line


class SourceError(Exception):
    pass


def clone_path(code: str) -> str:
    folder, _tag = REPOS[code]
    return folder if os.path.isabs(folder) else os.path.join(HOME, folder)


# Until the release tags exist, DRISHTI_DECK_REFS=develop reads the products at their integration branches (math: the cut branch);
# the build then checks every fact there. A release build runs without it, at the tags above.
DEVELOP_REFS = {"MA": "origin/develop"}


def tag_of(code: str) -> str:
    if os.environ.get("DRISHTI_DECK_REFS") == "develop":
        return DEVELOP_REFS.get(code, "origin/develop")
    return REPOS[code][1]


def _git(code, *args, text=True):
    cmd = ["git", "-C", clone_path(code), *args]
    r = subprocess.run(cmd, capture_output=True, text=text)
    if r.returncode != 0:
        err = r.stderr if text else r.stderr.decode("utf-8", "replace")
        raise SourceError(f"{code}: git {' '.join(args)} failed: {err.strip()[:200]}")
    return r.stdout


@lru_cache(maxsize=None)
def git_show(code: str, path: str) -> str:
    return _git(code, "show", f"{tag_of(code)}:{path}")


def git_show_bytes(code: str, path: str) -> bytes:
    return _git(code, "show", f"{tag_of(code)}:{path}", text=False)


@lru_cache(maxsize=None)
def git_ls_tree(code: str, path: str):
    """List (type, name) of the entries directly under `path` at the tag."""
    out = _git(code, "ls-tree", f"{tag_of(code)}:{path}")
    rows = []
    for line in out.splitlines():
        meta, name = line.split("\t", 1)
        rows.append((meta.split()[1], name))
    return rows


@lru_cache(maxsize=None)
def git_ls_tree_r(code: str, path: str):
    """List every file name (full path) under `path` at the tag, recursively."""
    out = _git(code, "ls-tree", "-r", "--name-only", f"{tag_of(code)}", path)
    return out.splitlines()


def blob_id(code: str, path: str) -> str:
    return _git(code, "rev-parse", f"{tag_of(code)}:{path}").strip()


@lru_cache(maxsize=None)
def org_profile() -> str:
    """The organisation profile README (cited by section heading, not by line)."""
    ref = os.environ.get("DRISHTI_ORG_REF") or ("i11/docs2" if os.environ.get("DRISHTI_DECK_REFS") == "develop" else "main")
    r = subprocess.run(["gh", "api", f"repos/drishti-platform/.github/contents/profile/README.md?ref={ref}", "-q", ".content"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SourceError("ORG: gh api failed: " + r.stderr.strip()[:200])
    import base64
    return base64.b64decode(r.stdout.strip()).decode("utf-8")


def org_section(heading: str) -> str:
    """Text of a section of the profile: '' is the part before the first heading."""
    text = org_profile()
    lines = text.splitlines()
    if heading == "":
        out = []
        for ln in lines:
            if ln.startswith("#"):
                break
            out.append(ln)
        return "\n".join(out)
    start = None
    level = 0
    for i, ln in enumerate(lines):
        m = re.match(r"(#+)\s+(.*)", ln)
        if m and m.group(2).strip() == heading:
            start, level = i + 1, len(m.group(1))
            break
    if start is None:
        raise SourceError(f"ORG: no section '{heading}'")
    out = []
    for ln in lines[start:]:
        m = re.match(r"(#+)\s", ln)
        if m and len(m.group(1)) <= level:
            break
        out.append(ln)
    return "\n".join(out)


def norm(s: str) -> str:
    """Whitespace collapsed; Markdown emphasis and code marks removed."""
    s = s.replace("**", "").replace("`", "").replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def window_text(code: str, path: str, line) -> str:
    text = git_show(code, path)
    lines = text.splitlines()
    a, b = (line, line) if isinstance(line, int) else line
    lo, hi = max(1, a - WINDOW), min(len(lines), b + WINDOW)
    return norm(" ".join(lines[lo - 1:hi]))


@dataclass(frozen=True)
class Fact:
    id: str
    code: str
    path: str          # file path; for ORG the section heading ('' = the opening part)
    line: object       # int, (first, last), or None for ORG
    needle: str

    def cite(self) -> str:
        if self.code == ORG:
            return f"ORG {self.path or 'opening'}"
        return f"{self.code} {self.path}:{self.line if isinstance(self.line, int) else '-'.join(map(str, self.line))}"

    def verify(self):
        """Return (ok, message)."""
        try:
            hay = norm(org_section(self.path)) if self.code == ORG else window_text(self.code, self.path, self.line)
        except SourceError as e:
            return False, str(e)
        if norm(self.needle) in hay:
            return True, "ok"
        return False, f"fact {self.id}: needle not found at {self.cite()}"


def verify_facts(facts):
    bad = []
    for f in facts:
        ok, msg = f.verify()
        if not ok:
            bad.append(msg)
    return bad
