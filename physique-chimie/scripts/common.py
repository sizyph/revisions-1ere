#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Common helpers — styles, layout primitives, page templates.
Shared across gen_part1/2/3.py.
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                 Table, TableStyle, HRFlowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

# ── DejaVu Sans registration (Unicode-complete font) ────────────────────────
# Searched in standard locations; user-installed fonts take precedence.
_FONT_CANDIDATES = [
    os.path.expanduser('~/Library/Fonts'),         # macOS user fonts
    '/Library/Fonts',                              # macOS system fonts
    '/usr/share/fonts/truetype/dejavu',            # Debian/Ubuntu
    '/usr/share/fonts/dejavu',                     # Fedora
    '/usr/local/share/fonts',                      # other Linux
]
def _find_font(name):
    for d in _FONT_CANDIDATES:
        p = os.path.join(d, name)
        if os.path.isfile(p):
            return p
    raise FileNotFoundError(
        f"{name} not found in {_FONT_CANDIDATES}. "
        f"Install via `brew install --cask font-dejavu` (macOS) or `apt install fonts-dejavu` (Debian)."
    )

pdfmetrics.registerFont(TTFont('DejaVuSans',             _find_font('DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('DejaVuSans-Bold',        _find_font('DejaVuSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont('DejaVuSans-Oblique',     _find_font('DejaVuSans-Oblique.ttf')))
pdfmetrics.registerFont(TTFont('DejaVuSans-BoldOblique', _find_font('DejaVuSans-BoldOblique.ttf')))
registerFontFamily('DejaVuSans',
    normal='DejaVuSans', bold='DejaVuSans-Bold',
    italic='DejaVuSans-Oblique', boldItalic='DejaVuSans-BoldOblique')

# ── Colors ───────────────────────────────────────────────────────────────────
DARK_BLUE  = HexColor('#1a1a6e')
MID_BLUE   = HexColor('#3949ab')
LBLUE_BG   = HexColor('#e8eaf6')
LBLUE_BRD  = HexColor('#7986cb')
YELLOW_BG  = HexColor('#fffde7')
YELLOW_BRD = HexColor('#f9a825')
RED_BG     = HexColor('#fff3f3')
RED_BRD    = HexColor('#ef9a9a')
GREEN_BG   = HexColor('#f1f8e9')
GREEN_BRD  = HexColor('#81c784')
DARK_RED   = HexColor('#b71c1c')
DARK_GREEN = HexColor('#1b5e20')
DARK_NAVY  = HexColor('#0d47a1')

# ── Output directory: one level up from /scripts (= repo root) ──────────────
OUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = A4
M = 1.8 * cm
CW = W - 2 * M

# ── Styles ───────────────────────────────────────────────────────────────────
_SS = getSampleStyleSheet()
def _sty(name, base='Normal', **kw):
    return ParagraphStyle(name, parent=_SS[base], **kw)

S = {
    'normal':   _sty('n',  fontName='DejaVuSans', fontSize=10, leading=15),
    'small':    _sty('sm', fontName='DejaVuSans', fontSize=8.5, leading=12),
    'bold':     _sty('b',  fontName='DejaVuSans-Bold', fontSize=10, leading=15),
    'white':    _sty('w',  fontName='DejaVuSans-Bold', fontSize=12, leading=15, textColor=white),
    'white_sm': _sty('ws', fontName='DejaVuSans-Bold', fontSize=10, leading=13, textColor=white),
    'ch_title': _sty('ct', fontName='DejaVuSans-Bold', fontSize=22, leading=26,
                     textColor=DARK_BLUE, alignment=TA_CENTER, spaceAfter=4),
    'ch_sub':   _sty('cs', fontName='DejaVuSans', fontSize=11, leading=14,
                     textColor=MID_BLUE, alignment=TA_CENTER, spaceAfter=16),
    'ch_num':   _sty('cn2',fontName='DejaVuSans-Bold', fontSize=28, leading=32,
                     textColor=LBLUE_BRD, alignment=TA_CENTER),
    'def_body': _sty('db', fontName='DejaVuSans', fontSize=10, leading=15, leftIndent=8),
    'math':     _sty('m',  fontName='DejaVuSans', fontSize=10, leading=16, leftIndent=24),
    'ans':      _sty('an', fontName='DejaVuSans', fontSize=9, leading=13,
                     textColor=HexColor('#555555'), leftIndent=12),
    'ex_hdr':   _sty('eh', fontName='DejaVuSans-Bold', fontSize=10, leading=14,
                     textColor=DARK_GREEN),
    'ch_hdr':   _sty('chh',fontName='DejaVuSans-Bold', fontSize=10, leading=14,
                     textColor=DARK_RED),
    'q_hdr':    _sty('qh', fontName='DejaVuSans-Bold', fontSize=10, leading=14,
                     textColor=DARK_NAVY),
}

# ── Layout primitives ────────────────────────────────────────────────────────
def sp(h=6):
    return Spacer(1, h)

def hr():
    return HRFlowable(width='100%', thickness=0.5, color=DARK_BLUE, spaceAfter=4, spaceBefore=4)

def P(text, sty='normal'):
    return Paragraph(text, S[sty])

def bul(text, ind=0):
    s = _sty(f'bl{ind}', fontName='DejaVuSans', fontSize=10, leading=15,
              leftIndent=14+ind*14, firstLineIndent=-10)
    return Paragraph(f'&#x2022; {text}', s)

def section_hdr(text, color=DARK_BLUE):
    t = Table([[Paragraph(text, S['white'])]], colWidths=[CW])
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,-1), color),
        ('TOPPADDING',    (0,0), (-1,-1), 9),
        ('BOTTOMPADDING', (0,0), (-1,-1), 9),
        ('LEFTPADDING',   (0,0), (-1,-1), 14),
    ]))
    return t

def tbox(items, bg=YELLOW_BG, brd=YELLOW_BRD, title=None, title_bg=None):
    rows = []
    if title:
        tb = title_bg or HexColor('#e8eaf6')
        rows.append(([Paragraph(f'<b>{title}</b>', S['def_body'])], tb))
    for item in items:
        if isinstance(item, str):
            rows.append(([Paragraph(item, S['def_body'])], bg))
        elif isinstance(item, tuple):
            txt, stk = item
            rows.append(([Paragraph(txt, S[stk])], bg))
        else:
            rows.append(([item], bg))
    data   = [[r[0][0]] for r in rows]
    colors = [r[1] for r in rows]
    t = Table(data, colWidths=[CW - 0.5*cm])
    cmds = [
        ('BOX',           (0,0), (-1,-1), 1,   brd),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING',   (0,0), (-1,-1), 10),
        ('RIGHTPADDING',  (0,0), (-1,-1), 8),
    ]
    for i, c in enumerate(colors):
        cmds.append(('BACKGROUND', (0,i), (-1,i), c))
    if title and len(rows) > 1:
        cmds.append(('LINEBELOW', (0,0), (-1,0), 0.5, brd))
    t.setStyle(TableStyle(cmds))
    return t

def ans_box(text):
    t = Table([[Paragraph(f'<i>Réponse :</i> {text}', S['ans'])]], colWidths=[CW - 1.0*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,-1), HexColor('#f5f5f5')),
        ('BOX',           (0,0), (-1,-1), 0.5, HexColor('#cccccc')),
        ('TOPPADDING',    (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING',   (0,0), (-1,-1), 10),
    ]))
    return t

def make_doc(fname, ch_num, ch_title):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, fname)
    hdr_text = f'1re Spé Physique-Chimie — CH{ch_num:02d} · {ch_title}'

    def _draw(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(DARK_BLUE)
        canvas.rect(M, H - M - 0.55*cm, W - 2*M, 0.55*cm, fill=1, stroke=0)
        canvas.setFillColor(white)
        canvas.setFont('DejaVuSans-Bold', 8.5)
        canvas.drawString(M + 5, H - M - 0.38*cm, hdr_text)
        canvas.setFillColor(DARK_BLUE)
        canvas.setFont('DejaVuSans', 8)
        canvas.drawRightString(W - M, 0.6*cm, str(doc.page))
        canvas.drawString(M, 0.6*cm, 'Cours particulier · Préparation Maths Sup')
        canvas.restoreState()

    return SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=M, rightMargin=M,
        topMargin=M + 0.8*cm, bottomMargin=M + 0.4*cm,
        onFirstPage=_draw, onLaterPages=_draw,
    )

def render_chapter(filename, ch_num, ch_title, builder):
    """Build and write one chapter PDF."""
    print(f'Generating {filename}...', end=' ', flush=True)
    doc = make_doc(filename, ch_num, ch_title)
    doc.build(builder())
    print('OK')
