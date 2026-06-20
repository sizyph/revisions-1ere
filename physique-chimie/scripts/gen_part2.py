#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH04 — Synthèse organique, CH05 — Fluides statique, CH06 — Newton, CH07 — Énergie mécanique."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from reportlab.platypus import KeepTogether


def build_ch04():
    s = []
    s += [P('CH 04', 'ch_num'), P('Synthèse Organique', 'ch_title'),
          P('Familles · Nomenclature · Mécanismes · Rendement', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Une <b>molécule organique</b> est constituée principalement de C et H, et éventuellement O, N, S, halogènes.", 'def_body'),
        ("Représentations :", 'def_body'),
        ("• <b>Formule brute</b> : C<sub>n</sub>H<sub>m</sub>O<sub>p</sub>... (proportions globales).", 'def_body'),
        ("• <b>Formule semi-développée</b> : CH<sub>3</sub>—CH<sub>2</sub>—OH.", 'def_body'),
        ("• <b>Formule topologique</b> : zigzag, sommets = C, atomes H sur C implicites.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Molécules organiques et représentations')); s.append(sp(7))

    s.append(tbox([
        ("Une <b>chaîne carbonée</b> est l'enchaînement d'atomes de C. <b>Squelette carboné</b> = chaîne + insaturations.", 'def_body'),
        ("Une chaîne est <b>linéaire</b>, <b>ramifiée</b> ou <b>cyclique</b>.", 'def_body'),
        ("Insaturation : présence d'une double ou triple liaison, ou d'un cycle.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Squelette carboné')); s.append(sp(7))

    s.append(tbox([
        ("<b>Groupe caractéristique</b> = atome ou groupe d'atomes qui définit une famille fonctionnelle.", 'def_body'),
        ("Familles principales (1ère spé) :", 'def_body'),
        ("• <b>Alcane</b> : C<sub>n</sub>H<sub>2n+2</sub>, simple liaisons C—C, C—H.", 'def_body'),
        ("• <b>Alcène</b> : C=C (insaturation). Suffixe -ène.", 'def_body'),
        ("• <b>Alcool</b> : R—OH. Suffixe -ol.", 'def_body'),
        ("• <b>Aldéhyde</b> : R—CHO (carbonyle terminal). Suffixe -al.", 'def_body'),
        ("• <b>Cétone</b> : R—CO—R' (carbonyle interne). Suffixe -one.", 'def_body'),
        ("• <b>Acide carboxylique</b> : R—COOH. Suffixe -oïque.", 'def_body'),
        ("• <b>Ester</b> : R—COO—R'. Suffixe -oate.", 'def_body'),
        ("• <b>Amine</b> : R—NH<sub>2</sub> (primaire), R<sub>2</sub>—NH, R<sub>3</sub>—N.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Familles fonctionnelles')); s.append(sp(7))

    s.append(tbox([
        ("<b>Nomenclature</b> :", 'def_body'),
        ("1. Identifier la chaîne carbonée la plus longue contenant le groupe caractéristique principal.", 'def_body'),
        ("2. Numéroter pour donner l'indice le plus petit au groupe caractéristique.", 'def_body'),
        ("3. Nommer les ramifications avec position et préfixe (méthyl, éthyl, ...).", 'def_body'),
        ("4. Assembler : préfixes-radical-suffixe. Ex : 3-méthylbutan-2-ol.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Nomenclature systématique')); s.append(sp(7))

    s.append(tbox([
        ("Une <b>synthèse</b> transforme des réactifs en un produit voulu.", 'def_body'),
        ("Étapes : réaction → traitement → purification (distillation, recristallisation, extraction) → identification (CCM, spectroscopie).", 'def_body'),
        ("<b>Rendement</b> : <b>η = n<sub>obtenu</sub> / n<sub>théorique</sub></b>, exprimé en %.", 'math'),
        ("n<sub>théorique</sub> = avancement maximal (réactif limitant) × coeff stoechio. du produit.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Synthèse et rendement')); s.append(sp(7))

    s.append(tbox([
        ("Un <b>mécanisme réactionnel</b> décrit le mouvement des électrons par <b>flèches courbes</b>.", 'def_body'),
        ("• Site <b>donneur d'électrons</b> (nucléophile) : doublet non-liant, doublet π, charge négative.", 'def_body'),
        ("• Site <b>accepteur d'électrons</b> (électrophile) : atome appauvri en électrons (δ<super>+</super>), charge positive.", 'def_body'),
        ("La flèche part du donneur vers l'accepteur (par convention).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Mécanisme réactionnel')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Formule brute de l'éthanol ?",
         "C<sub>2</sub>H<sub>6</sub>O (ou C<sub>2</sub>H<sub>5</sub>OH en semi-développée)."),
        ('Q2', "Vrai ou faux ? Tous les alcanes ont la formule C<sub>n</sub>H<sub>2n+2</sub>.",
         "VRAI (alcanes acycliques saturés)."),
        ('Q3', "Groupe caractéristique d'un acide carboxylique ?",
         "—COOH."),
        ('Q4', "Différence entre aldéhyde et cétone ?",
         "Aldéhyde : carbonyle <b>en bout</b> de chaîne (R—CHO). Cétone : carbonyle <b>interne</b> (R—CO—R')."),
        ('Q5', "Nommer CH<sub>3</sub>—CH(OH)—CH<sub>3</sub>.",
         "Propan-2-ol (le OH est en position 2)."),
        ('Q6', "Si la synthèse donne 50 mol de produit pour un x<sub>max</sub> = 80 mol, quel est le rendement ?",
         "η = 50/80 = 62,5 %."),
        ('Q7', "Vrai ou faux ? La distillation sépare deux liquides de températures d'ébullition différentes.",
         "VRAI. C'est la base de la distillation fractionnée."),
        ('Q8', "Que voit-on en chromatographie sur couche mince (CCM) ?",
         "Des taches migrent à des hauteurs différentes selon leur polarité et leur affinité avec phase fixe/mobile."),
        ('Q9', "Identifier la fonction : R—COO—R'.",
         "Ester (acide carboxylique estérifié)."),
        ('Q10', "Que représente une flèche courbe en mécanisme réactionnel ?",
         "Mouvement d'une paire d'électrons (du donneur vers l'accepteur)."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Nomenclature',
         "Nommer : (a) CH<sub>3</sub>—CH<sub>2</sub>—CH<sub>2</sub>—CHO ; (b) CH<sub>3</sub>—CH(CH<sub>3</sub>)—COOH.",
         ["(a) <b>Butanal</b> (4 C, aldéhyde).",
          "(b) <b>Acide 2-méthylpropanoïque</b>."]),
        ('Exo 2', 'Identification de famille',
         "Identifier la famille de : (a) CH<sub>3</sub>—CO—CH<sub>3</sub> ; (b) CH<sub>3</sub>—CH<sub>2</sub>—NH<sub>2</sub> ; (c) HCOO—CH<sub>3</sub>.",
         ["(a) <b>Cétone</b> (propanone, acétone).",
          "(b) <b>Amine primaire</b> (éthanamine, éthylamine).",
          "(c) <b>Ester</b> (méthanoate de méthyle)."]),
        ('Exo 3', 'Calcul de rendement',
         "Synthèse de l'aspirine : à partir de 5,00 g d'acide salicylique (M = 138 g/mol) avec excès d'anhydride acétique, on récupère 4,50 g d'aspirine (M = 180 g/mol). Calculer le rendement.",
         ["n(salicylique) = 5,00 / 138 = 0,0362 mol.",
          "n<sub>théorique</sub>(aspirine) = 0,0362 mol (stoechio 1:1, salicylique limitant).",
          "m<sub>théorique</sub> = 0,0362 × 180 = 6,52 g.",
          "η = 4,50 / 6,52 ≈ <b>69 %</b>."]),
        ('Exo 4', 'Représentation topologique',
         "Dessiner la formule topologique de l'hexan-2-one : CH<sub>3</sub>—CO—CH<sub>2</sub>—CH<sub>2</sub>—CH<sub>2</sub>—CH<sub>3</sub>.",
         ["Chaîne en zigzag de 6 sommets. À la position 2 : =O (cétone).",
          "Les H sur C sont implicites. Schéma : six carbones avec un O en double liaison sur le 2e."]),
        ('Exo 5', 'Isomérie de constitution',
         "Combien d'isomères de constitution pour C<sub>4</sub>H<sub>10</sub>O alcool ?",
         ["Squelettes : chaîne droite C—C—C—C ou ramifiée C—C(—C)—C.",
          "Positions de —OH : pour chaque squelette, plusieurs positions.",
          "<b>4 isomères</b> : butan-1-ol, butan-2-ol, 2-méthylpropan-1-ol, 2-méthylpropan-2-ol."]),
        ('Exo 6', 'Modification du groupe vs squelette',
         "Indiquer si la transformation modifie le squelette ou le groupe caractéristique : (a) éthanol → éthanal ; (b) éthène → éthane ; (c) butan-1-ol → butan-2-ol.",
         ["(a) Modification du <b>groupe</b> (−OH → −CHO, squelette inchangé).",
          "(b) Modification du <b>squelette</b> (insaturation supprimée).",
          "(c) Modification du <b>groupe</b> (déplacement de la position de —OH)."]),
        ('Exo 7', 'Mécanisme — flèches courbes',
         "Identifier nucléophile et électrophile dans : HO<super>−</super> + CH<sub>3</sub>—Br → CH<sub>3</sub>—OH + Br<super>−</super>.",
         ["HO<super>−</super> : charge − et doublet NL → <b>nucléophile (donneur)</b>.",
          "C dans CH<sub>3</sub>—Br : δ<super>+</super> car Br plus électronégatif → <b>électrophile (accepteur)</b>.",
          "Flèche : HO<super>−</super> → C ; flèche : liaison C—Br → Br (le Br part avec le doublet)."]),
        ('Exo 8', 'Synthèse en plusieurs étapes',
         "Décrire les étapes pour synthétiser l'éthanoate d'éthyle à partir d'éthanol et d'acide éthanoïque.",
         ["Réaction d'estérification : CH<sub>3</sub>COOH + CH<sub>3</sub>CH<sub>2</sub>OH ⇄ CH<sub>3</sub>COO—CH<sub>2</sub>CH<sub>3</sub> + H<sub>2</sub>O.",
          "Conditions : chauffage à reflux, catalyseur H<sub>2</sub>SO<sub>4</sub>.",
          "Limitations : équilibre (rendement ≤ 67 %). Améliorations : excès d'un réactif, élimination de l'eau.",
          "Purification : distillation, extraction."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Mécanisme de l\'estérification (anticipation Terminale)',
         "L'estérification entre un acide et un alcool est une substitution avec catalyse acide. Expliquer les rôles du proton H<super>+</super> et identifier les étapes du mécanisme.",
         "1) Protonation du carbonyle : H<super>+</super> rend le carbone plus électrophile (resonance avec O<super>+</super>=C). "
         "2) Attaque nucléophile de l'OH de l'alcool sur le carbone activé. "
         "3) Échange de H entre OH protoné et alcool — intermédiaire tétraédrique. "
         "4) Départ de H<sub>2</sub>O (déshydratation). "
         "5) Déprotonation finale pour régénérer le catalyseur. "
         "Le H<super>+</super> est <b>catalyseur</b> : régénéré, donc en quantité substoechiométrique."),
        ('Challenge 2', 'Rendement et équilibre',
         "L'estérification est limitée par l'équilibre. À l'équilibre, K = [ester][H<sub>2</sub>O]/([acide][alcool]) ≈ 4. Si on part de 1 mol acide + 1 mol alcool, calculer x<sub>éq</sub>.",
         "Tableau : à x<sub>éq</sub>, [acide] = [alcool] = 1−x, [ester] = [H<sub>2</sub>O] = x. "
         "K = x<super>2</super>/(1−x)<super>2</super> = 4 ⟹ x/(1−x) = 2 ⟹ x = 2/3. "
         "Rendement = 2/3 ≈ <b>67 %</b>. Pour augmenter : excès d'un réactif, ou élimination de l'eau (déplacement vers la droite par principe de Le Chatelier)."),
        ('Challenge 3', 'Stéréoisomérie Z/E',
         "L'acide butén-2-oïque possède 2 stéréoisomères Z/E. Définir, dessiner, et expliquer leur différence physique observable.",
         "Z (zusammen, « ensemble ») : groupes prioritaires du même côté de la C=C. "
         "E (entgegen, « opposé ») : groupes prioritaires opposés. "
         "Ici : C<sub>1</sub> porte —COOH (prioritaire vs —H), C<sub>2</sub> porte —CH<sub>3</sub> (prioritaire vs —H). "
         "Z : —COOH et —CH<sub>3</sub> du même côté (acide isocrotonique). "
         "E : opposés (acide crotonique). "
         "Différence : températures d'ébullition (E plus stable, plus linéaire), réactivité différente, propriétés biologiques distinctes."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch05():
    s = []
    s += [P('CH 05', 'ch_num'), P('Description Statique des Fluides', 'ch_title'),
          P('Pression · Gaz parfaits · Hydrostatique · Archimède', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Un <b>fluide</b> est un système qui se déforme continûment sous l'action d'une force tangentielle.", 'def_body'),
        ("Englobe les <b>liquides</b> (volume défini, peu compressibles) et les <b>gaz</b> (volume du contenant, compressibles).", 'def_body'),
        ("La <b>masse volumique</b> ρ = m/V (unité kg/m³). Eau : ρ ≈ 1000 kg/m³. Air : ρ ≈ 1,2 kg/m³ à 20 °C.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Fluide et masse volumique')); s.append(sp(7))

    s.append(tbox([
        ("La <b>pression</b> P (Pa = N/m²) en un point d'un fluide est la force pressante par unité de surface.", 'def_body'),
        ("F = P · S  (force normale à la surface)", 'math'),
        ("Unités usuelles : 1 bar = 10<super>5</super> Pa, 1 atm ≈ 1,013·10<super>5</super> Pa, 1 mmHg ≈ 133 Pa.", 'def_body'),
        ("La pression est <b>isotrope</b> : en un point, elle s'exerce dans toutes les directions.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Définition de la pression')); s.append(sp(7))

    s.append(tbox([
        ("Un <b>gaz parfait</b> obéit à la loi PV = nRT, avec :", 'def_body'),
        ("P (Pa), V (m³), n (mol), R = 8,314 J·K<super>−1</super>·mol<super>−1</super>, T (K).", 'def_body'),
        ("Hypothèses : molécules ponctuelles, sans interaction (hors chocs élastiques), volume du gaz = volume disponible.", 'def_body'),
        ("Conséquences :", 'def_body'),
        ("• À T fixé : PV = cte (Boyle-Mariotte).", 'def_body'),
        ("• À P fixé : V/T = cte (Charles).", 'def_body'),
        ("• À V fixé : P/T = cte (Gay-Lussac).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Loi des gaz parfaits')); s.append(sp(7))

    s.append(tbox([
        ("Dans un <b>liquide incompressible au repos</b>, la pression dépend de la profondeur :", 'def_body'),
        ("<b>Loi de la statique des fluides</b> :  P(z<sub>2</sub>) − P(z<sub>1</sub>) = ρ·g·(z<sub>1</sub> − z<sub>2</sub>)", 'math'),
        ("avec z mesuré vers le haut. Plus on descend (z diminue), plus P augmente.", 'def_body'),
        ("Forme pratique :  P<sub>fond</sub> = P<sub>surface</sub> + ρ·g·h, où h = profondeur.", 'math'),
        ("À 10 m sous l'eau : ΔP = 1000 × 10 × 10 = 1·10<super>5</super> Pa = 1 bar.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Théorème — Statique des fluides incompressibles')); s.append(sp(7))

    s.append(tbox([
        ("<b>Principe de Pascal</b> : toute variation de pression appliquée en un point d'un fluide se transmet intégralement dans tout le fluide.", 'def_body'),
        ("Application : presse hydraulique. F<sub>1</sub>/S<sub>1</sub> = F<sub>2</sub>/S<sub>2</sub> ⟹ F<sub>2</sub> = F<sub>1</sub>·(S<sub>2</sub>/S<sub>1</sub>).", 'math'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Principe de Pascal')); s.append(sp(7))

    s.append(tbox([
        ("<b>Poussée d'Archimède</b> : tout corps immergé subit, de la part du fluide, une force verticale dirigée vers le haut, égale au poids du fluide déplacé.", 'def_body'),
        ("Π = ρ<sub>fluide</sub> · V<sub>immergé</sub> · g", 'math'),
        ("Le corps flotte si Π ≥ poids, coule sinon.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Théorème — Poussée d\'Archimède')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Unité SI de la pression ?",
         "Pascal (Pa) = N/m² = kg·m<super>−1</super>·s<super>−2</super>."),
        ('Q2', "Vrai ou faux ? La pression dans un fluide en équilibre ne dépend pas de la direction.",
         "VRAI. La pression est <b>isotrope</b> en un point donné."),
        ('Q3', "ΔP entre la surface et 5 m sous l'eau (ρ = 1000 kg/m³) ?",
         "ΔP = ρgh = 1000 × 10 × 5 = 50 000 Pa = 0,5 bar."),
        ('Q4', "Comment varie V d'un gaz parfait quand T double (P fixé) ?",
         "V double (loi de Charles)."),
        ('Q5', "Une presse hydraulique multiplie la force par 100. Que fait-elle au déplacement ?",
         "Le déplacement est divisé par 100 (conservation du travail)."),
        ('Q6', "Vrai ou faux ? Un corps flotte si sa masse volumique est plus faible que celle du fluide.",
         "VRAI. Sinon il coule."),
        ('Q7', "Pression à 100 m sous l'eau (en bar) ?",
         "ΔP = 10 bar, P<sub>totale</sub> ≈ 11 bar (1 bar atmosphérique + 10 bar)."),
        ('Q8', "Que vaut R en J/(K·mol) ?",
         "R = 8,314 J·K<super>−1</super>·mol<super>−1</super>."),
        ('Q9', "Identifier l'erreur : « PV = nRT avec T en °C ».",
         "ERREUR. T doit être en <b>kelvins</b> (K = °C + 273,15)."),
        ('Q10', "Pourquoi un bateau en acier (ρ &gt; ρ<sub>eau</sub>) flotte-t-il ?",
         "La forme creuse fait que ρ moyenne (acier + air intérieur) &lt; ρ<sub>eau</sub>. Poussée &gt; poids."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Calcul de pression',
         "Un pneu de voiture supporte 4500 N sur une surface de contact de 200 cm². Calculer la pression.",
         ["S = 200·10<super>−4</super> m² = 0,02 m².",
          "P = F/S = 4500 / 0,02 = <b>2,25·10<super>5</super> Pa = 2,25 bar</b>."]),
        ('Exo 2', 'Loi de Boyle-Mariotte',
         "Un piston enferme 2,0 L de gaz à 1,0 bar. On le comprime à 0,5 L (T constante). Nouvelle pression ?",
         ["PV = cte ⟹ P<sub>1</sub>V<sub>1</sub> = P<sub>2</sub>V<sub>2</sub>.",
          "P<sub>2</sub> = 1,0 × 2,0 / 0,5 = <b>4,0 bar</b>."]),
        ('Exo 3', 'Statique des fluides',
         "Calculer la pression au fond d'une piscine de 3,0 m de profondeur si la pression atmosphérique vaut 1,013·10<super>5</super> Pa.",
         ["P<sub>fond</sub> = P<sub>atm</sub> + ρgh = 1,013·10<super>5</super> + 1000 × 9,81 × 3,0",
          "≈ 1,013·10<super>5</super> + 2,94·10<super>4</super> ≈ <b>1,31·10<super>5</super> Pa</b>."]),
        ('Exo 4', 'Loi des gaz parfaits',
         "Un récipient de 10 L contient 0,5 mol de gaz à 27 °C. Calculer P.",
         ["T = 300 K. V = 0,01 m³.",
          "P = nRT/V = 0,5 × 8,314 × 300 / 0,01 = <b>1,25·10<super>5</super> Pa ≈ 1,25 bar</b>."]),
        ('Exo 5', 'Presse hydraulique',
         "Petit piston S<sub>1</sub> = 10 cm², grand piston S<sub>2</sub> = 500 cm². Quelle force minimale en S<sub>1</sub> pour soulever 1000 kg en S<sub>2</sub> ? Déplacements ?",
         ["F<sub>2</sub> = m·g = 9810 N.",
          "F<sub>1</sub> = F<sub>2</sub>·S<sub>1</sub>/S<sub>2</sub> = 9810 × 10/500 = <b>196 N</b>.",
          "Si S<sub>2</sub> monte de 1 cm, S<sub>1</sub> descend de 50 cm (conservation du volume)."]),
        ('Exo 6', 'Poussée d\'Archimède',
         "Un cube de 10 cm de côté (ρ = 800 kg/m³) est plongé dans l'eau. Flotte-t-il ? Si oui, quelle fraction immergée ?",
         ["V<sub>cube</sub> = 10<super>−3</super> m³. Poids = 800 × 10<super>−3</super> × 9,81 ≈ 7,85 N.",
          "À l'équilibre flottant : Π = poids ⟹ ρ<sub>eau</sub>·V<sub>imm</sub>·g = m·g.",
          "V<sub>imm</sub>/V<sub>cube</sub> = ρ<sub>cube</sub>/ρ<sub>eau</sub> = 800/1000 = <b>80 % immergé</b>."]),
        ('Exo 7', 'Compressibilité — comparaison',
         "Pourquoi la statique des fluides ne s'applique-t-elle pas directement à l'atmosphère ?",
         ["L'air est <b>compressible</b> : ρ dépend fortement de P (et donc de l'altitude z).",
          "P(z) suit une loi exponentielle décroissante, pas linéaire.",
          "Approximation pour h faible : P ≈ P<sub>0</sub> − ρ<sub>0</sub>·g·h (acceptable sur quelques mètres)."]),
        ('Exo 8', 'Sous-marin',
         "Un sous-marin doit résister à une pression P = 50 bar. Profondeur maximale possible (eau de mer ρ = 1025 kg/m³) ?",
         ["P<sub>totale</sub> = P<sub>atm</sub> + ρgh ≈ ρgh (en négligeant P<sub>atm</sub> ≈ 1 bar).",
          "h = P/(ρg) = 50·10<super>5</super> / (1025 × 9,81) ≈ <b>497 m</b>."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Démonstration de la statique des fluides',
         "Démontrer la relation P(z<sub>2</sub>) − P(z<sub>1</sub>) = ρg(z<sub>1</sub> − z<sub>2</sub>) pour un fluide incompressible au repos en considérant une tranche infinitésimale.",
         "Considérer une tranche cylindrique de fluide entre z et z+dz, section S, masse dm = ρ·S·dz. "
         "Bilan des forces verticales à l'équilibre : "
         "• Poids vers le bas : dm·g = ρ·S·dz·g. "
         "• Pression à la base (vers le haut) : P(z)·S. "
         "• Pression au sommet (vers le bas) : P(z+dz)·S. "
         "Équilibre : P(z)·S − P(z+dz)·S − ρ·S·dz·g = 0. "
         "Divisant par S et passant à la limite : dP/dz = −ρ·g. "
         "Intégration entre z<sub>1</sub> et z<sub>2</sub> : P(z<sub>2</sub>) − P(z<sub>1</sub>) = −ρg(z<sub>2</sub> − z<sub>1</sub>) = ρg(z<sub>1</sub> − z<sub>2</sub>) ✓."),
        ('Challenge 2', 'Atmosphère isotherme (anticipation Sup)',
         "Démontrer que pour une atmosphère isotherme de gaz parfait, la pression suit P(z) = P<sub>0</sub>·exp(−Mgz/RT). Estimer la « hauteur caractéristique » à T = 273 K (M(air) ≈ 29 g/mol).",
         "Statique : dP/dz = −ρ·g. Gaz parfait : ρ = PM/(RT). "
         "Donc dP/dz = −P·Mg/(RT). EDO linéaire à variables séparables : "
         "dP/P = −(Mg/RT)·dz ⟹ ln(P/P<sub>0</sub>) = −Mgz/RT ⟹ P(z) = P<sub>0</sub>·exp(−z/H). "
         "Hauteur caractéristique H = RT/(Mg) = 8,314·273/(0,029·9,81) ≈ <b>8000 m</b> (≈ 8 km). "
         "À H, la pression a chuté d'un facteur 1/e ≈ 37 %."),
        ('Challenge 3', 'Iceberg — fraction émergée',
         "Un iceberg flotte sur l'océan. ρ<sub>glace</sub> = 917 kg/m³, ρ<sub>eau de mer</sub> = 1025 kg/m³. Quelle fraction du volume émerge ?",
         "À l'équilibre flottant : ρ<sub>eau</sub>·V<sub>imm</sub>·g = ρ<sub>glace</sub>·V<sub>tot</sub>·g (poids = poussée). "
         "V<sub>imm</sub>/V<sub>tot</sub> = ρ<sub>glace</sub>/ρ<sub>eau</sub> = 917/1025 ≈ 0,895. "
         "Fraction émergée : 1 − 0,895 = <b>10,5 %</b>. "
         "« 90 % de l'iceberg est sous l'eau » — c'est ce qui rend les icebergs si dangereux pour la navigation."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch06():
    s = []
    s += [P('CH 06', 'ch_num'), P('Mouvement et Lois de Newton', 'ch_title'),
          P('Cinématique · Référentiel · 3 lois de Newton · PFD', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Un <b>référentiel</b> est un solide de référence muni d'une horloge. Décrire un mouvement nécessite de préciser le référentiel.", 'def_body'),
        ("Référentiels usuels :", 'def_body'),
        ("• <b>Terrestre</b> : lié à la Terre (galiléen pour des expériences courtes).", 'def_body'),
        ("• <b>Géocentrique</b> : centré sur la Terre, axes vers étoiles fixes (galiléen sur la durée d'une révolution lunaire).", 'def_body'),
        ("• <b>Héliocentrique</b> : centré sur le Soleil (galiléen sur des siècles).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Référentiel')); s.append(sp(7))

    s.append(tbox([
        ("La <b>position</b> d'un point M est décrite par le vecteur OM(t).", 'def_body'),
        ("<b>Vitesse</b> :  v = dOM/dt  (vecteur tangent à la trajectoire).", 'math'),
        ("<b>Accélération</b> :  a = dv/dt = d²OM/dt²  (vecteur).", 'math'),
        ("En coordonnées cartésiennes : v(v<sub>x</sub>, v<sub>y</sub>, v<sub>z</sub>) avec v<sub>x</sub> = dx/dt, etc.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Cinématique — Vitesse et accélération')); s.append(sp(7))

    s.append(tbox([
        ("<b>1ère loi (principe d'inertie)</b> : dans un référentiel galiléen, tout corps soumis à des forces qui se compensent (ou aucune force) est :", 'def_body'),
        ("• soit au repos, soit en mouvement rectiligne uniforme (MRU).", 'def_body'),
        ("Réciproquement : si un corps n'est pas en MRU ou au repos, la somme des forces n'est pas nulle.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Première loi de Newton')); s.append(sp(7))

    s.append(tbox([
        ("<b>2ème loi (PFD, Principe Fondamental de la Dynamique)</b> : dans un référentiel galiléen,", 'def_body'),
        ("Σ F<sub>ext</sub> = m · a", 'math'),
        ("La somme vectorielle des forces extérieures appliquées au système est égale au produit de la masse par l'accélération.", 'def_body'),
        ("Conséquences :", 'def_body'),
        ("• L'accélération a la direction et le sens de la résultante des forces.", 'def_body'),
        ("• Si Σ F = 0 ⟹ a = 0 ⟹ MRU ou repos (retrouve la 1ère loi).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Théorème — Deuxième loi de Newton')); s.append(sp(7))

    s.append(tbox([
        ("<b>3ème loi (action-réaction)</b> : si A exerce une force F<sub>A→B</sub> sur B, alors B exerce simultanément sur A une force F<sub>B→A</sub> :", 'def_body'),
        ("F<sub>B→A</sub> = −F<sub>A→B</sub>", 'math'),
        ("Les deux forces ont même intensité, même droite d'action, sens opposés, mais s'appliquent sur des corps différents.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Troisième loi de Newton')); s.append(sp(7))

    s.append(tbox([
        ("Forces usuelles en mécanique :", 'def_body'),
        ("• <b>Poids</b> P = m·g (vertical, vers le bas, g ≈ 9,8 m·s<super>−2</super>).", 'def_body'),
        ("• <b>Réaction du support</b> R (perpendiculaire à la surface).", 'def_body'),
        ("• <b>Frottement solide</b> f (parallèle à la surface, sens opposé au mouvement).", 'def_body'),
        ("• <b>Tension d'un fil</b> T (le long du fil, vers le point d'attache).", 'def_body'),
        ("• <b>Force électrique</b> F = qE.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Forces usuelles')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Énoncer la 2ème loi de Newton.",
         "Σ F<sub>ext</sub> = m · a (dans un référentiel galiléen)."),
        ('Q2', "Vrai ou faux ? Un corps en mouvement rectiligne uniforme a une accélération nulle.",
         "VRAI. v constante ⟹ dv/dt = 0 = a."),
        ('Q3', "Quelle est l'unité de la force au SI ?",
         "Le newton (N) = kg·m·s<super>−2</super>."),
        ('Q4', "Vrai ou faux ? Action et réaction se compensent.",
         "FAUX. Elles s'appliquent à des <b>corps différents</b>, donc ne se compensent jamais (sur un même corps)."),
        ('Q5', "Que vaut le poids d'un objet de 5 kg sur Terre ?",
         "P = mg = 5 × 9,8 ≈ 49 N."),
        ('Q6', "Vrai ou faux ? Le référentiel terrestre est exactement galiléen.",
         "FAUX. Il est galiléen <b>approximatif</b> sur des durées courtes (la Terre tourne)."),
        ('Q7', "Vecteur accélération en chute libre (sans frottements) ?",
         "a = g (vertical descendant, ≈ 9,8 m·s<super>−2</super>)."),
        ('Q8', "Si Σ F = 5 N sur un corps de 2 kg, que vaut a ?",
         "a = F/m = 2,5 m·s<super>−2</super>."),
        ('Q9', "Identifier l'erreur : « Pour un mobile à v constante, il n'y a pas de force ».",
         "ERREUR. v constante = MRU ⟹ Σ F = 0 ⟹ pas de force RÉSULTANTE. Il peut y avoir plusieurs forces qui se compensent."),
        ('Q10', "Composantes du poids sur un plan incliné d'angle α (par rapport à l'horizontale) ?",
         "P<sub>//</sub> = mg sin α (le long de la pente, vers le bas). P<sub>⊥</sub> = mg cos α (normale)."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Bilan des forces — objet sur sol horizontal',
         "Un livre de 1 kg posé sur une table. Faire le bilan et calculer la réaction R.",
         ["Forces : poids P = mg (vertical, vers le bas) et réaction R (vertical, vers le haut).",
          "Repos ⟹ Σ F = 0 ⟹ R = P = 1 × 9,8 = <b>9,8 N</b>."]),
        ('Exo 2', 'Plan incliné sans frottement',
         "Un solide de masse m = 2 kg sur plan incliné α = 30° sans frottement. Calculer a.",
         ["Forces : poids P = mg, réaction R ⊥ plan.",
          "Projection // plan : −mg sin α = m·a ⟹ a = −g sin α = −4,9 m·s<super>−2</super>.",
          "Le solide accélère vers le bas du plan."]),
        ('Exo 3', 'Force de tension',
         "Un objet de 5 kg suspendu à un fil. Tension du fil au repos ?",
         ["Repos : Σ F = 0 ⟹ T = mg = 5 × 9,8 = <b>49 N</b>."]),
        ('Exo 4', 'Action-réaction',
         "Identifier le couple action-réaction de la force exercée par la Terre sur la Lune.",
         ["Force Terre → Lune : attraction gravitationnelle.",
          "Couple : Force Lune → Terre, de même intensité, sens opposé, sur la droite Terre-Lune.",
          "C'est cette force qui cause les marées."]),
        ('Exo 5', 'Mouvement à vitesse constante',
         "Une voiture roule à 90 km/h sur autoroute, vitesse constante. Que vaut Σ F ?",
         ["v constante ⟹ a = 0 ⟹ Σ F = 0.",
          "Cela signifie : poussée moteur = frottements air + sol (compensation)."]),
        ('Exo 6', 'Chute libre',
         "Une balle lâchée à h = 20 m. Temps de chute et vitesse au sol (g = 10 m·s<super>−2</super>) ?",
         ["a = g, v<sub>0</sub> = 0. v(t) = gt. h = ½gt².",
          "t = √(2h/g) = √4 = <b>2 s</b>. v = gt = <b>20 m/s</b> ≈ 72 km/h."]),
        ('Exo 7', 'Mouvement parabolique',
         "Tir oblique : v<sub>0</sub> = 20 m/s à 45° au-dessus de l'horizontale. Calculer portée et hauteur max (g = 10).",
         ["v<sub>0x</sub> = v<sub>0y</sub> = 20·√2/2 = 14,1 m/s.",
          "Hauteur max : v<sub>0y</sub>²/(2g) = 200/20 = <b>10 m</b>.",
          "Portée : 2v<sub>0x</sub>·v<sub>0y</sub>/g = 2·14,1²/10 ≈ <b>40 m</b>."]),
        ('Exo 8', 'Force de frottement',
         "Un solide glisse sur un plan horizontal avec frottement f = 5 N, m = 2 kg, v<sub>0</sub> = 10 m/s. Distance d'arrêt ?",
         ["a = −f/m = −2,5 m·s<super>−2</super>.",
          "v² = v<sub>0</sub>² + 2a·d (au repos v=0).",
          "d = v<sub>0</sub>²/(2|a|) = 100/5 = <b>20 m</b>."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Mouvement circulaire uniforme',
         "Un satellite en orbite circulaire à vitesse constante v. Montrer que l'accélération vaut a = v²/R, dirigée vers le centre. En déduire la force gravitationnelle nécessaire.",
         "En MCU, le vecteur v change de direction (mais pas de norme). En coordonnées polaires, position OM = R·u<sub>r</sub>. "
         "v = dOM/dt = R·dω/dt·u<sub>θ</sub> = v·u<sub>θ</sub> (avec v = R·ω). "
         "a = dv/dt = v·dω/dt·(−u<sub>r</sub>) (la base tourne) = −v·ω·u<sub>r</sub> = −(v²/R)·u<sub>r</sub>. "
         "<b>Accélération centripète a = v²/R</b>, dirigée vers le centre. "
         "Force nécessaire : F = m·v²/R, ici gravitationnelle, F = GMm/R². "
         "Égalisation : v² = GM/R ⟹ <b>v = √(GM/R)</b> (vitesse orbitale)."),
        ('Challenge 2', 'Loi de gravitation universelle',
         "Newton : F = G·m<sub>1</sub>·m<sub>2</sub>/r². À partir de la 3ème loi de Kepler T² = (4π²/GM)·a³, déterminer la masse du Soleil sachant que la Terre a T = 365 jours et a = 1,5·10<super>11</super> m.",
         "M<sub>Soleil</sub> = 4π²·a³ / (G·T²). "
         "T = 365 × 86400 = 3,15·10<super>7</super> s. T² = 9,93·10<super>14</super> s². "
         "a³ = 3,375·10<super>33</super> m³. "
         "M = 4π² × 3,375·10<super>33</super> / (6,67·10<super>−11</super> × 9,93·10<super>14</super>) "
         "= 1,33·10<super>35</super> / 6,62·10<super>4</super> ≈ <b>2,0·10<super>30</super> kg</b>. "
         "Valeur acceptée : 1,989·10<super>30</super> kg ✓."),
        ('Challenge 3', 'Référentiel non-galiléen',
         "Dans un train accélérant horizontalement, un pendule suspendu prend un angle θ avec la verticale. Exprimer θ en fonction de l'accélération a du train (à l'équilibre relatif).",
         "Dans le référentiel du train (non-galiléen, accéléré), il faut introduire une force d'inertie F<sub>i</sub> = −m·a<sub>train</sub> (vers l'arrière). "
         "Bilan dans ce référentiel : poids (vertical), tension T (le long du fil), force d'inertie (horizontale, opposée à l'accélération du train). "
         "Équilibre : T·sin θ = m·a (horizontale), T·cos θ = m·g (verticale). "
         "Division : <b>tan θ = a/g</b>. "
         "Pour a = 2 m/s² : θ = arctan(2/9,8) ≈ <b>11,5°</b>. "
         "Remarque : c'est ainsi qu'on mesure des accélérations dans un véhicule (accéléromètre de smartphone par exemple)."),
    ]
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Solution :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))
    return s


def build_ch07():
    s = []
    s += [P('CH 07', 'ch_num'), P('Aspects Énergétiques Mécaniques', 'ch_title'),
          P('Énergie cinétique · Énergie potentielle · Énergie mécanique · Conservation', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("Le <b>travail</b> d'une force F constante lors d'un déplacement AB est :", 'def_body'),
        ("W<sub>AB</sub>(F) = F · AB = F · AB · cos α", 'math'),
        ("α étant l'angle entre la force et le déplacement.", 'def_body'),
        ("Si α &lt; 90° : travail moteur (W &gt; 0). Si α &gt; 90° : travail résistant (W &lt; 0). Si α = 90° : W = 0.", 'def_body'),
        ("Unité : joule (J) = N·m = kg·m²·s<super>−2</super>.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Définition — Travail d\'une force')); s.append(sp(7))

    s.append(tbox([
        ("<b>Énergie cinétique</b> d'un solide de masse m, vitesse v :", 'def_body'),
        ("E<sub>c</sub> = ½ · m · v²", 'math'),
        ("Unité : joule (J). Toujours positive.", 'def_body'),
        ("Dépend du référentiel (à travers v).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Énergie cinétique')); s.append(sp(7))

    s.append(tbox([
        ("<b>Théorème de l'énergie cinétique (TEC)</b> :", 'def_body'),
        ("ΔE<sub>c</sub> = E<sub>c,B</sub> − E<sub>c,A</sub> = Σ W<sub>AB</sub>(F<sub>ext</sub>)", 'math'),
        ("La variation d'énergie cinétique d'un solide entre deux points A et B est égale à la somme des travaux des forces extérieures.", 'def_body'),
        ("Conséquence : si Σ W = 0, alors E<sub>c</sub> conservée (v constante).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Théorème de l\'énergie cinétique')); s.append(sp(7))

    s.append(tbox([
        ("<b>Énergie potentielle de pesanteur</b> (à proximité de la Terre, g uniforme) :", 'def_body'),
        ("E<sub>pp</sub>(z) = m·g·z + cte", 'math'),
        ("z compté positivement vers le haut, référence libre (à choisir).", 'def_body'),
        ("Le travail du poids entre A et B vaut :  W(P) = −ΔE<sub>pp</sub> = m·g·(z<sub>A</sub> − z<sub>B</sub>).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Énergie potentielle de pesanteur')); s.append(sp(7))

    s.append(tbox([
        ("L'<b>énergie mécanique</b> est la somme :", 'def_body'),
        ("E<sub>m</sub> = E<sub>c</sub> + E<sub>p</sub>", 'math'),
        ("<b>Conservation de l'énergie mécanique</b> : si seules des forces conservatives travaillent, E<sub>m</sub> est conservée.", 'def_body'),
        ("Forces conservatives : poids, force de rappel ressort, force électrostatique.", 'def_body'),
        ("Forces non conservatives : frottements, traction, réaction motrice.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Théorème — Énergie mécanique et conservation')); s.append(sp(7))

    s.append(tbox([
        ("Si forces non-conservatives agissent :  ΔE<sub>m</sub> = Σ W(F<sub>non cons</sub>)", 'math'),
        ("Les frottements <b>dissipent</b> l'énergie mécanique (en chaleur). ΔE<sub>m</sub> &lt; 0.", 'def_body'),
        ("La traction motrice <b>fournit</b> de l'énergie. ΔE<sub>m</sub> &gt; 0.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Énergie mécanique en présence de forces non conservatives')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — QUIZ', color=DARK_NAVY)); s.append(sp(8))
    quiz = [
        ('Q1', "Formule de l'énergie cinétique ?",
         "E<sub>c</sub> = ½ · m · v² (joules)."),
        ('Q2', "Vrai ou faux ? Le travail d'une force perpendiculaire au déplacement est nul.",
         "VRAI. cos(90°) = 0."),
        ('Q3', "Énoncer le TEC.",
         "ΔE<sub>c</sub> = Σ W(F<sub>ext</sub>) entre deux points."),
        ('Q4', "Énergie potentielle de pesanteur à hauteur 5 m, m = 2 kg ?",
         "E<sub>pp</sub> = mgz = 2 × 9,8 × 5 = <b>98 J</b>."),
        ('Q5', "Vrai ou faux ? Les frottements conservent l'énergie mécanique.",
         "FAUX. Ils la <b>dissipent</b> en chaleur (ΔE<sub>m</sub> &lt; 0)."),
        ('Q6', "Le poids est-il une force conservative ?",
         "OUI. Son travail ne dépend que des positions initiale et finale (pas du chemin)."),
        ('Q7', "En chute libre, que devient E<sub>pp</sub> ?",
         "Elle se transforme en E<sub>c</sub>. E<sub>m</sub> conservée."),
        ('Q8', "Énergie mécanique = ?",
         "E<sub>m</sub> = E<sub>c</sub> + E<sub>p</sub>."),
        ('Q9', "Vrai ou faux ? Une force qui pousse un solide vers le haut produit un travail négatif.",
         "FAUX. Si la force a une composante dans le sens du mouvement, W &gt; 0."),
        ('Q10', "Identifier l'erreur : « En l'absence de frottement, la vitesse au sol d'un corps lâché de h ne dépend que de h ».",
         "EXACT en fait. v = √(2gh) ne dépend pas de m (corollaire de la conservation)."),
    ]
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

    s.append(section_hdr('PARTIE 3 — EXERCICES', color=DARK_GREEN)); s.append(sp(8))
    exos = [
        ('Exo 1', 'Énergie cinétique',
         "Une voiture m = 1200 kg à v = 90 km/h. Calculer E<sub>c</sub>.",
         ["v = 90/3,6 = 25 m/s.",
          "E<sub>c</sub> = ½ × 1200 × 25² = 1200 × 312,5 = <b>3,75·10<super>5</super> J = 375 kJ</b>."]),
        ('Exo 2', 'Chute libre — TEC',
         "Une balle m = 0,5 kg lâchée de h = 20 m. Calculer v au sol (sans frottement, g = 10).",
         ["Forces : seul le poids travaille. W(P) = mgh.",
          "TEC : ½mv² − 0 = mgh ⟹ v = √(2gh) = √400 = <b>20 m/s</b>."]),
        ('Exo 3', 'Conservation E_m',
         "Pendule simple : longueur L = 1 m, angle initial θ<sub>0</sub> = 30°. Vitesse au point le plus bas ? (g = 10)",
         ["Référence E<sub>pp</sub> = 0 au point bas. À θ<sub>0</sub> : z = L(1 − cos θ<sub>0</sub>) = 1·(1 − √3/2) ≈ 0,134 m.",
          "E<sub>m</sub> conservée : ½mv² = mgz ⟹ v = √(2gz) = √(2·10·0,134) ≈ <b>1,64 m/s</b>."]),
        ('Exo 4', 'Plan incliné avec frottement',
         "Solide m = 5 kg glisse d'un plan α = 30° sur L = 4 m. Frottement constant f = 10 N. Vitesse au bas ?",
         ["TEC : ½mv² − 0 = W(P) + W(R) + W(f).",
          "W(P) = mg·sin α·L = 5·10·0,5·4 = 100 J. W(R) = 0 (perp). W(f) = −f·L = −40 J.",
          "½·5·v² = 60 J ⟹ v² = 24 ⟹ <b>v ≈ 4,9 m/s</b>."]),
        ('Exo 5', 'Saut à l\'élastique',
         "Un sauteur m = 70 kg saute d'une hauteur h = 30 m. À 10 m du sol, l'élastique se tend. Vitesse en ce point (g = 10, frottements négligés) ?",
         ["E<sub>m</sub> conservée jusqu'à ce point.",
          "ΔE<sub>c</sub> = −ΔE<sub>pp</sub> = mg·(30 − 10) = 70·10·20 = 14000 J.",
          "v = √(2·14000/70) = √400 = <b>20 m/s ≈ 72 km/h</b>."]),
        ('Exo 6', 'Travail moteur — voiture',
         "Une voiture m = 1000 kg passe de 0 à 100 km/h en 50 m. Travail moteur (frottements négligés) ?",
         ["v<sub>f</sub> = 27,8 m/s. ΔE<sub>c</sub> = ½·1000·27,8² ≈ <b>3,86·10<super>5</super> J</b>.",
          "TEC : W<sub>moteur</sub> = ΔE<sub>c</sub> ≈ 386 kJ."]),
        ('Exo 7', 'Énergie dissipée',
         "Un solide m = 2 kg glisse sur 5 m avec frottement, v passe de 10 m/s à 5 m/s. Énergie dissipée ?",
         ["ΔE<sub>c</sub> = ½·2·(25 − 100) = −75 J.",
          "TEC : ΔE<sub>c</sub> = W(f) = −75 J.",
          "Énergie dissipée : <b>75 J</b> (sous forme de chaleur)."]),
        ('Exo 8', 'Force de frottement à partir d\'énergie',
         "Une voiture m = 1200 kg roule à 100 km/h sur 200 m avant de s'arrêter (freins). Force moyenne de freinage ?",
         ["v<sub>0</sub> = 27,8 m/s. E<sub>c,0</sub> = ½·1200·27,8² ≈ 4,63·10<super>5</super> J.",
          "TEC : 0 − E<sub>c,0</sub> = W(f) = −f·d ⟹ f = E<sub>c,0</sub>/d.",
          "f = 4,63·10<super>5</super>/200 ≈ <b>2300 N</b>."]),
    ]
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

    s.append(section_hdr('PARTIE 4 — CHALLENGES', color=DARK_RED)); s.append(sp(8))
    chs = [
        ('Challenge 1', 'Looping — vitesse minimale',
         "Une bille parcourt un looping vertical de rayon R sans frottement. Quelle est la vitesse minimale au sommet pour que la bille ne décolle pas ? Quelle est la vitesse minimale au point bas ?",
         "Au sommet (point le plus haut), la bille décrit un cercle. Forces : poids vers le bas, réaction R<sub>n</sub> vers le bas (rail au-dessus). "
         "PFD radial (vers le centre, donc vers le bas) : mg + R<sub>n</sub> = m·v<sub>sommet</sub>²/R. "
         "Limite de décollement : R<sub>n</sub> = 0 ⟹ v<sub>sommet,min</sub>² = gR. "
         "<b>v<sub>sommet,min</sub> = √(gR)</b>. "
         "Conservation E<sub>m</sub> entre bas (z = 0) et sommet (z = 2R) : "
         "½mv<sub>bas</sub>² = ½mv<sub>sommet</sub>² + mg·2R. "
         "Avec v<sub>sommet</sub>² = gR : v<sub>bas</sub>² = gR + 4gR = 5gR. "
         "<b>v<sub>bas,min</sub> = √(5gR)</b>."),
        ('Challenge 2', 'Force conservative ⟺ Ep',
         "Démontrer pourquoi le travail du poids ne dépend que des positions initiale et finale (et pas du chemin).",
         "Considérer le travail élémentaire : dW(P) = P·dr = (0, 0, −mg)·(dx, dy, dz) = −mg·dz. "
         "Intégration entre A(z<sub>A</sub>) et B(z<sub>B</sub>) : W<sub>AB</sub>(P) = ∫ dW = −mg·(z<sub>B</sub> − z<sub>A</sub>) = mg(z<sub>A</sub> − z<sub>B</sub>). "
         "Le résultat ne dépend que des cotes z<sub>A</sub> et z<sub>B</sub>, pas du chemin parcouru entre A et B. "
         "Conséquence : le poids dérive d'une <b>énergie potentielle</b> E<sub>pp</sub>(z) = mgz : W(P) = −ΔE<sub>pp</sub>. "
         "Cette propriété définit une force <b>conservative</b>. Les frottements ne sont pas conservatifs car leur travail dépend du chemin (de la longueur parcourue)."),
        ('Challenge 3', 'Vitesse de libération',
         "Calculer la vitesse minimale (de libération) pour qu'un projectile lancé depuis la surface de la Terre échappe à son attraction. M<sub>T</sub> = 6·10<super>24</super> kg, R<sub>T</sub> = 6,4·10<super>6</super> m, G = 6,67·10<super>−11</super>.",
         "À grande distance, E<sub>pp</sub>(r) = −GMm/r (référence à l'infini). Sur Terre : E<sub>pp</sub>(R) = −GMm/R. "
         "Pour échapper : E<sub>m</sub> ≥ 0 (atteindre l'infini avec v ≥ 0). "
         "½mv² − GMm/R ≥ 0 ⟹ <b>v ≥ √(2GM/R)</b>. "
         "v<sub>lib</sub> = √(2 × 6,67·10<super>−11</super> × 6·10<super>24</super> / 6,4·10<super>6</super>) "
         "= √(1,25·10<super>8</super>) ≈ <b>11 200 m/s ≈ 11,2 km/s</b>. "
         "C'est la vitesse à atteindre pour quitter le système Terre. Indépendante de m."),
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
    render_chapter('CH04_Synthese_Organique.pdf',  4, 'Synthèse Organique',      build_ch04)
    render_chapter('CH05_Fluides_Statique.pdf',    5, 'Fluides Statique',        build_ch05)
    render_chapter('CH06_Mouvement_Newton.pdf',    6, 'Mouvement et Newton',     build_ch06)
    render_chapter('CH07_Energie_Mecanique.pdf',   7, 'Énergie Mécanique',       build_ch07)
