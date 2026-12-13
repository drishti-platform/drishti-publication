# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""The slide forms. A deck script calls these; the look is decided here, once, for every deck."""
import copy
import datetime
import os
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

from . import figures as FG
from . import lint as L
from . import theme as T

ASSETS = os.path.join(os.path.dirname(__file__), "assets")
MARKER = "\u2020"   # one dagger marks every derived or estimated figure; the appendix shows how
FIG_RX = re.compile(r"\{fig:([A-Z0-9-]+)\}")
BOLD_RX = re.compile(r"\*\*(.+?)\*\*")


def rgb(hex_colour: str) -> RGBColor:
    return RGBColor.from_string(hex_colour)


def tint(hex_colour: str, amount: float = 0.90) -> str:
    return T.lighten(hex_colour, amount)


def _strip_style(shape):
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)


class Slide:
    """One slide under construction: primitives that also record what the lints need."""

    def __init__(self, deck, slide, rec):
        self.deck, self.s, self.rec = deck, slide, rec
        self.extra_notes = ""

    # -- text -----------------------------------------------------------------------------
    def _runs(self, p, text, size, color, bold, font):
        """Add runs for `text` (supports **bold** lead-ins). Returns the rendered plain text."""
        out = []
        pos = 0
        for m in BOLD_RX.finditer(text):
            if m.start() > pos:
                out.append((text[pos:m.start()], bold))
            out.append((m.group(1), True))
            pos = m.end()
        if pos < len(text):
            out.append((text[pos:], bold))
        for chunk, b in out:
            r = p.add_run()
            r.text = chunk
            r.font.size = Pt(size)
            r.font.bold = b
            r.font.name = font
            r.font.color.rgb = rgb(color)
        return "".join(c for c, _ in out)

    def text(self, x, y, w, h, paras, size=T.PT_BODY, color=T.INK, bold=False, font=T.FONT_TEXT, align="l", anchor="t",
             name="Text", bullet=False, space_after=6, footer=False, margin=0.05, count_bullets=False):
        """A text box. `paras` is a string or a list of strings (fig placeholders and **bold** supported)."""
        if isinstance(paras, str):
            paras = [paras]
        tb = self.s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tb.name = name
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(margin)
        tf.margin_top = tf.margin_bottom = Inches(0.03)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        rendered = []
        for i, raw in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
            p.space_after = Pt(space_after)
            txt = self.deck.render(raw, self.rec)
            if bullet:
                pPr = p._p.get_or_add_pPr()
                pPr.set("marL", str(int(Inches(0.28))))
                pPr.set("indent", str(-int(Inches(0.28))))
                bu = pPr.makeelement(qn("a:buChar"), {"char": "•"})
                pPr.append(bu)
                if count_bullets:
                    self.rec.bullets += 1
            rendered.append(self._runs(p, txt, size, color, bold, font))
        full = "\n".join(rendered)
        ew = w - 2 * margin - (0.28 if bullet else 0)
        need = L.est_height(full, ew, size, mono=(font == T.FONT_CODE), spacing=1.2) + ((len(paras) - 1) * space_after / 72) + 0.06
        self.rec.shapes.append(L.ShapeRec(name=name, text=full, min_pt=size, footer=footer, overflow=need > h * 1.04))
        return tb

    # -- shapes ---------------------------------------------------------------------------
    def box(self, x, y, w, h, fill, name="Box", rounded=False, line=None, shape=None):
        kind = shape or (MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE)
        sp = self.s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        _strip_style(sp)
        sp.name = name
        if fill is None:
            sp.fill.background()
        else:
            sp.fill.solid()
            sp.fill.fore_color.rgb = rgb(fill)
        if line:
            sp.line.color.rgb = rgb(line)
            sp.line.width = Pt(1)
        else:
            sp.line.fill.background()
        if rounded and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
            sp.adjustments[0] = 0.08
        self.rec.shapes.append(L.ShapeRec(name=name, text=""))
        return sp

    def arrow(self, x, y, w, h, fill=None, name="Arrow", dotted=False):
        sp = self.box(x, y, w, h, fill or self.deck.colour, name=name, shape=MSO_SHAPE.RIGHT_ARROW)
        return sp

    def line(self, x1, y1, x2, y2, colour=T.RULE, width=1.0, dash=False, name="Line"):
        ln = self.s.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        _strip_style(ln)
        ln.name = name
        ln.line.color.rgb = rgb(colour)
        ln.line.width = Pt(width)
        if dash:
            from pptx.enum.dml import MSO_LINE
            ln.line.dash_style = MSO_LINE.DASH
        self.rec.shapes.append(L.ShapeRec(name=name, text=""))
        return ln

    def pill(self, text, x, y, w=1.25, h=0.3):
        if text not in T.PILLS:
            raise ValueError(f"pill '{text}' is not one of {T.PILLS}")
        sp = self.box(x, y, w, h, T.PILL_COLOURS[text], name="Pill", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        sp.adjustments[0] = 0.5
        tf = sp.text_frame
        tf.margin_left = tf.margin_right = Inches(0.04)
        tf.margin_top = tf.margin_bottom = Inches(0.0)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        self._runs(p, text, 11, T.WHITE, True, T.FONT_TEXT)
        self.rec.pills.append(text)
        self.rec.shapes[-1].text = text
        self.rec.shapes[-1].min_pt = 11
        return sp

    def picture(self, path, x, y, w=None, h=None, alt="", name="Picture"):
        kw = {}
        if w is not None:
            kw["width"] = Inches(w)
        if h is not None:
            kw["height"] = Inches(h)
        pic = self.s.shapes.add_picture(path, Inches(x), Inches(y), **kw)
        pic.name = name
        pic._element.nvPicPr.cNvPr.set("descr", alt)
        self.rec.shapes.append(L.ShapeRec(name=name, text=""))
        return pic

    # -- table ----------------------------------------------------------------------------
    def table(self, x, y, w, header, rows, col_w, size=T.PT_TABLE, max_h=None, name="Table"):
        nrows, ncols = len(rows) + (1 if header else 0), len(col_w)
        rendered = [[self.deck.render(c, self.rec) for c in r] for r in rows]
        head = [self.deck.render(c, self.rec) for c in header] if header else None
        heights = []
        allrows = ([head] if head else []) + rendered
        for r in allrows:
            h = max(L.est_height(BOLD_RX.sub(r"\1", c), col_w[i] - 0.2, size) for i, c in enumerate(r)) + 0.14
            heights.append(max(h, 0.34))
        total = sum(heights)
        gf = self.s.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(total))
        gf.name = name
        tbl = gf.table
        for i, cw in enumerate(col_w):
            tbl.columns[i].width = Inches(cw)
        for ri, r in enumerate(allrows):
            tbl.rows[ri].height = Inches(heights[ri])
            is_head = bool(head) and ri == 0
            for ci, c in enumerate(r):
                cell = tbl.cell(ri, ci)
                cell.margin_left = cell.margin_right = Inches(0.08)
                cell.margin_top = cell.margin_bottom = Inches(0.04)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.fill.solid()
                cell.fill.fore_color.rgb = rgb(self.deck.colour if is_head else (tint(self.deck.colour, 0.94) if ri % 2 else T.WHITE))
                p = cell.text_frame.paragraphs[0]
                self._runs(p, c, size, T.WHITE if is_head else T.INK, is_head, T.FONT_TEXT)
        self.rec.shapes.append(L.ShapeRec(name=name, text="\n".join(" | ".join(BOLD_RX.sub(r"\1", c) for c in r) for r in allrows),
                                          min_pt=size, overflow=bool(max_h and total > max_h * 1.02)))
        return gf


class Deck:
    def __init__(self, meta):
        self.meta = meta
        self.colour = meta["colour"]
        self.facts = meta.get("facts", {})
        self.prs = Presentation()
        self.prs.slide_width = Emu(T.SLIDE_W_EMU)
        self.prs.slide_height = Emu(T.SLIDE_H_EMU)
        self.slides = []
        self.chapter = ""
        self.markers = {}     # figure id -> footnote marker
        self.used_figs = []   # in order of first use
        self._blank = self.prs.slide_layouts[6]

    # -- figures --------------------------------------------------------------------------
    def render(self, text, rec):
        def sub(m):
            f = FG.fig(m.group(1))
            if f.id not in self.used_figs:
                self.used_figs.append(f.id)
            rec.figs.append(f.id)
            rec.fig_tokens.extend(f.tokens())
            out = f.display
            if f.marked:
                self.markers.setdefault(f.id, MARKER)
                out += MARKER
            return out
        return FIG_RX.sub(sub, text)

    # -- slide plumbing -------------------------------------------------------------------
    def _new(self, kind, title="", needs_facts=False, facts=(), notes=""):
        sl = self.prs.slides.add_slide(self._blank)
        rec = L.SlideRec(kind=kind, chapter=self.chapter, title=title, needs_facts=needs_facts, facts=list(facts))
        rec.notes = notes
        ctx = Slide(self, sl, rec)
        self.slides.append(ctx)
        return ctx

    def _frame(self, title, kind="C", facts=(), notes="", footnote_figs=True):
        s = self._new(kind, title=title, needs_facts=True, facts=facts, notes=notes)
        n = len(self.slides)
        s.box(0, 0, T.SLIDE_W_IN, 0.12, self.colour, name="Top band")
        s.text(T.MARGIN, 0.28, 9, 0.3, self.chapter.upper(), size=12, color=self.colour, bold=True, name="Kicker")
        s.text(T.MARGIN, 0.58, 11.2, 1.05, title, size=T.PT_TITLE, bold=True, name="Title", anchor="t", space_after=0)
        s.picture(os.path.join(ASSETS, "mark-on-light.png"), 12.05, 0.32, w=0.68, alt="Drishti mark", name="Mark")
        s.line(T.MARGIN, 7.02, T.SLIDE_W_IN - T.MARGIN, 7.02, name="Footer rule")
        note = self.meta.get("footer_note")
        s.text(T.MARGIN, 7.05, 7.5, 0.3, f"{self.meta['title']}  |  {self.chapter}" + (f"  |  {note}" if note else ""), size=10, color=T.GREY, name="Footer deck", footer=True)
        s.text(8.2, 7.05, 0.9, 0.3, str(n), size=10, color=T.GREY, align="c", name="Footer page", footer=True)
        s.text(9.2, 7.05, 3.53, 0.3, T.COPYRIGHT_LINE, size=10, color=T.GREY, align="r", name="Footer copyright", footer=True)
        return s

    def content(self, title, facts, notes=""):
        """A bare content slide; the caller draws in the area x 0.6..12.73, y 1.75..6.5."""
        return self._frame(title, "C", facts, notes)

    # -- the fixed forms ------------------------------------------------------------------
    def title(self, title, subtitle, facts=(), tagline="", pill=None):
        s = self._new("T", title=title, notes="", facts=facts)
        s.box(0, 0, T.SLIDE_W_IN, T.SLIDE_H_IN, self.colour, name="Title background")
        s.picture(os.path.join(ASSETS, "lockup-on-dark.png"), 0.7, 0.55, w=5.0, alt="Drishti logo: any data, any domain, one grammar", name="Logo")
        s.text(0.7, 2.7, 11.5, 1.6, title, size=40, color=T.WHITE, bold=True, name="Title", space_after=0)
        s.text(0.7, 4.35, 11.5, 0.9, subtitle, size=22, color=T.WHITE, name="Subtitle")
        if tagline:
            s.text(0.7, 5.3, 11.5, 0.5, tagline, size=18, color=tint(self.colour, 0.75), name="Tagline")
        if pill:
            s.pill(pill, 0.7, 6.1)
        s.text(0.7, 6.85, 11.9, 0.35, f"{self.meta['audience_line']}  |  {self.meta['date_text']}  |  {T.COPYRIGHT_LINE}", size=12,
               color=tint(self.colour, 0.75), name="Title footer", footer=True)
        return s

    def summary(self, pairs, facts, notes=""):
        """Executive summary: (question, answer[, pill]) rows."""
        self.chapter = "Summary"
        s = self._frame("Executive summary", "S", facts, notes)
        y, rowh = 1.65, 1.0
        for i, row in enumerate(pairs):
            q, a = row[0], row[1]
            pill = row[2] if len(row) > 2 else None
            yy = y + i * rowh
            s.box(T.MARGIN, yy, 2.5, rowh - 0.1, self.colour, name="Question box", rounded=True)
            s.text(T.MARGIN + 0.1, yy, 2.3, rowh - 0.1, q, size=16, color=T.WHITE, bold=True, anchor="m", name="Question")
            s.text(3.3, yy, 9.4 - (1.35 if pill else 0), rowh - 0.1, a, size=16, anchor="m", name="Answer")
            if pill:
                s.pill(pill, 11.4, yy + 0.33)
        return s

    def chapter_opener(self, number, name, notes=""):
        self.chapter = name
        s = self._new("O", notes=notes)
        s.rec.chapter = name
        bg = s.box(0, 0, T.SLIDE_W_IN, T.SLIDE_H_IN, self.colour, name="Chapter background")
        wm = s.text(5.2, 0.0, 8.0, 7.5, number, size=420, color=T.lighten(self.colour, 0.20), bold=True, align="r", anchor="m",
                    name="Chapter watermark", space_after=0, margin=0.0)
        s.rec.shapes[-1].overflow = False
        s.text(0.8, 0.0, 6.5, 7.5, name, size=40, color=T.WHITE, bold=True, anchor="m", name="Chapter name", space_after=0)
        s.rec.shapes[-1].overflow = False
        # the three recorded shapes are exactly background, watermark, name; keep text as the opener rule expects
        s.rec.shapes[0].text = ""
        return s

    def bullets(self, title, items, facts, notes=""):
        s = self._frame(title, "C", facts, notes)
        s.text(T.MARGIN, 1.85, 12.1, 4.7, items, size=T.PT_BODY, bullet=True, space_after=10, count_bullets=True, name="Bullets")
        return s

    def two_col(self, title, left, right, facts, notes="", split=0.5):
        """left/right = (heading, [items])."""
        s = self._frame(title, "C", facts, notes)
        total = 12.13
        gap = 0.4
        lw = (total - gap) * split
        rw = total - gap - lw
        for (head, items), x, w in ((left, T.MARGIN, lw), (right, T.MARGIN + lw + gap, rw)):
            s.box(x, 1.8, w, 0.06, self.colour, name="Column rule")
            s.text(x, 1.9, w, 0.45, head, size=20, bold=True, color=self.colour, name="Column heading")
            s.text(x, 2.45, w, 4.1, items, size=20, bullet=True, space_after=8, count_bullets=True, name="Column bullets")
        return s

    def cards(self, title, cards, facts, notes="", cols=3, card_h=2.25, gap=0.25, size=T.PT_BODY_MIN):
        """cards = [(heading, text)]; counted as bullets."""
        s = self._frame(title, "C", facts, notes)
        cw = (12.13 - gap * (cols - 1)) / cols
        for i, (head, txt) in enumerate(cards):
            r, c = divmod(i, cols)
            x, y = T.MARGIN + c * (cw + gap), 1.85 + r * (card_h + gap)
            s.box(x, y, cw, card_h, tint(self.colour, 0.93), name="Card", rounded=True)
            s.box(x, y, 0.08, card_h, self.colour, name="Card edge")
            s.text(x + 0.2, y + 0.1, cw - 0.3, 0.45, head, size=18, bold=True, color=self.colour, name="Card heading")
            s.text(x + 0.2, y + 0.58, cw - 0.3, card_h - 0.65, txt, size=size, name="Card text")
            s.rec.bullets += 1
        return s

    def flow(self, title, boxes, facts, notes="", note=None, box_h=2.3, y=2.0):
        """boxes = [(heading, text)] drawn left to right with arrows."""
        s = self._frame(title, "C", facts, notes)
        n = len(boxes)
        aw, gap = 0.45, 0.12
        bw = (12.13 - (n - 1) * (aw + 2 * gap)) / n
        for i, (head, txt) in enumerate(boxes):
            x = T.MARGIN + i * (bw + aw + 2 * gap)
            s.box(x, y, bw, box_h, tint(self.colour, 0.92), name="Flow box", rounded=True, line=self.colour)
            s.text(x + 0.1, y + 0.1, bw - 0.2, 0.5, head, size=20, bold=True, color=self.colour, name="Flow heading", align="c")
            s.text(x + 0.12, y + 0.7, bw - 0.24, box_h - 0.8, txt, size=18, name="Flow text", align="c")
            if i < n - 1:
                s.arrow(x + bw + gap, y + box_h / 2 - 0.2, aw, 0.4)
        if note:
            s.text(T.MARGIN, y + box_h + 0.35, 12.1, 1.9, note, size=20, bullet=True, space_after=8, count_bullets=True, name="Flow notes")
        return s

    def tiles(self, title, tiles, facts, notes="", cols=4, caption=None, tile_h=1.6):
        """tiles = [(label, value text with {fig:..})]."""
        s = self._frame(title, "C", facts, notes)
        gap = 0.25
        tw = (12.13 - gap * (cols - 1)) / cols
        for i, (label, value) in enumerate(tiles):
            r, c = divmod(i, cols)
            x, y = T.MARGIN + c * (tw + gap), 1.85 + r * (tile_h + gap)
            s.box(x, y, tw, tile_h, tint(self.colour, 0.93), name="Tile", rounded=True)
            s.text(x + 0.12, y + 0.12, tw - 0.24, 0.65, value, size=26, bold=True, color=self.colour, font=T.FONT_CODE, name="Tile value", anchor="m")
            s.text(x + 0.12, y + 0.8, tw - 0.24, tile_h - 0.85, label, size=14, color=T.GREY, name="Tile label")
        if caption:
            rows = -(-len(tiles) // cols)
            s.text(T.MARGIN, 1.85 + rows * (tile_h + gap) + 0.05, 12.1, 1.2, caption, size=T.PT_BODY, name="Caption", space_after=4)
        return s

    def image_side(self, title, path, alt, caption, side, facts, notes="", img_w=7.3, side_size=T.PT_BODY):
        """Picture on the left with a caption; text on the right (list of paragraphs, bullets)."""
        from PIL import Image
        s = self._frame(title, "C", facts, notes)
        with Image.open(path) as im:
            ratio = im.height / im.width
        h = img_w * ratio
        if h > 4.3:
            img_w, h = 4.3 / ratio, 4.3
        s.picture(path, T.MARGIN, 1.85, w=img_w, alt=alt, name="Screenshot")
        s.box(T.MARGIN, 1.85, img_w, h, None, name="Screenshot frame", line=T.RULE)
        s.text(T.MARGIN, 1.85 + h + 0.08, img_w, 0.6, caption, size=12, color=T.GREY, name="Caption")
        x = T.MARGIN + img_w + 0.4
        s.text(x, 1.85, 12.73 - x, 4.7, side, size=side_size, bullet=True, space_after=8, count_bullets=True, name="Side text")
        return s

    def rows_list(self, s, x, y, w, rows, row_h, name_w=1.75, size=12):
        """Rows of (name, description[, pill]) with rules between; used for product lists."""
        for i, row in enumerate(rows):
            nm, desc = row[0], row[1]
            pill = row[2] if len(row) > 2 else None
            yy = y + i * row_h
            s.line(x, yy, x + w, yy, name="Row rule")
            s.text(x, yy + 0.02, name_w, row_h - 0.02, nm, size=size, bold=True, color=self.colour, name="Row name", space_after=0)
            dw = w - name_w - (1.35 if pill else 0)
            s.text(x + name_w, yy + 0.02, dw, row_h - 0.02, desc, size=size, name="Row text", space_after=0)
            if pill:
                s.pill(pill, x + w - 1.3, yy + 0.08)

    def derivation_related(self, rows, docs, decks, facts, notes=""):
        """Appendix slide: derivation rows (left) and related documents (right). Last slide of the deck."""
        s = self._frame("How the numbers were derived, and related documents", "DR", facts, notes)
        s.text(T.MARGIN, 1.75, 6.9, 0.35, "How the numbers were derived", size=16, bold=True, color=self.colour, name="Left heading")
        hdr = ["Figure", "How", "Inputs and source"]
        body = [[r[0], r[1], f"{r[2]}. Source: {r[3]}."] for r in rows]
        s.table(T.MARGIN, 2.15, 6.9, hdr, body, [1.5, 2.6, 2.8], size=12, max_h=4.3)
        x = 7.9
        s.text(x, 1.75, 4.8, 0.35, "Related documents", size=16, bold=True, color=self.colour, name="Right heading")
        s.text(x, 2.15, 4.8, 1.6, docs, size=12, bullet=True, space_after=3, name="Documents")
        s.text(x, 3.9, 4.8, 0.3, "The other decks", size=12, bold=True, color=self.colour, name="Decks heading")
        s.text(x, 4.2, 4.8, 2.3, decks, size=12, bullet=True, space_after=2, name="Decks")
        return s

    def code(self, title, code_text, facts, notes="", side=None, code_w=7.2, size=16):
        """A code or formula block (Courier New) on a light panel, with optional bullets beside it."""
        s = self._frame(title, "C", facts, notes)
        w = code_w if side else 12.13
        ph = min(4.6, len(code_text.split("\n")) * size * 1.5 / 72 + 0.5)
        s.box(T.MARGIN, 1.85, w, ph, tint(self.colour, 0.95), name="Code panel", rounded=True, line=T.RULE)
        s.text(T.MARGIN + 0.15, 1.95, w - 0.3, 4.4, code_text.split("\n"), size=size, font=T.FONT_CODE, space_after=2, name="Code")
        if side:
            x = T.MARGIN + w + 0.35
            s.text(x, 1.85, 12.73 - x, 4.7, side, size=T.PT_BODY_MIN, bullet=True, space_after=8, count_bullets=True, name="Side text")
        return s

    def table_slide(self, title, header, rows, col_w, facts, notes="", size=T.PT_TABLE + 2, below=None):
        s = self._frame(title, "C", facts, notes)
        s.table(T.MARGIN, 1.85, sum(col_w), header, rows, col_w, size=size, max_h=4.6)
        if below:
            s.text(T.MARGIN, 6.0, 12.1, 0.6, below, size=T.PT_BODY_MIN, name="Table note")
        return s

    def derivation(self, extra_rows=(), facts=(), notes=""):
        """'How the numbers were derived': one row per derived or estimated figure used so far, plus extra rows."""
        s = self._frame("How the numbers were derived", "D", facts, notes)
        groups = {}
        for fid in list(self.used_figs):
            f = FG.FIGURES[fid]
            if f.marked and f.how:
                g = groups.setdefault(f.how[0], {"figs": [], "how": f.how})
                g["figs"].append(fid)
                if f.how[1]:
                    g["how"] = f.how
        rows = [[name + " " + " ".join("{fig:%s}" % i for i in g["figs"]), g["how"][1], g["how"][2], g["how"][3]] for name, g in groups.items()]
        rows += [list(r) for r in extra_rows]
        s.table(T.MARGIN, 1.8, 12.13, ["Figure", "Formula", "Inputs", "Source"], rows, [2.6, 5.4, 2.4, 1.73], size=10, max_h=4.75)
        return s

    def related(self, items, facts=(), notes=""):
        s = self._frame("Related documents", "R", facts, notes)
        s.text(T.MARGIN, 1.85, 12.1, 4.7, items, size=T.PT_BODY, bullet=True, space_after=6, name="Documents")
        return s

    # -- finish ---------------------------------------------------------------------------
    def footnotes(self, s):
        """Add the footnote line for the derived figures the slide shows (10 pt, above the footer)."""
        marks = [(self.markers[i], i) for i in dict.fromkeys(s.rec.figs) if i in self.markers]
        if marks:
            kinds = MARKER + "  derived or estimated; the appendix shows how"
            s.text(T.MARGIN, 6.62, 12.1, 0.3, kinds, size=T.PT_FOOTNOTE, color=T.GREY, name="Footnote", footer=True)

    def finalize(self):
        for s in self.slides:
            if s.rec.kind in ("C", "S", "DR", "R", "D"):
                self.footnotes(s)
            tail = []
            if s.rec.figs:
                tail.append("Figures: " + ", ".join(dict.fromkeys(s.rec.figs)))
            if s.rec.facts:
                tail.append("Facts: " + ", ".join(s.rec.facts))
            notes = s.rec.notes.strip()
            if tail:
                notes = (notes + "\n\n" if notes else "") + "\n".join(tail)
            s.rec.notes = notes
            if notes:
                s.s.notes_slide.notes_text_frame.text = notes

    def records(self):
        return [s.rec for s in self.slides]

    def save(self, path):
        self.finalize()
        cp = self.prs.core_properties
        d = datetime.datetime.fromisoformat(self.meta["date"])
        cp.title = self.meta["title"]
        cp.subject = self.meta["subject"]
        cp.author = T.AUTHOR
        cp.last_modified_by = T.AUTHOR
        cp.keywords = self.meta["keywords"]
        cp.comments = ""
        cp.category = ""
        cp.created = d
        cp.modified = d
        cp.revision = 1
        self.prs.save(path)
