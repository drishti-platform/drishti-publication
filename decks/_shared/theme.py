# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Sizes, fonts and the palette. One place; every deck uses it."""

SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5
SLIDE_W_EMU = 12192000
SLIDE_H_EMU = 6858000

FONT_TEXT = "Arial"
FONT_CODE = "Courier New"

PT_BODY = 18          # 16 is the minimum for body text
PT_BODY_MIN = 16
PT_TABLE = 12
PT_TITLE = 28
PT_FOOTNOTE = 10
PT_MIN = 10

INK = "1B1B1F"
GREY = "5A5A64"
LIGHT_GREY = "EDEDF0"
RULE = "C9C9D0"
WHITE = "FFFFFF"

MARGIN = 0.6

DECK_COLOURS = {
    "platform-overview": "A51C30",
    "risk-and-banking-var": "8A1626",
    "drishti-on-aws": "0B1E3B",
    "rachana-and-sutra": "2D2A6E",
    "elements": "9A5B0C",
    "lake": "0E5A6B",
    "rupaka": "5B2A6E",
    "genomics": "1F6F66",
    "api": "2F3B4C",
    "genui-sample": "1E5B3A",
    "math-preview": "4D5A1E",
}

CHAPTERS = [("01", "Why"), ("02", "How it works"), ("03", "Evidence"),
            ("04", "Operating it"), ("05", "Roadmap"), ("A", "Appendix")]
CHAPTER_NAMES = [n for _, n in CHAPTERS]

PILLS = ("PLANNED", "NOT BUILT", "PROPOSED", "PREVIEW")
PILL_COLOURS = {"PLANNED": "B26A00", "NOT BUILT": "7A2E2E", "PROPOSED": "3B5B8C", "PREVIEW": "5A4A8C"}

COPYRIGHT_LINE = "Proprietary. © 2026 Ashutosh Sinha."
AUTHOR = "Ashutosh Sinha"


def lighten(hex_colour: str, amount: float = 0.20) -> str:
    """Move a colour towards white by `amount` (0..1)."""
    h = hex_colour.lstrip("#")
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    out = [round(c + (255 - c) * amount) for c in rgb]
    return "".join(f"{c:02X}" for c in out)
