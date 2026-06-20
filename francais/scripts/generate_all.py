#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Orchestrator: regenerate all français PDFs."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gen_part1 import build_ch01, build_ch02, build_ch03
from gen_part2 import build_ch04, build_ch05
from gen_part3 import build_ch06, build_ch07, build_ch08
from common import render_chapter

CHAPTERS = [
    ('CH01_Methode_Commentaire.pdf',   1, 'Le commentaire',      build_ch01),
    ('CH02_Methode_Dissertation.pdf',  2, 'La dissertation',     build_ch02),
    ('CH03_Methode_Oral.pdf',          3, 'L\'oral (EAF)',       build_ch03),
    ('CH04_Outils_Analyse.pdf',        4, 'Outils d\'analyse',   build_ch04),
    ('CH05_Poesie.pdf',                5, 'La poésie',           build_ch05),
    ('CH06_Litterature_Idees.pdf',     6, 'Littérature d\'idées', build_ch06),
    ('CH07_Theatre.pdf',               7, 'Le théâtre',          build_ch07),
    ('CH08_Roman.pdf',                 8, 'Le roman',            build_ch08),
]

if __name__ == '__main__':
    for fname, num, title, builder in CHAPTERS:
        render_chapter(fname, num, title, builder)
    print(f'\n✓ {len(CHAPTERS)} chapitres français générés.')
