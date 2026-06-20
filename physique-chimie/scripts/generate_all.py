#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Orchestrator: regenerate all 10 PDFs."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gen_part1 import build_ch01, build_ch02, build_ch03
from gen_part2 import build_ch04, build_ch05, build_ch06, build_ch07
from gen_part3 import build_ch08, build_ch09, build_ch10
from common import render_chapter

CHAPTERS = [
    ('CH01_Composition_Systeme_Chimique.pdf', 1, 'Composition Chimique',         build_ch01),
    ('CH02_Modelisation_Microscopique.pdf',   2, 'Modélisation Microscopique',   build_ch02),
    ('CH03_Transformations_Chimiques.pdf',    3, 'Transformations Chimiques',    build_ch03),
    ('CH04_Synthese_Organique.pdf',           4, 'Synthèse Organique',           build_ch04),
    ('CH05_Fluides_Statique.pdf',             5, 'Fluides Statique',             build_ch05),
    ('CH06_Mouvement_Newton.pdf',             6, 'Mouvement et Newton',          build_ch06),
    ('CH07_Energie_Mecanique.pdf',            7, 'Énergie Mécanique',            build_ch07),
    ('CH08_Energie_Electrique.pdf',           8, 'Énergie Électrique',           build_ch08),
    ('CH09_Ondes_Mecaniques.pdf',             9, 'Ondes Mécaniques',             build_ch09),
    ('CH10_Optique_Lumiere.pdf',             10, 'Optique et Lumière',           build_ch10),
]

if __name__ == '__main__':
    for fname, num, title, builder in CHAPTERS:
        render_chapter(fname, num, title, builder)
    print(f'\n✓ {len(CHAPTERS)} chapitres générés.')
