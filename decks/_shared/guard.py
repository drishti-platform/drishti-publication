# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Confidentiality guard: hashed banned terms and plain patterns.

The banned terms themselves are never written in this repository. A text is split into lower-case words (anything that is not a
letter or a digit separates words); every run of one to three words is hashed with SHA-256 and looked up in BANNED_HASHES.
A report names the place, never the term.
"""
import hashlib
import re

BANNED_HASHES = frozenset("""
c3a9b82d44e16c34a3cf9b9cbddd17a5608900a4dddee809bbcf38d4491cf438
f3a0bd2a94c755d5454337c8447f068e709db100a2e61b1b5db6fe3df911be43
8588b8c524e36861c7c687907052b943393bbe14fef431c5a741859258d9a15f
04010017b4a44141d118dc7d0a59420179cea0030aac2d7e0a039f72f2a8fd06
21de197f70188c595a3815a6f862991fff9bf8f86c4e514e431daac6a11f143b
7579d62a97d8c913e8d387f935daccf298ee65a28b4de68688821b0ea4a09519
22e9e3da5fe99f624417258d28178ce47efdf34f6f20ad8f66040811f01bd421
3cceb80ddf26094426e657c69ddd6569ed7577e85bca02b299a2a9c61a6d38cb
4d93dddb39519a936e8cf9291df67394f4f5daa9af4a59a681806adeb1ab5430
a7a4ded2d5035adb26a222c67032f04cfcd2279ab508cf2a7ff612aead97551e
c857d09db23e6822e3600bc06ad8d58f92ed62bc8efd81c753f77048662cb97d
c70eca6b0f88f44d81a41311647e50fda1ac454ec04ffd442b0eb4743a993131
7c38d5864015fc722b62d2f5b8cf69be50bcea73de4cfb745c8b9780e9e8d9f5
2e8aae79d9566c6391cbf216d0b40760bde9bd51a6c5b0b970a248f679cd718f
""".split())

MAX_NGRAM = 3
_WORD = re.compile(r"[a-z0-9]+")

PATTERNS = [
    ("e-mail address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    # written in pieces so that this file does not match its own patterns
    ("home path", re.compile("/ho" + "me/")),
    ("documents path", re.compile("~/Docu" + "ments")),
    ("downloads path", re.compile("Down" + "loads/")),
    ("scratch path", re.compile("drishti-bench-" + "scratch")),
]


def ngram_hash(words):
    return hashlib.sha256(" ".join(words).encode("utf-8")).hexdigest()


def scan_text(text: str):
    """Return a list of (kind, character offset) hits. Never returns the matched term."""
    hits = []
    lowered = text.lower()
    spans = [(m.start(), m.group()) for m in _WORD.finditer(lowered)]
    words = [w for _, w in spans]
    for i in range(len(words)):
        for n in range(1, MAX_NGRAM + 1):
            if i + n > len(words):
                break
            if ngram_hash(words[i:i + n]) in BANNED_HASHES:
                hits.append(("banned term", spans[i][0]))
    for kind, rx in PATTERNS:
        for m in rx.finditer(text):
            hits.append((kind, m.start()))
    return hits
