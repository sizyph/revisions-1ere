#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Orchestrator: regenerate all histoire-géo PDFs."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gen_part1 import build_ch01, build_ch02, build_ch03
from gen_part2 import build_ch04, build_ch05, build_ch06
from gen_part3 import build_ch07, build_ch08, build_ch09, build_ch10
from common import render_chapter

CHAPTERS = [
    ('CH01_Histoire_Revolution_Empire.pdf',          1, 'Révolution & Empire',      build_ch01),
    ('CH02_Histoire_Restauration_Revolutions.pdf',   2, 'Restauration 1814-1848',   build_ch02),
    ('CH03_Histoire_Second_Empire.pdf',              3, 'Second Empire 1848-1871',  build_ch03),
    ('CH04_Histoire_Troisieme_Republique.pdf',       4, 'IIIe République',          build_ch04),
    ('CH05_Histoire_Premiere_Guerre_Mondiale.pdf',   5, 'Première Guerre mondiale', build_ch05),
    ('CH06_Geo_Metropolisation.pdf',                 6, 'Métropolisation',          build_ch06),
    ('CH07_Geo_Espaces_Productifs.pdf',              7, 'Espaces productifs',       build_ch07),
    ('CH08_Geo_Espaces_Ruraux.pdf',                  8, 'Espaces ruraux',           build_ch08),
    ('CH09_Geo_La_Chine.pdf',                        9, 'La Chine',                 build_ch09),
    ('CH10_Methodologie_Reperes.pdf',               10, 'Méthodologie',             build_ch10),
]

if __name__ == '__main__':
    for fname, num, title, builder in CHAPTERS:
        render_chapter(fname, num, title, builder)
    print(f'\n✓ {len(CHAPTERS)} chapitres histoire-géo générés.')
