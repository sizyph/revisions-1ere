#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH01 — Composition d'un système chimique, CH02 — Modélisation microscopique, CH03 — Transformations chimiques."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from reportlab.platypus import KeepTogether


def build_ch01():
    s = []
    s += [P('CH 01', 'ch_num'), P('Composition d\'un système chimique', 'ch_title'),
          P('Quantité de matière · Concentrations · Dilution · Beer-Lambert', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Un <b>système chimique</b> est l'ensemble des espèces présentes et de leurs quantités. Il évolue par <b>transformation chimique</b>.", 'def_body'),
        ("Les <b>espèces chimiques</b> sont caractérisées par leur formule (atomes, molécules, ions).", 'def_body'),
        ("On les caractérise par : leur quantité de matière n (mol), leur masse m (g), leur volume V (L), leur concentration C (mol/L).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Système chimique')); s.append(sp(7))

    s.append(tbox([
        ("La <b>mole</b> est la quantité de matière d'un système contenant N<sub>A</sub> entités élémentaires.", 'def_body'),
        ("Constante d'Avogadro : N<sub>A</sub> = 6,022 × 10<super>23</super> mol<super>−1</super>.", 'math'),
        ("Quantité de matière :  n = N / N<sub>A</sub>  (N = nombre d'entités).", 'math'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Mole et constante d\'Avogadro')); s.append(sp(7))

    s.append(tbox([
        ("La <b>masse molaire</b> M (g·mol<super>−1</super>) est la masse d'une mole d'une espèce.", 'def_body'),
        ("Pour un atome : M = masse molaire atomique (table périodique).", 'def_body'),
        ("Pour une molécule : M(molécule) = Σ M(atomes constituants).", 'def_body'),
        ("Relation fondamentale :  <b>m = n · M</b>   ⟺   n = m / M.", 'math'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Masse molaire')); s.append(sp(7))

    s.append(tbox([
        ("Pour un gaz parfait : <b>volume molaire</b> V<sub>m</sub> = V/n, dépend de T et P.", 'def_body'),
        ("Conditions standard (25 °C, 1 bar) :  V<sub>m</sub> ≈ 24,0 L·mol<super>−1</super>.", 'math'),
        ("CNTP (0 °C, 1 atm) :  V<sub>m</sub> ≈ 22,4 L·mol<super>−1</super>.", 'math'),
        ("Loi des gaz parfaits :  <b>P·V = n·R·T</b>  avec R = 8,314 J·K<super>−1</super>·mol<super>−1</super>, T en kelvins.", 'math'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Volume molaire et gaz parfaits')); s.append(sp(7))

    s.append(tbox([
        ("<b>Concentration en masse</b> :  C<sub>m</sub> = m<sub>soluté</sub> / V<sub>solution</sub>  (g·L<super>−1</super>).", 'math'),
        ("<b>Concentration molaire (en quantité de matière)</b> :  C = n<sub>soluté</sub> / V<sub>solution</sub>  (mol·L<super>−1</super>).", 'math'),
        ("Lien : C<sub>m</sub> = C · M.", 'def_body'),
        ("<b>Loi de la dilution</b> :  C<sub>1</sub>·V<sub>1</sub> = C<sub>2</sub>·V<sub>2</sub>   (quantité de matière conservée).", 'math'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Concentrations et dilution')); s.append(sp(7))

    s.append(tbox([
        ("Spectroscopie UV-visible : une espèce colorée absorbe certaines longueurs d'onde.", 'def_body'),
        ("<b>Absorbance</b> A : grandeur sans unité, mesurée au spectrophotomètre.", 'def_body'),
        ("<b>Loi de Beer-Lambert</b> :  A = ε · ℓ · C", 'math'),
        ("où ε (L·mol<super>−1</super>·cm<super>−1</super>) coefficient d'absorption molaire, ℓ (cm) largeur de la cuve, C (mol/L).", 'def_body'),
        ("Conditions de validité : solution diluée, monochromatique, espèce unique absorbant à λ.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Loi de Beer-Lambert')); s.append(sp(7))

    s.append(tbox([
        ("<b>Dosage par étalonnage</b> : on trace une <i>droite d'étalonnage</i> A = f(C) à partir de solutions étalons.", 'def_body'),
        ("Pour une solution inconnue, on mesure A puis on lit C sur la droite.", 'def_body'),
        ("La pente de la droite vaut ε·ℓ.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Méthode — Dosage spectrophotométrique')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Combien d'entités contient 1 mol de molécules ?",
         "N<sub>A</sub> = 6,02 × 10<super>23</super> entités."),
        ('Q2', "Une solution de glucose (M = 180 g/mol) a C = 0,1 mol/L. Que vaut C<sub>m</sub> ?",
         "C<sub>m</sub> = C · M = 0,1 × 180 = 18 g/L."),
        ('Q3', "Vrai ou faux ? Beer-Lambert reste valable pour toute concentration.",
         "FAUX. Valide uniquement pour les solutions <b>diluées</b> (linéarité A(C))."),
        ('Q4', "On dilue 10 mL d'une solution à 0,5 mol/L pour obtenir 100 mL. Quelle est la nouvelle concentration ?",
         "C·V conservé : C' = 0,5 × 10 / 100 = 0,05 mol/L."),
        ('Q5', "Combien de moles dans 4,4 g de CO<sub>2</sub> (M = 44 g/mol) ?",
         "n = m/M = 4,4/44 = 0,1 mol."),
        ('Q6', "Volume de 0,5 mol de gaz parfait à 25 °C, 1 bar ?",
         "V = n·V<sub>m</sub> = 0,5 × 24,0 = 12 L."),
        ('Q7', "Vrai ou faux ? Si on double V de solvant à n constant, la concentration double.",
         "FAUX. C = n/V donc C est DIVISÉE par 2."),
        ('Q8', "L'unité de C en SI ?",
         "mol·L<super>−1</super> (mol/L). En SI strict, mol/m<super>3</super>, mais en pratique : mol/L."),
        ('Q9', "L'absorbance a-t-elle une unité ?",
         "Non, A est sans unité (rapport logarithmique)."),
        ('Q10', "À quoi sert la droite d'étalonnage A = f(C) ?",
         "Déterminer la concentration d'une solution inconnue à partir de sa mesure d'absorbance."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Quantité de matière dans un solide',
         "Calculer la quantité de matière dans 2,5 g de NaCl. M(NaCl) = 58,5 g/mol.",
         ["n = m/M = 2,5 / 58,5 ≈ <b>0,043 mol</b>.",
          "Soit N = n·N<sub>A</sub> ≈ 2,6 × 10<super>22</super> ions Na<super>+</super> et autant de Cl<super>−</super>."]),
        ('Exo 2', 'Préparation d\'une solution',
         "Préparer 250 mL d'une solution de NaCl à 0,2 mol/L. Quelle masse peser ?",
         ["n = C · V = 0,2 × 0,250 = 0,05 mol.",
          "m = n · M = 0,05 × 58,5 = <b>2,93 g</b>.",
          "Dissoudre dans une fiole jaugée de 250 mL, compléter à l'eau."]),
        ('Exo 3', 'Dilution',
         "On dispose d'une solution mère à 1,5 mol/L. Quel volume prélever pour obtenir 100 mL à 0,3 mol/L ?",
         ["C<sub>1</sub>V<sub>1</sub> = C<sub>2</sub>V<sub>2</sub> ⟹ V<sub>1</sub> = (0,3 × 100)/1,5 = <b>20 mL</b>.",
          "Méthode : pipeter 20 mL de solution mère, transférer dans fiole de 100 mL, compléter à l'eau."]),
        ('Exo 4', 'Loi des gaz parfaits',
         "Quel volume occupent 2,0 mol de gaz à 27 °C sous 2,0 bars ?",
         ["T = 300 K, P = 2,0·10<super>5</super> Pa.",
          "V = nRT/P = (2,0 × 8,314 × 300) / 2,0·10<super>5</super> = <b>0,025 m³ = 25 L</b>."]),
        ('Exo 5', 'Beer-Lambert direct',
         "Solution de KMnO<sub>4</sub>, ℓ = 1 cm, ε = 2300 L·mol<super>−1</super>·cm<super>−1</super>. A mesurée = 0,46. Calculer C.",
         ["C = A / (ε · ℓ) = 0,46 / (2300 × 1) = <b>2,0 × 10<super>−4</super> mol/L</b>."]),
        ('Exo 6', 'Droite d\'étalonnage',
         "On trace A = f(C) sur 4 étalons. La pente vaut 1,8 × 10<super>4</super> L/mol. Quelle est l'absorbance d'une solution à 5 × 10<super>−5</super> mol/L ?",
         ["Pente = ε · ℓ. A = pente · C = 1,8·10<super>4</super> × 5·10<super>−5</super> = <b>0,90</b>."]),
        ('Exo 7', 'Concentration massique vs molaire',
         "Une solution contient 0,9 g de NaCl dans 100 mL (sérum physiologique). Calculer C<sub>m</sub> et C.",
         ["C<sub>m</sub> = 0,9 / 0,100 = <b>9 g/L</b>.",
          "n = 0,9 / 58,5 ≈ 0,0154 mol. C = 0,0154 / 0,100 ≈ <b>0,15 mol/L</b>."]),
        ('Exo 8', 'Mélange',
         "On mélange 50 mL de NaCl à 0,2 mol/L avec 150 mL de NaCl à 0,4 mol/L. Concentration finale ?",
         ["n<sub>1</sub> = 0,2 × 0,050 = 0,010 mol.  n<sub>2</sub> = 0,4 × 0,150 = 0,060 mol.",
          "n<sub>total</sub> = 0,070 mol. V<sub>total</sub> = 200 mL = 0,200 L.",
          "C = 0,070 / 0,200 = <b>0,35 mol/L</b>."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Beer-Lambert et mélange',
         "Une solution contient deux espèces colorées A et B absorbant à la même λ, ε<sub>A</sub> = 1500, ε<sub>B</sub> = 800 L·mol<super>−1</super>·cm<super>−1</super>, ℓ = 1 cm. Si on mesure A = 0,55 et qu'on sait que [B] = 2[A], déterminer [A] et [B].",
         "Additivité des absorbances pour espèces indépendantes : A = ε<sub>A</sub>·ℓ·[A] + ε<sub>B</sub>·ℓ·[B]. "
         "Avec [B] = 2[A] : A = (ε<sub>A</sub> + 2ε<sub>B</sub>)·ℓ·[A] = (1500 + 1600)·1·[A] = 3100·[A]. "
         "Donc [A] = 0,55/3100 ≈ <b>1,77 × 10<super>−4</super> mol/L</b> et [B] ≈ <b>3,55 × 10<super>−4</super> mol/L</b>."),
        ('Challenge 2', 'Gaz parfait et équation d\'état',
         "Démontrer que pour deux états (P<sub>1</sub>, V<sub>1</sub>, T<sub>1</sub>) et (P<sub>2</sub>, V<sub>2</sub>, T<sub>2</sub>) d'un gaz parfait à n constant : P<sub>1</sub>V<sub>1</sub>/T<sub>1</sub> = P<sub>2</sub>V<sub>2</sub>/T<sub>2</sub>.",
         "Loi des gaz parfaits : PV = nRT donc PV/T = nR (constant à n fixé). "
         "On en déduit P<sub>1</sub>V<sub>1</sub>/T<sub>1</sub> = nR = P<sub>2</sub>V<sub>2</sub>/T<sub>2</sub>. "
         "Cas particuliers : T constant ⟹ PV = cte (Boyle-Mariotte); P constant ⟹ V/T = cte (Gay-Lussac)."),
        ('Challenge 3', 'Dosage par titrage colorimétrique',
         "On dose un échantillon contenant le diiode I<sub>2</sub> par une solution de thiosulfate de sodium 2 Na<sub>2</sub>S<sub>2</sub>O<sub>3</sub>. Réaction : I<sub>2</sub> + 2 S<sub>2</sub>O<sub>3</sub><super>2−</super> → 2 I<super>−</super> + S<sub>4</sub>O<sub>6</sub><super>2−</super>. À l'équivalence, V<sub>éq</sub>(thiosulfate à 0,10 mol/L) = 12,0 mL pour V(I<sub>2</sub>) = 20,0 mL. Calculer [I<sub>2</sub>].",
         "À l'équivalence : n(S<sub>2</sub>O<sub>3</sub><super>2−</super>) = 2·n(I<sub>2</sub>) (stoechiométrie 2:1). "
         "n(thio) = 0,10 × 0,012 = 1,2·10<super>−3</super> mol. n(I<sub>2</sub>) = 1,2·10<super>−3</super> / 2 = 6,0·10<super>−4</super> mol. "
         "[I<sub>2</sub>] = 6,0·10<super>−4</super> / 0,020 = <b>3,0 × 10<super>−2</super> mol/L</b>."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch02():
    s = []
    s += [P('CH 02', 'ch_num'), P('Modélisation Microscopique de la Matière', 'ch_title'),
          P('Configuration électronique · Lewis · VSEPR · Polarité', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Un <b>atome</b> est constitué d'un <b>noyau</b> (protons p<super>+</super> et neutrons n) entouré d'<b>électrons</b> e<super>−</super>.", 'def_body'),
        ("Numéro atomique Z = nombre de protons (= nombre d'électrons pour un atome neutre).", 'def_body'),
        ("Nombre de masse A = Z + N (nombre de nucléons).", 'def_body'),
        ("Notation : <super>A</super><sub>Z</sub>X.  Exemple : <super>16</super><sub>8</sub>O (Z=8, A=16, N=8).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Structure de l\'atome')); s.append(sp(7))

    s.append(tbox([
        ("Les électrons occupent des <b>orbitales</b> regroupées en sous-couches : 1s, 2s, 2p, 3s, 3p, 4s, 3d...", 'def_body'),
        ("Capacités : s → 2 électrons, p → 6, d → 10.", 'def_body'),
        ("<b>Règle de Klechkowski</b> : remplissage par énergie croissante :", 'def_body'),
        ("1s² → 2s² → 2p<super>6</super> → 3s² → 3p<super>6</super> → 4s² → 3d<super>10</super> → 4p<super>6</super> → ...", 'math'),
        ("<b>Règle de Hund</b> : dans une sous-couche, les électrons remplissent un à un les orbitales avant de s'apparier.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Configuration électronique')); s.append(sp(7))

    s.append(tbox([
        ("Les <b>électrons de valence</b> sont ceux de la dernière couche occupée.", 'def_body'),
        ("Ils déterminent les propriétés chimiques de l'élément.", 'def_body'),
        ("Exemples : C (Z=6) : 1s² 2s² 2p² → 4 électrons de valence. O (Z=8) : 1s² 2s² 2p<super>4</super> → 6.", 'def_body'),
        ("<b>Règle du duet</b> (H, Li) ou de l'<b>octet</b> (autres) : tendance à compléter la couche externe à 2 ou 8 électrons.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Électrons de valence et règle de l\'octet')); s.append(sp(7))

    s.append(tbox([
        ("<b>Schéma de Lewis</b> : représentation des liaisons et des doublets non-liants.", 'def_body'),
        ("Doublet liant ↔ liaison covalente (= 1 trait entre 2 atomes).", 'def_body'),
        ("Doublet non-liant = 2 électrons appariés sur un atome sans liaison (notés tirets).", 'def_body'),
        ("Total = liaisons + doublets non-liants = électrons de valence / 2 par atome.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Schémas de Lewis')); s.append(sp(7))

    s.append(tbox([
        ("<b>Modèle VSEPR</b> (Valence Shell Electron Pair Repulsion) : les doublets autour d'un atome central se repoussent et occupent des positions maximisant les angles.", 'def_body'),
        ("• 2 directions (linéaire) : 180°. Ex : CO<sub>2</sub>, BeCl<sub>2</sub>.", 'def_body'),
        ("• 3 directions (triangle plan) : 120°. Ex : BF<sub>3</sub>.", 'def_body'),
        ("• 4 directions (tétraèdre) : 109,5°. Ex : CH<sub>4</sub>, NH<sub>3</sub> (pyramidale car 1 NL), H<sub>2</sub>O (coudée car 2 NL).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Géométrie des molécules — modèle VSEPR')); s.append(sp(7))

    s.append(tbox([
        ("<b>Électronégativité χ</b> : tendance d'un atome à attirer les électrons d'une liaison.", 'def_body'),
        ("Échelle de Pauling : F (4,0) &gt; O (3,5) &gt; N (3,0) &gt; Cl (3,0) &gt; ... &gt; H (2,2) &gt; ... &gt; Na (0,9).", 'def_body'),
        ("Liaison <b>polarisée</b> entre A et B si χ<sub>A</sub> ≠ χ<sub>B</sub> : charges partielles δ<super>+</super> et δ<super>−</super>.", 'def_body'),
        ("Critères :", 'def_body'),
        ("• Δχ &lt; 0,4 : liaison covalente apolaire.", 'def_body'),
        ("• 0,4 ≤ Δχ &lt; 1,7 : liaison covalente polarisée.", 'def_body'),
        ("• Δχ ≥ 1,7 : liaison ionique.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Électronégativité et polarisation de liaison')); s.append(sp(7))

    s.append(tbox([
        ("Une <b>molécule polaire</b> a un moment dipolaire global non nul.", 'def_body'),
        ("Critères : présence de liaisons polarisées ET géométrie non symétrique.", 'def_body'),
        ("Exemples : H<sub>2</sub>O <b>polaire</b> (coudée), CO<sub>2</sub> <b>apolaire</b> (linéaire, dipôles opposés), CH<sub>4</sub> apolaire (tétraédrique symétrique).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Polarité d\'une molécule')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Configuration électronique de l'azote N (Z=7) ?",
         "1s² 2s² 2p<super>3</super>."),
        ('Q2', "Combien d'électrons de valence pour le carbone ?",
         "4 (2s² 2p²)."),
        ('Q3', "Vrai ou faux ? Une liaison entre deux atomes identiques est toujours apolaire.",
         "VRAI. Δχ = 0, donc liaison covalente pure (ex : H—H, Cl—Cl)."),
        ('Q4', "Géométrie de NH<sub>3</sub> (3 H + 1 doublet NL sur N) ?",
         "<b>Pyramidale</b> à base triangulaire (angle ≈ 107°), pas trigonale plane."),
        ('Q5', "Pourquoi CO<sub>2</sub> est-il apolaire alors que les liaisons C=O sont polarisées ?",
         "Molécule linéaire : les deux moments dipolaires s'annulent (symétrie)."),
        ('Q6', "Combien de doublets non-liants sur l'oxygène dans H<sub>2</sub>O ?",
         "2 doublets non-liants (4 électrons restants après les 2 liaisons O—H)."),
        ('Q7', "Vrai ou faux ? La règle de l'octet s'applique à l'hydrogène.",
         "FAUX. L'hydrogène suit la règle du <b>duet</b> (2 électrons)."),
        ('Q8', "Quelle est l'électronégativité la plus élevée du tableau périodique ?",
         "Fluor (F) : χ ≈ 4,0 (Pauling)."),
        ('Q9', "Géométrie de CH<sub>4</sub> ?",
         "<b>Tétraédrique</b>, angles 109,5°."),
        ('Q10', "Identifier l'erreur : « H<sub>2</sub>O est apolaire car les deux liaisons O-H s'annulent ».",
         "ERREUR. La molécule est COUDÉE (non linéaire) : les dipôles ne s'annulent pas. H<sub>2</sub>O est <b>polaire</b>."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Configurations électroniques',
         "Donner la configuration de : Na (Z=11), S (Z=16), Fe (Z=26).",
         ["Na : 1s² 2s² 2p<super>6</super> 3s<super>1</super> (1 électron de valence).",
          "S : 1s² 2s² 2p<super>6</super> 3s² 3p<super>4</super> (6 e<super>−</super> de valence).",
          "Fe : 1s² 2s² 2p<super>6</super> 3s² 3p<super>6</super> 4s² 3d<super>6</super> (8 électrons en valence étendue)."]),
        ('Exo 2', 'Lewis et géométrie',
         "Donner la structure de Lewis et la géométrie de : H<sub>2</sub>S, BF<sub>3</sub>, NH<sub>4</sub><super>+</super>.",
         ["H<sub>2</sub>S : S central avec 2 H et 2 doublets NL. Géométrie <b>coudée</b> (~ 92°).",
          "BF<sub>3</sub> : B central avec 3 F (pas de doublet NL sur B, exception à l'octet). <b>Triangulaire plane</b>.",
          "NH<sub>4</sub><super>+</super> : N central avec 4 H, charge +. <b>Tétraédrique</b>."]),
        ('Exo 3', 'Polarité',
         "Classer par polarité décroissante : CH<sub>4</sub>, H<sub>2</sub>O, NH<sub>3</sub>, CO<sub>2</sub>.",
         ["H<sub>2</sub>O (très polaire, μ ≈ 1,85 D, coudée, χ(O) élevée).",
          "NH<sub>3</sub> (polaire, pyramidale).",
          "CH<sub>4</sub> et CO<sub>2</sub> : <b>apolaires</b> (symétrie de la géométrie)."]),
        ('Exo 4', 'Liaison ionique vs covalente',
         "Pour les liaisons suivantes, indiquer si covalente, polarisée ou ionique : Na—Cl (χ : 0,9 ; 3,0), C—Cl (2,5 ; 3,0), H—H, C—H.",
         ["Na—Cl : Δχ = 2,1 ⟹ <b>ionique</b>.",
          "C—Cl : Δχ = 0,5 ⟹ <b>covalente polarisée</b>.",
          "H—H : Δχ = 0 ⟹ <b>covalente apolaire</b>.",
          "C—H : Δχ = 0,3 ⟹ covalente apolaire (limite)."]),
        ('Exo 5', 'Doublets non-liants',
         "Combien de doublets non-liants sur l'atome central de : H<sub>2</sub>O, NH<sub>3</sub>, HCN ?",
         ["H<sub>2</sub>O : O avec 2 NL.",
          "NH<sub>3</sub> : N avec 1 NL.",
          "HCN : C avec 0 NL (mais N porte 1 NL); liaison triple C≡N."]),
        ('Exo 6', 'Recherche de structure',
         "Combien de structures de Lewis possibles pour CO<sub>3</sub><super>2−</super> ? (Mésomérie)",
         ["3 structures équivalentes avec une double liaison C=O alternant les positions.",
          "La molécule réelle est une <b>résonance</b> : les 3 liaisons C—O sont équivalentes, longueur intermédiaire."]),
        ('Exo 7', 'Interactions intermoléculaires',
         "Classer par température d'ébullition croissante : H<sub>2</sub>O, CH<sub>4</sub>, CO<sub>2</sub>.",
         ["CH<sub>4</sub> (apolaire, faibles van der Waals) : T<sub>eb</sub> = −161 °C.",
          "CO<sub>2</sub> (apolaire, sublimation, plus de van der Waals car molécule plus grosse) : T<sub>sub</sub> = −78 °C.",
          "H<sub>2</sub>O : <b>liaisons hydrogène</b> entre molécules (très fortes) : T<sub>eb</sub> = 100 °C."]),
        ('Exo 8', 'Application — solvants',
         "L'eau dissout-elle bien NaCl ? Et CH<sub>4</sub> ?",
         ["NaCl : oui (ions stabilisés par solvatation par H<sub>2</sub>O polaire).",
          "CH<sub>4</sub> : non, ou très peu (\"qui se ressemble s'assemble\" : H<sub>2</sub>O polaire vs CH<sub>4</sub> apolaire)."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Exception à l\'octet',
         "Identifier 3 exceptions à la règle de l'octet : composés du bore, du soufre/phosphore, et les radicaux.",
         "(a) BF<sub>3</sub> : B avec seulement 6 e<super>−</super> autour (octet déficitaire). Explication : Z(B) faible, expansion d'octet coûteuse. "
         "(b) SF<sub>6</sub> : S avec 12 e<super>−</super> (expansion d'octet possible car couche d disponible pour Z ≥ 13). "
         "(c) NO (monoxyde d'azote) : nombre impair d'électrons (15 au total), donc N a 7 e<super>−</super> autour — radical libre."),
        ('Challenge 2', 'Polarité et géométrie',
         "Soit BF<sub>3</sub> (triangle plan) et NF<sub>3</sub> (pyramidale). Pourquoi BF<sub>3</sub> est apolaire et NF<sub>3</sub> polaire alors que les deux ont 3 liaisons polarisées ?",
         "BF<sub>3</sub> : géométrie symétrique (D<sub>3h</sub>). Les 3 dipôles de liaison s'annulent vectoriellement (somme nulle par symétrie). μ = 0. "
         "NF<sub>3</sub> : géométrie pyramidale (C<sub>3v</sub>) à cause du doublet NL sur N. Les 3 dipôles de liaison N—F donnent une résultante NON nulle (composantes verticales s'additionnent). μ ≠ 0. "
         "<b>Conclusion :</b> liaisons polarisées + symétrie = molécule apolaire. Polarité ≠ uniquement liaisons polarisées."),
        ('Challenge 3', 'Lewis et chiralité (anticipation Terminale)',
         "Le carbone tétraédrique avec 4 substituants différents donne deux configurations en miroir non superposables (R/S). Démontrer géométriquement pourquoi c'est impossible avec un carbone trigonal plan.",
         "C tétraédrique : 4 directions équivalentes à 109,5°. Avec 4 substituants distincts, on a 4!/12 = 2 stéréoisomères (énantiomères, image miroir non superposable). "
         "C trigonal plan : 3 substituants + 1 face haute / 1 face basse, mais les deux faces sont équivalentes par symétrie. Toute permutation peut se ramener à l'original par rotation. Donc 1 seul isomère. "
         "Conséquence : la chiralité moléculaire émerge de la géométrie tétraédrique — fondement de la stéréochimie."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch03():
    s = []
    s += [P('CH 03', 'ch_num'), P('Transformations Chimiques', 'ch_title'),
          P('Avancement · Acide-base · Oxydoréduction · Bilans', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Une <b>transformation chimique</b> fait évoluer un système d'un état initial à un état final.", 'def_body'),
        ("Elle est modélisée par une <b>équation de réaction</b> :", 'def_body'),
        ("a A + b B  →  c C + d D     où a, b, c, d sont les coefficients stoechiométriques.", 'math'),
        ("L'équation doit être <b>équilibrée</b> en atomes et en charges électriques.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Équation de réaction')); s.append(sp(7))

    s.append(tbox([
        ("L'<b>avancement</b> x (mol) mesure le degré d'évolution de la réaction.", 'def_body'),
        ("À l'état initial : x = 0. À l'état final : x = x<sub>f</sub>.", 'def_body'),
        ("Pour la réaction a A + b B → c C + d D, à tout instant :", 'def_body'),
        ("n(A) = n<sub>0</sub>(A) − a·x       n(B) = n<sub>0</sub>(B) − b·x", 'math'),
        ("n(C) = n<sub>0</sub>(C) + c·x       n(D) = n<sub>0</sub>(D) + d·x", 'math'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Tableau d\'avancement')); s.append(sp(7))

    s.append(tbox([
        ("Le <b>réactif limitant</b> est celui qui s'épuise en premier : il fixe x<sub>max</sub>.", 'def_body'),
        ("Pour le trouver : calculer pour chaque réactif x<sub>i,max</sub> = n<sub>0</sub>(R<sub>i</sub>) / ν<sub>i</sub>  (ν = coefficient stoechiométrique).", 'def_body'),
        ("Le réactif limitant est celui qui donne le <b>plus petit</b> x<sub>i,max</sub>.", 'def_body'),
        ("Pour une transformation totale : x<sub>f</sub> = x<sub>max</sub>.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Réactif limitant et état final')); s.append(sp(7))

    s.append(tbox([
        ("Une <b>réaction acide-base</b> est un transfert d'ion H<super>+</super> entre un acide HA et une base B.", 'def_body'),
        ("Couple acide/base AH / A<super>−</super> : AH ⇄ A<super>−</super> + H<super>+</super>.", 'def_body'),
        ("Échelle de pH (en solution aqueuse) :  <b>pH = −log[H<sub>3</sub>O<super>+</super>]</b>.", 'math'),
        ("pH = 7 : neutre (à 25 °C).  pH &lt; 7 : acide.  pH &gt; 7 : basique.", 'def_body'),
        ("Couple eau : H<sub>3</sub>O<super>+</super> / H<sub>2</sub>O   et   H<sub>2</sub>O / OH<super>−</super>.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Réactions acide-base')); s.append(sp(7))

    s.append(tbox([
        ("Une <b>réaction d'oxydoréduction</b> est un transfert d'électrons entre un oxydant et un réducteur.", 'def_body'),
        ("Couple ox/red : Ox + n e<super>−</super> ⇄ Red  (demi-équation électronique).", 'def_body'),
        ("• <b>Oxydation</b> : perte d'électrons (Red → Ox + n e<super>−</super>).", 'def_body'),
        ("• <b>Réduction</b> : gain d'électrons (Ox + n e<super>−</super> → Red).", 'def_body'),
        ("Une équation bilan résulte de l'addition de deux demi-équations en équilibrant les électrons échangés.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Définition — Oxydoréduction')); s.append(sp(7))

    s.append(tbox([
        ("<b>Méthode d'équilibrage d'une demi-équation</b> en solution aqueuse :", 'def_body'),
        ("1. Équilibrer les atomes hors O et H.", 'def_body'),
        ("2. Équilibrer O avec H<sub>2</sub>O.", 'def_body'),
        ("3. Équilibrer H avec H<super>+</super> (ou H<sub>3</sub>O<super>+</super>).", 'def_body'),
        ("4. Équilibrer les charges avec les électrons e<super>−</super>.", 'def_body'),
        ("Exemple : Cr<sub>2</sub>O<sub>7</sub><super>2−</super> + 14 H<super>+</super> + 6 e<super>−</super> → 2 Cr<super>3+</super> + 7 H<sub>2</sub>O.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Méthode — Équilibrage redox')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Que signifie « équilibrer » une équation chimique ?",
         "Conservation des atomes ET des charges entre les deux côtés."),
        ('Q2', "À x<sub>max</sub>, que vaut la quantité du réactif limitant ?",
         "Zéro — il est totalement consommé."),
        ('Q3', "Vrai ou faux ? Un oxydant gagne des électrons.",
         "VRAI. L'oxydant <b>oxyde</b> en se réduisant lui-même."),
        ('Q4', "Que vaut pH pour [H<sub>3</sub>O<super>+</super>] = 10<super>−3</super> mol/L ?",
         "pH = −log(10<super>−3</super>) = 3."),
        ('Q5', "Couple acide/base pour HCl ?",
         "HCl / Cl<super>−</super> (HCl perd un H<super>+</super> pour donner Cl<super>−</super>)."),
        ('Q6', "Vrai ou faux ? L'eau est à la fois acide et base.",
         "VRAI. C'est un <b>amphotère</b> (couples H<sub>3</sub>O<super>+</super>/H<sub>2</sub>O et H<sub>2</sub>O/OH<super>−</super>)."),
        ('Q7', "Dans Fe<super>3+</super> + e<super>−</super> → Fe<super>2+</super>, qui est l'oxydant ?",
         "Fe<super>3+</super> (il gagne 1 e<super>−</super>, donc se réduit, donc c'est l'oxydant)."),
        ('Q8', "Si on a n<sub>0</sub>(A) = 2 mol et n<sub>0</sub>(B) = 5 mol pour 2 A + B → produits, qui est limitant ?",
         "x<sub>max</sub>(A) = 2/2 = 1. x<sub>max</sub>(B) = 5/1 = 5. <b>A est limitant</b>."),
        ('Q9', "Identifier l'erreur : « 2 H<sub>2</sub> + O<sub>2</sub> → H<sub>2</sub>O ».",
         "Pas équilibrée. Correct : 2 H<sub>2</sub> + O<sub>2</sub> → 2 H<sub>2</sub>O."),
        ('Q10', "Que se passe-t-il pour le pH si on ajoute une base à une solution acide ?",
         "Le pH augmente (la base consomme des H<sub>3</sub>O<super>+</super>)."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Équilibrage',
         "Équilibrer : C<sub>4</sub>H<sub>10</sub> + O<sub>2</sub> → CO<sub>2</sub> + H<sub>2</sub>O.",
         ["C : 4 à gauche, donc 4 CO<sub>2</sub> à droite. H : 10 à gauche, donc 5 H<sub>2</sub>O à droite.",
          "O total à droite : 4·2 + 5·1 = 13. Donc 13/2 O<sub>2</sub> à gauche.",
          "Multiplier par 2 : <b>2 C<sub>4</sub>H<sub>10</sub> + 13 O<sub>2</sub> → 8 CO<sub>2</sub> + 10 H<sub>2</sub>O</b>."]),
        ('Exo 2', 'Tableau d\'avancement',
         "10 mol de H<sub>2</sub> + 4 mol de O<sub>2</sub> selon 2 H<sub>2</sub> + O<sub>2</sub> → 2 H<sub>2</sub>O. Trouver le réactif limitant, x<sub>max</sub>, et la composition finale.",
         ["x<sub>max</sub>(H<sub>2</sub>) = 10/2 = 5. x<sub>max</sub>(O<sub>2</sub>) = 4/1 = 4.",
          "<b>O<sub>2</sub> limitant</b>, x<sub>max</sub> = 4.",
          "n<sub>f</sub>(H<sub>2</sub>) = 10 − 2·4 = 2 mol. n<sub>f</sub>(O<sub>2</sub>) = 0. n<sub>f</sub>(H<sub>2</sub>O) = 2·4 = 8 mol."]),
        ('Exo 3', 'Calcul de pH',
         "Solution d'HCl à 5·10<super>−3</super> mol/L (acide fort). Calculer le pH.",
         ["HCl acide fort → [H<sub>3</sub>O<super>+</super>] = C = 5·10<super>−3</super> mol/L.",
          "pH = −log(5·10<super>−3</super>) = 3 − log 5 ≈ 3 − 0,70 ≈ <b>2,3</b>."]),
        ('Exo 4', 'Calcul de concentration à partir de pH',
         "Solution de pH = 4. Calculer [H<sub>3</sub>O<super>+</super>].",
         ["[H<sub>3</sub>O<super>+</super>] = 10<super>−pH</super> = <b>10<super>−4</super> mol/L</b>."]),
        ('Exo 5', 'Identifier couples acide-base',
         "Pour HCOOH (acide méthanoïque) / HCOO<super>−</super> et NH<sub>4</sub><super>+</super> / NH<sub>3</sub>, écrire les équations.",
         ["HCOOH ⇄ HCOO<super>−</super> + H<super>+</super>.",
          "NH<sub>4</sub><super>+</super> ⇄ NH<sub>3</sub> + H<super>+</super>.",
          "Réaction acide-base entre eux : HCOOH + NH<sub>3</sub> → HCOO<super>−</super> + NH<sub>4</sub><super>+</super>."]),
        ('Exo 6', 'Demi-équations redox',
         "Écrire la demi-équation du couple MnO<sub>4</sub><super>−</super> / Mn<super>2+</super> en milieu acide.",
         ["Mn : 1 = 1 ✓.",
          "O : 4 à gauche, ajouter 4 H<sub>2</sub>O à droite.",
          "H : 8 à droite, ajouter 8 H<super>+</super> à gauche.",
          "Charges : (−1) + 8(+1) = +7 à gauche, +2 à droite. Δ = 5. Ajouter 5 e<super>−</super> à gauche.",
          "<b>MnO<sub>4</sub><super>−</super> + 8 H<super>+</super> + 5 e<super>−</super> → Mn<super>2+</super> + 4 H<sub>2</sub>O</b>."]),
        ('Exo 7', 'Bilan d\'oxydoréduction',
         "Combiner les couples MnO<sub>4</sub><super>−</super>/Mn<super>2+</super> (5 e<super>−</super>) et Fe<super>3+</super>/Fe<super>2+</super> (1 e<super>−</super>).",
         ["Multiplier la 2nde demi-équation par 5 pour égaliser les électrons.",
          "<b>MnO<sub>4</sub><super>−</super> + 8 H<super>+</super> + 5 Fe<super>2+</super> → Mn<super>2+</super> + 4 H<sub>2</sub>O + 5 Fe<super>3+</super></b>."]),
        ('Exo 8', 'Application — combustion',
         "Combustion de 11,2 L de méthane (CNTP) avec excès d'air. Volumes de CO<sub>2</sub> et H<sub>2</sub>O formés ?",
         ["CH<sub>4</sub> + 2 O<sub>2</sub> → CO<sub>2</sub> + 2 H<sub>2</sub>O.",
          "n(CH<sub>4</sub>) = 11,2/22,4 = 0,5 mol.",
          "n(CO<sub>2</sub>) = 0,5 mol, V(CO<sub>2</sub>) = 11,2 L. n(H<sub>2</sub>O) = 1,0 mol."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'pH d\'un mélange',
         "On mélange 100 mL de HCl à 0,01 mol/L avec 100 mL de NaOH à 0,005 mol/L. Calculer le pH final.",
         "n(H<sub>3</sub>O<super>+</super>) initial = 0,01 · 0,1 = 1·10<super>−3</super> mol. n(OH<super>−</super>) initial = 5·10<super>−4</super> mol. "
         "Réaction H<sub>3</sub>O<super>+</super> + OH<super>−</super> → 2 H<sub>2</sub>O (totale). "
         "OH<super>−</super> limitant : n(H<sub>3</sub>O<super>+</super>) restants = 1·10<super>−3</super> − 5·10<super>−4</super> = 5·10<super>−4</super> mol. "
         "V<sub>total</sub> = 200 mL = 0,2 L. [H<sub>3</sub>O<super>+</super>] = 5·10<super>−4</super>/0,2 = 2,5·10<super>−3</super> mol/L. "
         "pH = −log(2,5·10<super>−3</super>) ≈ <b>2,6</b>."),
        ('Challenge 2', 'Titrage acide fort - base forte',
         "Une solution de NaOH à C<sub>B</sub> inconnue est titrée par HCl à 0,10 mol/L. À l'équivalence : V<sub>éq</sub>(HCl) = 15,0 mL pour V<sub>B</sub> = 20,0 mL. Calculer C<sub>B</sub>.",
         "À l'équivalence : n(H<sub>3</sub>O<super>+</super>) = n(OH<super>−</super>). "
         "C<sub>A</sub>·V<sub>éq</sub> = C<sub>B</sub>·V<sub>B</sub>. "
         "C<sub>B</sub> = (0,10 · 15,0) / 20,0 = <b>0,075 mol/L</b>."),
        ('Challenge 3', 'Avancement et constante de Faraday',
         "Lors de l'électrolyse de CuSO<sub>4</sub>, on observe le dépôt de 0,635 g de Cu à la cathode (M = 63,5 g/mol). Sachant Cu<super>2+</super> + 2 e<super>−</super> → Cu, et F = 96 500 C/mol, calculer la charge totale Q passée. Si I = 0,5 A constant, quelle durée ?",
         "n(Cu) = 0,635 / 63,5 = 0,010 mol. "
         "Demi-équation : 2 e<super>−</super> par Cu, donc n(e<super>−</super>) = 2·0,010 = 0,020 mol. "
         "Q = n·F = 0,020 × 96500 = <b>1930 C</b>. "
         "Q = I·t ⟹ t = Q/I = 1930/0,5 = <b>3860 s ≈ 1 h 4 min</b>."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


if __name__ == '__main__':
    render_chapter('CH01_Composition_Systeme_Chimique.pdf', 1, 'Composition Chimique',     build_ch01)
    render_chapter('CH02_Modelisation_Microscopique.pdf',   2, 'Modélisation Microscopique', build_ch02)
    render_chapter('CH03_Transformations_Chimiques.pdf',    3, 'Transformations Chimiques', build_ch03)
