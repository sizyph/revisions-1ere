#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH08 — Énergie électrique, CH09 — Ondes mécaniques, CH10 — Optique."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from reportlab.platypus import KeepTogether


def build_ch08():
    s = []
    s += [P('CH 08', 'ch_num'), P('Aspects Énergétiques Électriques', 'ch_title'),
          P('Loi d\'Ohm · Puissance · Effet Joule · Rendement', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Un <b>courant électrique</b> est un déplacement ordonné de porteurs de charges (électrons dans un conducteur).", 'def_body'),
        ("<b>Intensité</b> I (ampère, A) = charge qui traverse une section / temps.", 'def_body'),
        ("I = ΔQ / Δt (A = C/s).", 'math'),
        ("<b>Tension</b> U (volt, V) entre deux points = différence de potentiel électrique.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Courant et tension')); s.append(sp(7))

    s.append(tbox([
        ("Pour un <b>conducteur ohmique</b> (résistance R) :", 'def_body'),
        ("<b>Loi d'Ohm</b> :  U = R · I", 'math'),
        ("R en ohms (Ω). Conducteurs : R faible. Isolants : R très grande.", 'def_body'),
        ("Conditions de validité : T constante, courant pas trop fort, conducteur linéaire.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Loi d\'Ohm')); s.append(sp(7))

    s.append(tbox([
        ("Lois des nœuds et des mailles (Kirchhoff) :", 'def_body'),
        ("• <b>Loi des nœuds</b> : Σ I<sub>entrants</sub> = Σ I<sub>sortants</sub> (conservation de la charge).", 'def_body'),
        ("• <b>Loi des mailles</b> : Σ U dans une maille fermée = 0 (orientation cohérente).", 'def_body'),
        ("Association de résistances :", 'def_body'),
        ("• Série : R<sub>éq</sub> = R<sub>1</sub> + R<sub>2</sub> + ...", 'def_body'),
        ("• Parallèle : 1/R<sub>éq</sub> = 1/R<sub>1</sub> + 1/R<sub>2</sub> + ...", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Lois de Kirchhoff et associations')); s.append(sp(7))

    s.append(tbox([
        ("<b>Puissance électrique</b> reçue par un dipôle :", 'def_body'),
        ("P = U · I", 'math'),
        ("Unité : watt (W = V·A = J/s).", 'def_body'),
        ("Pour une résistance (loi d'Ohm) : <b>P = R·I² = U²/R</b>.", 'math'),
        ("<b>Énergie</b> électrique consommée pendant Δt : E = P·Δt (joules).", 'def_body'),
        ("Unité usuelle de facturation : kilowatt-heure (1 kWh = 3,6·10<super>6</super> J).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Puissance et énergie électrique')); s.append(sp(7))

    s.append(tbox([
        ("<b>Effet Joule</b> : la résistance dissipe l'énergie électrique sous forme de chaleur.", 'def_body'),
        ("Énergie dissipée pendant Δt : E<sub>Joule</sub> = R·I²·Δt = U²·Δt/R.", 'math'),
        ("Applications souhaitables : chauffage, ampoules à filament. Effets parasites : pertes en ligne, échauffement de composants.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Effet Joule')); s.append(sp(7))

    s.append(tbox([
        ("Un dipôle convertit de l'énergie. Tous les transferts ont des <b>pertes</b>.", 'def_body'),
        ("<b>Rendement</b> :  η = P<sub>utile</sub> / P<sub>totale</sub>  (sans unité, souvent en %).", 'math'),
        ("• Moteur électrique : énergie électrique → énergie mécanique (η typique 70-95 %).", 'def_body'),
        ("• Pile : énergie chimique → énergie électrique (η ≈ 70-80 %).", 'def_body'),
        ("• Ampoule LED : énergie électrique → lumineuse (η ≈ 30-40 %). Filament : η &lt; 5 %.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Bilans énergétiques et rendement')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Énoncer la loi d'Ohm.",
         "U = R·I (pour un conducteur ohmique)."),
        ('Q2', "Unité SI de la résistance électrique ?",
         "Ohm (Ω) = V/A."),
        ('Q3', "Vrai ou faux ? Une lampe consomme 60 W signifie qu'elle reçoit 60 J par seconde.",
         "VRAI. P = E/Δt, donc 60 W = 60 J/s."),
        ('Q4', "Trois résistances 10 Ω en parallèle : R<sub>éq</sub> ?",
         "1/R<sub>éq</sub> = 3/10 ⟹ R<sub>éq</sub> = 10/3 ≈ 3,33 Ω."),
        ('Q5', "Énergie consommée par une plaque de cuisson de 2000 W pendant 30 min ?",
         "E = 2000 × 1800 = 3,6·10<super>6</super> J = 1 kWh."),
        ('Q6', "Vrai ou faux ? L'effet Joule dépend du sens du courant.",
         "FAUX. P = R·I² dépend de I², donc pas du signe."),
        ('Q7', "Rendement d'un dipôle : formule générale ?",
         "η = P<sub>utile</sub>/P<sub>totale</sub> (compris entre 0 et 1)."),
        ('Q8', "Pour I = 2 A et R = 5 Ω, calculer U et P.",
         "U = 10 V. P = U·I = 20 W (ou P = R·I² = 20 W)."),
        ('Q9', "Identifier l'erreur : « Une résistance plus grande consomme plus de puissance ».",
         "À U constant : P = U²/R donc R plus grande ⟹ P plus PETITE. À I constant : P = RI² ⟹ R plus grande ⟹ P plus grande. Cela dépend !"),
        ('Q10', "Pourquoi les lignes haute tension utilisent-elles 400 000 V ?",
         "Pour transporter la même puissance avec un courant FAIBLE (P = UI), donc pertes Joule (RI²) FAIBLES."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Loi d\'Ohm — calcul direct',
         "Une résistance R = 100 Ω est traversée par I = 0,2 A. Calculer U et P.",
         ["U = R·I = 100 × 0,2 = <b>20 V</b>.",
          "P = U·I = 20 × 0,2 = <b>4 W</b> (ou P = R·I² = 4 W)."]),
        ('Exo 2', 'Associations',
         "Trois résistances : R<sub>1</sub> = 10 Ω, R<sub>2</sub> = 20 Ω, R<sub>3</sub> = 30 Ω. Calculer R<sub>éq</sub> en série, puis en parallèle.",
         ["Série : R<sub>éq</sub> = 10 + 20 + 30 = <b>60 Ω</b>.",
          "Parallèle : 1/R<sub>éq</sub> = 1/10 + 1/20 + 1/30 = 6/60 + 3/60 + 2/60 = 11/60.",
          "R<sub>éq</sub> = 60/11 ≈ <b>5,45 Ω</b> (toujours &lt; à la plus petite)."]),
        ('Exo 3', 'Bilan énergétique d\'une ampoule',
         "Une ampoule LED 8 W est allumée 5 h/jour. Énergie consommée par an (kWh) ?",
         ["E par jour = 8 × 5 = 40 Wh = 0,04 kWh.",
          "E par an = 0,04 × 365 ≈ <b>14,6 kWh</b>.",
          "Coût ≈ 14,6 × 0,20 € ≈ 3 €/an."]),
        ('Exo 4', 'Rendement d\'un moteur',
         "Un moteur reçoit P<sub>élec</sub> = 500 W et fournit P<sub>méca</sub> = 400 W. Calculer η et P<sub>dissipée</sub>.",
         ["η = 400/500 = <b>80 %</b>.",
          "P<sub>dissipée</sub> = 500 − 400 = <b>100 W</b> (perdue par échauffement, frottements internes)."]),
        ('Exo 5', 'Effet Joule — fil électrique',
         "Un fil R = 0,1 Ω transporte I = 20 A. Puissance dissipée par mètre ?",
         ["Hypothèse : R par mètre = 0,1 Ω/m. P = R·I² = 0,1·20² = <b>40 W/m</b>.",
          "Sur 1 km : 40 kW de pertes ! Justifie le transport haute tension."]),
        ('Exo 6', 'Loi des mailles',
         "Circuit : pile E = 12 V, deux résistances R<sub>1</sub> = 4 Ω et R<sub>2</sub> = 8 Ω en série. Calculer I et la tension aux bornes de chaque R.",
         ["R<sub>éq</sub> = 12 Ω. I = 12/12 = <b>1 A</b>.",
          "U<sub>1</sub> = R<sub>1</sub>·I = <b>4 V</b>. U<sub>2</sub> = 8 V. Somme = 12 V ✓ (loi des mailles)."]),
        ('Exo 7', 'Loi des nœuds',
         "Un nœud avec 3 courants entrants (2 A, 1 A, 0,5 A) et 2 sortants (1,5 A et I). Trouver I.",
         ["Entrants : 2 + 1 + 0,5 = 3,5 A.",
          "Sortants : 1,5 + I = 3,5 A ⟹ <b>I = 2 A</b>."]),
        ('Exo 8', 'Bilan énergétique d\'un radiateur',
         "Radiateur électrique 2000 W chauffe une pièce. Quelle élévation de température en 30 min, sachant que l'air à chauffer a une capacité thermique totale de 60 kJ/°C ?",
         ["E = P·Δt = 2000 × 1800 = 3,6·10<super>6</super> J = 3600 kJ.",
          "ΔT = E/C = 3600/60 = <b>60 °C</b>.",
          "(En pratique, pertes par les murs réduisent ΔT effective)."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Pont diviseur de tension',
         "Soit deux résistances R<sub>1</sub> et R<sub>2</sub> en série, alimentées par U. Démontrer que la tension aux bornes de R<sub>2</sub> vaut U<sub>2</sub> = R<sub>2</sub>·U/(R<sub>1</sub>+R<sub>2</sub>).",
         "I unique dans le circuit série : I = U/(R<sub>1</sub>+R<sub>2</sub>). "
         "Tension aux bornes de R<sub>2</sub> par loi d'Ohm : U<sub>2</sub> = R<sub>2</sub>·I = R<sub>2</sub>·U/(R<sub>1</sub>+R<sub>2</sub>). "
         "Application : capteurs résistifs (sonde de température, photo-résistance) montés en pont diviseur pour mesurer une grandeur variable via U<sub>2</sub>."),
        ('Challenge 2', 'Optimisation du transport d\'énergie',
         "On veut transporter P = 1 MW sur 100 km de ligne de résistance totale R = 10 Ω. Comparer les pertes Joule à 230 V et à 400 kV.",
         "À 230 V : I = P/U = 10<super>6</super>/230 ≈ 4350 A. P<sub>Joule</sub> = R·I² = 10·(4350)² ≈ 1,9·10<super>8</super> W. "
         "Pertes ≈ 190 fois la puissance à transporter — impossible. "
         "À 400 kV : I = 10<super>6</super>/4·10<super>5</super> = 2,5 A. P<sub>Joule</sub> = 10·6,25 = <b>62,5 W</b>. "
         "Pertes = 0,006 % de la puissance transportée. "
         "<b>Conclusion :</b> élever la tension d'un facteur k réduit les pertes Joule par k². D'où l'usage des très hautes tensions en ligne, avec transformateurs aux extrémités."),
        ('Challenge 3', 'Théorème de Thévenin (anticipation Terminale/CPGE)',
         "Énoncer et démontrer le théorème de Thévenin pour un dipôle linéaire : tout dipôle linéaire est équivalent à une source de tension E<sub>Th</sub> en série avec une résistance R<sub>Th</sub>.",
         "Énoncé : un réseau linéaire entre deux bornes A et B peut être remplacé par un dipôle (E<sub>Th</sub>, R<sub>Th</sub>) tel que : "
         "• E<sub>Th</sub> = tension U<sub>AB</sub> mesurée à vide (I = 0). "
         "• R<sub>Th</sub> = résistance vue entre A et B quand toutes les sources sont éteintes (E → 0, I → 0). "
         "Démonstration (esquisse) : tout réseau linéaire à 2 bornes donne une relation affine entre I et U du type U = a·I + b. "
         "Par identification : b = U(I=0) = E<sub>Th</sub> (tension à vide) et a = ΔU/ΔI = −R<sub>Th</sub>. "
         "Application : simplifier l'analyse de circuits complexes en remplaçant un sous-réseau par son équivalent Thévenin."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch09():
    s = []
    s += [P('CH 09', 'ch_num'), P('Ondes Mécaniques', 'ch_title'),
          P('Onde progressive · Période · Son · Niveau d\'intensité sonore', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Une <b>onde mécanique</b> est la propagation d'une perturbation dans un milieu matériel <b>sans transport de matière</b> (mais avec transport d'énergie).", 'def_body'),
        ("Exemples : vague à la surface de l'eau, son dans l'air, onde le long d'une corde.", 'def_body'),
        ("Le milieu de propagation est nécessaire (contrairement aux ondes électromagnétiques).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Onde mécanique')); s.append(sp(7))

    s.append(tbox([
        ("Types d'ondes mécaniques :", 'def_body'),
        ("• <b>Transversale</b> : perturbation perpendiculaire à la propagation. Ex : corde vibrante, vague.", 'def_body'),
        ("• <b>Longitudinale</b> : perturbation parallèle à la propagation. Ex : son (compressions/dilatations de l'air).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Types d\'ondes')); s.append(sp(7))

    s.append(tbox([
        ("La <b>célérité</b> v (m/s) est la vitesse de propagation de la perturbation.", 'def_body'),
        ("Pour un milieu donné, v est une caractéristique du milieu (pas de la source).", 'def_body'),
        ("Quelques valeurs :", 'def_body'),
        ("• Son dans l'air à 20 °C : v ≈ <b>340 m/s</b>.", 'def_body'),
        ("• Son dans l'eau : v ≈ 1500 m/s.", 'def_body'),
        ("• Son dans l'acier : v ≈ 5000 m/s.", 'def_body'),
        ("• Ondes sismiques P : 5-8 km/s. Lumière : 3·10<super>8</super> m/s.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Célérité d\'une onde')); s.append(sp(7))

    s.append(tbox([
        ("Pour une <b>onde périodique</b> (sinusoïdale) :", 'def_body'),
        ("• <b>Période temporelle</b> T (s) : durée d'une oscillation.", 'def_body'),
        ("• <b>Fréquence</b> f = 1/T (Hz = 1/s) : nombre d'oscillations par seconde.", 'def_body'),
        ("• <b>Période spatiale</b> = <b>longueur d'onde</b> λ (m) : distance parcourue en une période.", 'def_body'),
        ("<b>Relation fondamentale</b> :  λ = v · T = v / f.", 'math'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Théorème — Période, fréquence, longueur d\'onde')); s.append(sp(7))

    s.append(tbox([
        ("Le <b>son</b> est une onde mécanique longitudinale due aux compressions/dilatations du milieu (air, eau...).", 'def_body'),
        ("Caractéristiques :", 'def_body'),
        ("• <b>Hauteur</b> : déterminée par la fréquence f. Plus f grande, plus aigu.", 'def_body'),
        ("• <b>Intensité</b> (volume) : déterminée par l'amplitude. Grandeur physique : I (W/m²).", 'def_body'),
        ("• <b>Timbre</b> : forme du signal (combinaison de fréquences/harmoniques).", 'def_body'),
        ("Domaines : infrasons f &lt; 20 Hz, audibles 20 Hz – 20 kHz, ultrasons f &gt; 20 kHz.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Le son — propriétés')); s.append(sp(7))

    s.append(tbox([
        ("Le <b>niveau d'intensité sonore</b> L (en décibels, dB) :", 'def_body'),
        ("L = 10 · log(I / I<sub>0</sub>)", 'math'),
        ("avec I = intensité sonore (W/m²) et I<sub>0</sub> = 10<super>−12</super> W/m² (seuil d'audition).", 'def_body'),
        ("Repères :", 'def_body'),
        ("• 0 dB : seuil d'audition. 30 dB : chuchotement. 60 dB : conversation.", 'def_body'),
        ("• 90 dB : trafic dense. 120 dB : seuil de douleur. 140 dB : décollage d'avion.", 'def_body'),
        ("Échelle logarithmique : doubler I → +3 dB. Multiplier I par 10 → +10 dB.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Théorème — Niveau d\'intensité sonore')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Une onde mécanique transporte-t-elle de la matière ?",
         "NON, mais elle transporte de l'<b>énergie</b>."),
        ('Q2', "Relation entre célérité, longueur d'onde et fréquence ?",
         "λ = v·T = v/f."),
        ('Q3', "Vrai ou faux ? La célérité dépend de la fréquence de l'onde.",
         "FAUX (dans un milieu non dispersif). v dépend du <b>milieu</b>, pas de la source."),
        ('Q4', "Célérité du son dans l'air à 20 °C ?",
         "v ≈ 340 m/s."),
        ('Q5', "Longueur d'onde d'un son de 440 Hz dans l'air ?",
         "λ = v/f = 340/440 ≈ 0,77 m."),
        ('Q6', "Vrai ou faux ? Le son se propage dans le vide.",
         "FAUX. C'est une onde mécanique, qui a besoin d'un milieu matériel."),
        ('Q7', "Un son passe de 50 dB à 60 dB. Comment varie I ?",
         "L augmente de 10 dB ⟹ I est multipliée par 10."),
        ('Q8', "Le son est-il une onde transversale ou longitudinale ?",
         "Longitudinale (compression/dilatation parallèle à la propagation)."),
        ('Q9', "Identifier l'erreur : « Si le son est à 90 dB, il est 3 fois plus fort qu'à 30 dB ».",
         "ERREUR. ΔL = 60 dB ⟹ I multipliée par 10<super>6</super>, pas par 3 ! Échelle logarithmique."),
        ('Q10', "Au-dessus de quelle fréquence un son devient-il un ultrason ?",
         "Au-dessus de 20 000 Hz (20 kHz)."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Calcul de longueur d\'onde',
         "Le diapason émet à 440 Hz dans l'air. Calculer λ.",
         ["λ = v/f = 340/440 ≈ <b>0,773 m</b>."]),
        ('Exo 2', 'Calcul de période',
         "Une onde sonore a λ = 1,7 m dans l'air. Calculer f et T.",
         ["f = v/λ = 340/1,7 = <b>200 Hz</b>.",
          "T = 1/f = <b>5·10<super>−3</super> s = 5 ms</b>."]),
        ('Exo 3', 'Mesure d\'une distance par écho',
         "On crie face à une falaise. L'écho revient après 1,5 s. Distance à la falaise ?",
         ["Aller-retour : d_aller-retour = v·t = 340 × 1,5 = 510 m.",
          "Distance d = 510/2 = <b>255 m</b>."]),
        ('Exo 4', 'Niveau sonore — combinaison',
         "Une source produit L<sub>1</sub> = 70 dB. Si on ajoute une seconde source identique, quel L total ?",
         ["I<sub>2</sub> = 2·I<sub>1</sub>.",
          "L<sub>2</sub> = 10·log(2·I<sub>1</sub>/I<sub>0</sub>) = L<sub>1</sub> + 10·log 2 ≈ <b>73 dB</b>.",
          "Doubler la source = +3 dB, pas doubler le niveau !"]),
        ('Exo 5', 'Calcul d\'intensité',
         "Niveau sonore L = 80 dB. Calculer I.",
         ["L = 10 log(I/I<sub>0</sub>) ⟹ I = I<sub>0</sub>·10<super>L/10</super>.",
          "I = 10<super>−12</super> × 10<super>8</super> = <b>10<super>−4</super> W/m²</b>."]),
        ('Exo 6', 'Célérité dans l\'eau',
         "Un sonar émet à 50 kHz dans l'eau (v = 1500 m/s). λ ?",
         ["λ = v/f = 1500/50 000 = <b>0,03 m = 3 cm</b>.",
          "Cette finesse permet une bonne résolution spatiale (échographie)."]),
        ('Exo 7', 'Onde sur une corde',
         "Une corde de longueur L = 1 m est tendue. Onde transversale de f = 100 Hz, λ = 50 cm. Calculer v.",
         ["v = λ·f = 0,5 × 100 = <b>50 m/s</b>."]),
        ('Exo 8', 'Atténuation avec la distance',
         "Une source ponctuelle isotrope émet une puissance P = 0,1 W. Calculer I et L à 10 m.",
         ["L'énergie se répartit sur une sphère de surface 4πr².",
          "I = P/(4π·r²) = 0,1/(4π·100) ≈ 7,96·10<super>−5</super> W/m².",
          "L = 10·log(7,96·10<super>−5</super>/10<super>−12</super>) ≈ <b>79 dB</b>."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Effet Doppler',
         "Une ambulance émet f<sub>0</sub> = 700 Hz et s'approche de l'observateur à v<sub>S</sub> = 20 m/s. Calculer la fréquence perçue. Quand elle s'éloigne ?",
         "Effet Doppler (source mobile, observateur immobile) : f' = f<sub>0</sub>·v/(v − v<sub>S</sub>) en approche, f' = f<sub>0</sub>·v/(v + v<sub>S</sub>) en éloignement. "
         "Approche : f' = 700·340/(340−20) = 700·340/320 ≈ <b>744 Hz</b> (plus aigu). "
         "Éloignement : f' = 700·340/360 ≈ <b>661 Hz</b> (plus grave). "
         "Variation perçue à proximité : 744 → 661 Hz (≈ une tierce). Application : radars de vitesse, astronomie (redshift)."),
        ('Challenge 2', 'Pourquoi −3 dB par doublement (démo)',
         "Démontrer que multiplier I par 2 augmente L de 10·log 2 ≈ 3,01 dB. Pourquoi cette propriété rend l'échelle dB pratique ?",
         "L<sub>2</sub> − L<sub>1</sub> = 10·log(I<sub>2</sub>/I<sub>0</sub>) − 10·log(I<sub>1</sub>/I<sub>0</sub>) = 10·log(I<sub>2</sub>/I<sub>1</sub>). "
         "Si I<sub>2</sub>/I<sub>1</sub> = 2 : ΔL = 10·log 2 ≈ 3,01 dB. "
         "Pratique car : (1) l'oreille humaine perçoit l'intensité de manière logarithmique (loi de Fechner), donc 1 dB ≈ plus petite variation perceptible ; "
         "(2) addition de niveaux : 3 dB pour doubler permet des calculs simples ; "
         "(3) la dynamique perçue (10<super>12</super> facteur d'intensité du seuil au seuil de douleur) tient en 120 dB."),
        ('Challenge 3', 'Onde stationnaire — corde de guitare',
         "Une corde de longueur L = 65 cm est fixée aux deux extrémités. Sa fréquence fondamentale est f<sub>1</sub> = 220 Hz (note La<sub>3</sub>). Calculer la célérité de l'onde et les fréquences des harmoniques.",
         "Pour une corde fixée aux deux bouts, le mode fondamental a λ<sub>1</sub> = 2L (un fuseau, un nœud à chaque extrémité). "
         "λ<sub>1</sub> = 2 × 0,65 = 1,30 m. v = λ<sub>1</sub>·f<sub>1</sub> = 1,30 × 220 = <b>286 m/s</b>. "
         "Harmoniques : f<sub>n</sub> = n·f<sub>1</sub> avec n = 1, 2, 3, ... (corde fixée). "
         "f<sub>2</sub> = 440 Hz (octave), f<sub>3</sub> = 660 Hz, etc. "
         "Le timbre de l'instrument provient des amplitudes relatives des harmoniques (différentes pour piano, guitare, violon)."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch10():
    s = []
    s += [P('CH 10', 'ch_num'), P('Optique géométrique & Modèles de la Lumière', 'ch_title'),
          P('Lentilles minces · Relations de conjugaison · Photon', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("La <b>lumière</b> est une onde électromagnétique, se propageant à c = 3,00·10<super>8</super> m/s dans le vide.", 'def_body'),
        ("Domaine visible : λ ∈ [400 nm (violet), 800 nm (rouge)].", 'def_body'),
        ("Au-delà : UV (10–400 nm), IR (800 nm – 1 mm), micro-ondes, ondes radio (faibles f). En deçà : X, γ (très hautes f).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — La lumière')); s.append(sp(7))

    s.append(tbox([
        ("Une <b>lentille mince</b> est un milieu transparent à deux faces sphériques (ou plane et sphérique), d'épaisseur négligeable.", 'def_body'),
        ("Caractéristiques d'une lentille convergente :", 'def_body'),
        ("• Centre optique O.", 'def_body'),
        ("• Foyer objet F (où converge un faisceau parallèle après réfraction si on parcourt à rebours).", 'def_body'),
        ("• Foyer image F' (où converge un faisceau parallèle à l'axe arrivant sur la lentille).", 'def_body'),
        ("• Distance focale image f' = OF' (positive pour convergente, négative pour divergente).", 'def_body'),
        ("• <b>Vergence</b> V = 1/f' (en dioptries δ = m<super>−1</super>).", 'math'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Définition — Lentille mince')); s.append(sp(7))

    s.append(tbox([
        ("Construction de l'image B' d'un point B par 3 <b>rayons particuliers</b> :", 'def_body'),
        ("1. Rayon passant par O : non dévié.", 'def_body'),
        ("2. Rayon parallèle à l'axe : émerge en passant par F'.", 'def_body'),
        ("3. Rayon passant par F : émerge parallèle à l'axe.", 'def_body'),
        ("L'image A'B' est à l'intersection des rayons émergents.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Méthode — Construction d\'image')); s.append(sp(7))

    s.append(tbox([
        ("<b>Relation de conjugaison</b> (Descartes) pour une lentille mince :", 'def_body'),
        ("1/OA' − 1/OA = 1/f'", 'math'),
        ("avec OA et OA' algébrisés sur l'axe (sens positif = sens de propagation).", 'def_body'),
        ("<b>Grandissement</b> :", 'def_body'),
        ("γ = A'B'/AB = OA'/OA", 'math'),
        ("γ &gt; 0 : image droite. γ &lt; 0 : image renversée. |γ| &gt; 1 : agrandie ; &lt; 1 : réduite.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Théorème — Relations de conjugaison')); s.append(sp(7))

    s.append(tbox([
        ("La lumière a une <b>double nature</b> :", 'def_body'),
        ("• <b>Modèle ondulatoire</b> : onde électromagnétique de fréquence f (ou λ), explique diffraction, interférences.", 'def_body'),
        ("• <b>Modèle particulaire</b> : grains d'énergie appelés <b>photons</b>, explique effet photoélectrique, absorption discrète.", 'def_body'),
        ("<b>Énergie d'un photon</b> :  E = h · ν = h · c / λ", 'math'),
        ("avec h = 6,63·10<super>−34</super> J·s (constante de Planck), ν = f la fréquence.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Modèles ondulatoire et particulaire')); s.append(sp(7))

    s.append(tbox([
        ("Lors d'une transition entre deux niveaux d'énergie d'un atome :", 'def_body'),
        ("ΔE = E<sub>haut</sub> − E<sub>bas</sub> = h · ν<sub>photon</sub>", 'math'),
        ("• Absorption : atome reçoit un photon d'énergie ΔE et passe à un état excité.", 'def_body'),
        ("• Émission : atome désexcite et libère un photon d'énergie ΔE.", 'def_body'),
        ("D'où les <b>spectres de raies</b> caractéristiques de chaque élément (signature spectroscopique).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Transitions atomiques et spectres')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Célérité de la lumière dans le vide ?",
         "c = 3,00·10<super>8</super> m/s."),
        ('Q2', "Quelle est la longueur d'onde du visible ?",
         "400 nm (violet) à 800 nm (rouge)."),
        ('Q3', "Vergence d'une lentille de f' = 50 cm ?",
         "V = 1/0,50 = 2 dioptries."),
        ('Q4', "Relation de conjugaison ?",
         "1/OA' − 1/OA = 1/f' (lentille mince)."),
        ('Q5', "Énergie d'un photon de λ = 500 nm ?",
         "E = hc/λ = 6,63·10<super>−34</super> × 3·10<super>8</super> / 5·10<super>−7</super> ≈ 4·10<super>−19</super> J ≈ 2,5 eV."),
        ('Q6', "Vrai ou faux ? La fréquence augmente quand λ augmente.",
         "FAUX. f = c/λ : f et λ sont inverses."),
        ('Q7', "Comment construit-on un rayon passant par F sur une lentille convergente ?",
         "Il émerge parallèle à l'axe optique."),
        ('Q8', "Grandissement γ = −2 signifie ?",
         "Image renversée (γ &lt; 0) et 2 fois plus grande (|γ| = 2)."),
        ('Q9', "Identifier l'erreur : « Le photon rouge a plus d'énergie que le photon bleu ».",
         "ERREUR. Bleu a λ plus courte donc f plus grande, donc E = hf plus grande. <b>Le photon BLEU a plus d'énergie</b>."),
        ('Q10', "Quel phénomène prouve la nature particulaire de la lumière ?",
         "L'effet photoélectrique (Einstein 1905) — émission d'électrons par seuil de fréquence, indépendant de l'intensité."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Conjugaison — calcul direct',
         "Une lentille convergente f' = 20 cm. Objet placé à 30 cm devant. Position et grandissement de l'image ?",
         ["OA = −0,30 m (objet à gauche).",
          "1/OA' = 1/f' + 1/OA = 1/0,20 − 1/0,30 = (3−2)/0,60 = 1/0,60 ⟹ OA' = <b>0,60 m = 60 cm</b>.",
          "γ = OA'/OA = 0,60/(−0,30) = <b>−2</b> (renversée, agrandie 2×)."]),
        ('Exo 2', 'Loupe — image virtuelle',
         "Lentille convergente f' = 5 cm. Objet à 3 cm devant. Image ?",
         ["OA = −0,03 m.",
          "1/OA' = 1/0,05 − 1/0,03 = (3−5)/0,15 = −2/0,15.",
          "OA' = −0,075 m = −7,5 cm (à gauche de la lentille).",
          "γ = OA'/OA = −0,075/(−0,03) = <b>+2,5</b> : image droite, virtuelle, agrandie. C'est l'effet loupe."]),
        ('Exo 3', 'Construction graphique',
         "Tracer l'image d'un objet AB de 2 cm placé à 3·f' d'une lentille convergente f' = 1 cm. Décrire qualitativement.",
         ["L'objet est à 3f' (loin), au-delà de 2f'.",
          "Image entre f' et 2f' de l'autre côté, donc :",
          "Image réelle, renversée, plus petite que l'objet."]),
        ('Exo 4', 'Énergie d\'un photon',
         "Calculer l'énergie en joules et en eV d'un photon vert λ = 532 nm. (1 eV = 1,6·10<super>−19</super> J)",
         ["f = c/λ = 3·10<super>8</super>/5,32·10<super>−7</super> ≈ 5,64·10<super>14</super> Hz.",
          "E = hf = 6,63·10<super>−34</super> × 5,64·10<super>14</super> ≈ <b>3,74·10<super>−19</super> J</b>.",
          "En eV : 3,74·10<super>−19</super>/1,6·10<super>−19</super> ≈ <b>2,34 eV</b>."]),
        ('Exo 5', 'Vergence d\'un système',
         "Deux lentilles minces accolées de vergences V<sub>1</sub> = 5 δ et V<sub>2</sub> = −2 δ. Vergence totale ?",
         ["V<sub>tot</sub> = V<sub>1</sub> + V<sub>2</sub> = <b>3 δ</b> (additivité des vergences).",
          "f'<sub>tot</sub> = 1/3 ≈ 0,33 m."]),
        ('Exo 6', 'Œil et accommodation',
         "Un œil voit net à l'infini avec une vergence V = 60 δ. Pour voir à 25 cm, quelle vergence faut-il ?",
         ["Pour un objet à l'infini : 1/OA' = 1/f' = V ⟹ OA' = 1/60 m ≈ 1,67 cm (taille de l'œil).",
          "Pour OA = −0,25 m : 1/OA' − (−1/0,25) = V' ⟹ V' = V + 4 = <b>64 δ</b>.",
          "L'œil augmente sa vergence par accommodation (déformation du cristallin)."]),
        ('Exo 7', 'Transition atomique',
         "L'atome d'hydrogène passe de E<sub>3</sub> = −1,51 eV à E<sub>2</sub> = −3,40 eV. λ du photon émis ?",
         ["ΔE = E<sub>3</sub> − E<sub>2</sub> = −1,51 − (−3,40) = 1,89 eV = 3,02·10<super>−19</super> J.",
          "λ = hc/ΔE = 6,63·10<super>−34</super>·3·10<super>8</super>/3,02·10<super>−19</super> ≈ <b>658 nm</b>.",
          "C'est la raie H<sub>α</sub> (rouge) de la série de Balmer."]),
        ('Exo 8', 'Limite du visible',
         "Un photon a une énergie de 1,8 eV. Est-il visible ?",
         ["λ = hc/E = 6,63·10<super>−34</super>·3·10<super>8</super>/(1,8·1,6·10<super>−19</super>) ≈ 691 nm.",
          "Visible (entre 400 et 800 nm). C'est dans le rouge."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Démonstration de la relation de Descartes',
         "Démontrer 1/OA' − 1/OA = 1/f' en utilisant les triangles semblables.",
         "Soit A et A' positionnés sur l'axe optique, B et B' hors-axe. La lentille L est en O. "
         "Tracer le rayon BO (non dévié) : B, O, B' alignés. Donc triangles ABO et A'B'O semblables (sommets opposés en O). "
         "Rapport : AB/A'B' = OA/OA'. "
         "Tracer le rayon BF' (parallèle à l'axe avant L, passe par F' après) : B, F', et le pied de l'axe à hauteur 0 alignés. "
         "Triangles OF'I (avec I à la même hauteur que B sur la lentille) et A'F'B' semblables : OI/A'B' = OF'/F'A'. "
         "Or OI = AB (rayon parallèle conservé sur le diamètre de la lentille). "
         "Donc AB/A'B' = f'/(OA' − f'). "
         "Égalité : OA/OA' = f'/(OA' − f'). Réarrangement : OA·(OA' − f') = OA'·f'. "
         "OA·OA' − OA·f' = OA'·f' ⟹ OA·OA' = f'·(OA + OA') ⟹ 1/f' = (OA + OA')/(OA·OA') = 1/OA' + 1/OA. "
         "Avec convention algébrique (OA &lt; 0, OA' &gt; 0) : <b>1/OA' − 1/OA = 1/f'</b> ✓."),
        ('Challenge 2', 'Effet photoélectrique',
         "Le seuil photoélectrique du sodium est ν<sub>0</sub> = 5,5·10<super>14</super> Hz. La lumière incidente est à λ = 400 nm. L'effet a-t-il lieu ? Si oui, énergie cinétique max des électrons ?",
         "ν<sub>lumière</sub> = c/λ = 3·10<super>8</super>/4·10<super>−7</super> = 7,5·10<super>14</super> Hz &gt; ν<sub>0</sub> ✓. "
         "Effet possible. Travail d'extraction : W = h·ν<sub>0</sub> = 6,63·10<super>−34</super> × 5,5·10<super>14</super> ≈ 3,65·10<super>−19</super> J ≈ 2,28 eV. "
         "Relation d'Einstein : E<sub>c,max</sub> = h·ν − W = 6,63·10<super>−34</super>·(7,5 − 5,5)·10<super>14</super> "
         "= 6,63·10<super>−34</super>·2·10<super>14</super> ≈ <b>1,33·10<super>−19</super> J ≈ 0,83 eV</b>. "
         "Remarquable : E<sub>c</sub> dépend de la <i>fréquence</i>, pas de l'intensité — incompatible avec un modèle purement ondulatoire."),
        ('Challenge 3', 'Limite des modèles classiques',
         "Citer une expérience qui ne s'explique que par le modèle ondulatoire de la lumière, et une expérience qui exige le modèle particulaire. Que peut-on conclure ?",
         "(a) Modèle ondulatoire indispensable : <b>diffraction</b> (fentes de Young, traversée d'un trou). "
         "Les franges d'interférence (alternance constructive/destructive) sont caractéristiques de l'addition d'amplitudes complexes — impensable pour des particules classiques. "
         "(b) Modèle particulaire indispensable : <b>effet photoélectrique</b> (Einstein 1905) et <b>effet Compton</b> (1923, diffusion de photons par électrons). "
         "Énergie cinétique des photoélectrons dépend de la fréquence (pas de l'intensité) — impensable pour une onde classique. "
         "<b>Conclusion :</b> dualité onde-corpuscule. La lumière n'est ni « onde » ni « particule » au sens classique. C'est un objet quantique dont les manifestations dépendent de l'expérience. "
         "Cette dualité est universelle (de Broglie) — vaut aussi pour les électrons (diffraction d'électrons), atomes, neutrons."),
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
    render_chapter('CH08_Energie_Electrique.pdf', 8, 'Énergie Électrique',          build_ch08)
    render_chapter('CH09_Ondes_Mecaniques.pdf',   9, 'Ondes Mécaniques',            build_ch09)
    render_chapter('CH10_Optique_Lumiere.pdf',   10, 'Optique et Lumière',          build_ch10)
