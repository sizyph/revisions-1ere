#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH07 espaces productifs, CH08 espaces ruraux, CH09 la Chine, CH10 méthodologie."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from gen_part1 import quiz_block, exo_block, chal_block


# ════════════════════════════════════════════════════════════════════════════
# CH07 — UNE DIVERSIFICATION DES ESPACES ET DES ACTEURS DE LA PRODUCTION
# ════════════════════════════════════════════════════════════════════════════
def build_ch07():
    s = []
    s += [P('GÉOGRAPHIE · CH 07', 'ch_num'), P('Espaces et acteurs de la production', 'ch_title'),
          P('Une diversification croissante', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment les espaces productifs se diversifient-ils et se recomposent-ils sous l'effet de la mondialisation et de nouveaux acteurs ?", 'def_body'),
        ("<b>Espace productif</b> : espace aménagé et organisé pour produire des biens ou des services.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu et définition')); s.append(sp(7))

    s.append(tbox([
        ("Les espaces productifs se diversifient : industrie, agriculture, mais surtout essor des <b>services</b> (tertiairisation) et de l'économie de la connaissance (recherche, numérique).", 'def_body'),
        ("<b>Facteurs de localisation</b> : main-d'œuvre, accessibilité (ports, aéroports, autoroutes), proximité des marchés, innovation, aménités, fiscalité.", 'def_body'),
        ("<b>Métropolisation de la production :</b> les fonctions de conception et de décision se concentrent dans les métropoles ; la production de masse se délocalise.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Des espaces productifs diversifiés')); s.append(sp(7))

    s.append(tbox([
        ("<b>Multiplicité des acteurs :</b> firmes transnationales (FTN), PME, État, collectivités territoriales, Union européenne, acteurs privés et publics.", 'def_body'),
        ("<b>Mise en réseau et concurrence mondiale :</b> les territoires sont intégrés à des chaînes de valeur mondiales ; certains gagnent (technopôles, ports), d'autres déclinent (friches industrielles).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Des acteurs multiples et des territoires en concurrence')); s.append(sp(7))

    s.append(tbox([
        ("<b>En France :</b> littoralisation (ports : Le Havre, Marseille-Fos), technopôles et clusters (Sophia-Antipolis, Aerospace Valley à Toulouse), agriculture productiviste (Bassin parisien) et de qualité (AOC).", 'def_body'),
        ("<b>Recompositions :</b> désindustrialisation de régions anciennes (Nord, Lorraine) et reconversion ; tourisme comme activité productive majeure (1re destination mondiale).", 'def_body'),
        ("<b>Enjeux :</b> transitions écologique et numérique, relocalisations, aménagement équilibré du territoire.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Les espaces productifs français')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & VOCABULAIRE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>Tertiairisation</b> : montée du poids des services dans l'économie.", 'def_body'),
        ("<b>FTN (firme transnationale)</b> : entreprise implantée dans plusieurs pays.", 'def_body'),
        ("<b>Technopôle</b> : espace associant entreprises high-tech, recherche et formation.", 'def_body'),
        ("<b>Cluster / système productif local</b> : concentration d'acteurs d'une même filière.", 'def_body'),
        ("<b>Littoralisation</b> : concentration des activités sur les littoraux.", 'def_body'),
        ("<b>Friche industrielle</b> : ancien espace de production abandonné.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Vocabulaire essentiel')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Qu'est-ce qu'un espace productif ?",
         "Un espace aménagé pour produire des biens ou des services."),
        ('Q2', "Que signifie la tertiairisation de l'économie ?",
         "La part croissante des services (tertiaire) dans la production et l'emploi."),
        ('Q3', "Pourquoi les territoires sont-ils en concurrence ?",
         "Parce qu'ils s'insèrent dans des chaînes de valeur mondiales : certains attirent les activités, d'autres déclinent."),
        ('Q4', "Donnez deux facteurs de localisation d'une activité productive.",
         "Par exemple : accessibilité (ports, autoroutes) et présence d'une main-d'œuvre qualifiée / d'innovation."),
        ('Q5', "Citez un exemple français de technopôle.",
         "Sophia-Antipolis (numérique) ou Aerospace Valley à Toulouse (aéronautique)."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Recomposition des espaces productifs',
         "« La recomposition des espaces productifs français dans la mondialisation. » Plan.",
         "<b>I. Des espaces productifs diversifiés et hiérarchisés</b> (industrie, services, agriculture ; rôle des métropoles). "
         "<b>II. Des acteurs multiples et des territoires en concurrence</b> (FTN, État, UE ; gagnants/perdants). "
         "<b>III. Des recompositions et des enjeux</b> (désindustrialisation, littoralisation, transitions écologique et numérique). "
         "<b>Ccl :</b> des espaces productifs en constante adaptation à la mondialisation."),
        ('Étude de document', 'Un technopôle',
         "Analyser un document présentant un technopôle (ex. Sophia-Antipolis).",
         "Relever les facteurs d'attractivité : recherche, université, cadre de vie, accessibilité, mise en réseau d'acteurs. "
         "Montrer la logique de cluster (synergies). Nuancer : concurrence, dépendance, inégalités territoriales."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH08 — LES ESPACES RURAUX : MULTIFONCTIONNALITÉ OU FRAGMENTATION ?
# ════════════════════════════════════════════════════════════════════════════
def build_ch08():
    s = []
    s += [P('GÉOGRAPHIE · CH 08', 'ch_num'), P('Les espaces ruraux', 'ch_title'),
          P('Multifonctionnalité ou fragmentation ?', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> les espaces ruraux sont-ils unifiés par de nouvelles fonctions, ou fragmentés par des dynamiques contradictoires ?", 'def_body'),
        ("<b>Espace rural</b> : espace à faible densité, longtemps agricole, aujourd'hui aux fonctions multiples.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu et définition')); s.append(sp(7))

    s.append(tbox([
        ("Les campagnes ne sont plus seulement agricoles : elles deviennent <b>multifonctionnelles</b>.", 'def_body'),
        ("• <b>Fonction productive</b> : agriculture (productiviste ou de qualité), industrie, énergie (éolien, solaire).", 'def_body'),
        ("• <b>Fonction résidentielle</b> : périurbanisation, néoruraux, télétravail.", 'def_body'),
        ("• <b>Fonction récréative et environnementale</b> : tourisme vert, loisirs, protection de la nature (parcs).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Des espaces ruraux multifonctionnels')); s.append(sp(7))

    s.append(tbox([
        ("Mais des dynamiques opposées les <b>fragmentent</b> :", 'def_body'),
        ("• Campagnes <b>périurbaines</b> dynamiques (proches des villes, attractives).", 'def_body'),
        ("• Campagnes <b>productives</b> intégrées aux marchés mondiaux.", 'def_body'),
        ("• Campagnes <b>en difficulté</b> (« diagonale du vide ») : déprise agricole, vieillissement, recul des services publics, enclavement.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Des espaces fragmentés')); s.append(sp(7))

    s.append(tbox([
        ("<b>Conflits d'usage :</b> entre agriculteurs, résidents, touristes, protecteurs de l'environnement (eau, sols, paysages, foncier).", 'def_body'),
        ("<b>En France :</b> contraste entre couronnes périurbaines en croissance et espaces ruraux isolés ; politiques d'aménagement (PAC européenne, soutien aux territoires).", 'def_body'),
        ("<b>Enjeux :</b> maintien des services, transition agroécologique, équilibre entre développement et préservation.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Tensions, conflits et aménagement')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & VOCABULAIRE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>Multifonctionnalité</b> : coexistence de plusieurs fonctions (productive, résidentielle, récréative).", 'def_body'),
        ("<b>Périurbanisation</b> : extension résidentielle autour des villes sur les espaces ruraux.", 'def_body'),
        ("<b>Néoruraux</b> : nouveaux habitants venus des villes.", 'def_body'),
        ("<b>Déprise agricole</b> : recul ou abandon de l'activité agricole.", 'def_body'),
        ("<b>Diagonale du vide</b> : axe NE-SO de faibles densités en France.", 'def_body'),
        ("<b>Conflit d'usage</b> : opposition entre acteurs pour l'utilisation d'un espace.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Vocabulaire essentiel')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Que signifie la multifonctionnalité des espaces ruraux ?",
         "Ils cumulent des fonctions productive, résidentielle, récréative et environnementale, au-delà de l'agriculture."),
        ('Q2', "Qu'est-ce que la périurbanisation ?",
         "L'extension de l'habitat urbain sur les espaces ruraux proches des villes."),
        ('Q3', "Qu'appelle-t-on la « diagonale du vide » ?",
         "Un axe du nord-est au sud-ouest de la France marqué par de faibles densités de population."),
        ('Q4', "Donnez un exemple de conflit d'usage en milieu rural.",
         "Par exemple : opposition entre agriculture intensive et préservation de la qualité de l'eau, ou foncier agricole vs urbanisation."),
        ('Q5', "Pourquoi parle-t-on de fragmentation des espaces ruraux ?",
         "Parce que des dynamiques opposées (périurbain dynamique vs campagnes isolées en déprise) les différencient fortement."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Multifonctionnalité ou fragmentation',
         "« Les espaces ruraux : entre multifonctionnalité et fragmentation. » Plan.",
         "<b>I. Des espaces ruraux devenus multifonctionnels</b> (productif, résidentiel, récréatif, environnemental). "
         "<b>II. Des espaces fragmentés par des dynamiques contraires</b> (périurbain / productif / en difficulté). "
         "<b>III. Tensions, conflits d'usage et aménagement</b> (acteurs, politiques, transition). "
         "<b>Ccl :</b> des espaces ruraux pluriels, ni uniformes ni condamnés."),
        ('Étude de document', 'Un village périurbain',
         "Analyser une photographie ou un document statistique sur une commune périurbaine.",
         "Relever : lotissements récents, navetteurs, recul de l'agriculture, dépendance à la voiture. "
         "Montrer la tension entre attractivité résidentielle et perte de l'identité rurale / conflits fonciers. Critique de la source."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH09 — LA CHINE : DES RECOMPOSITIONS SPATIALES MULTIPLES (thème conclusif)
# ════════════════════════════════════════════════════════════════════════════
def build_ch09():
    s = []
    s += [P('GÉOGRAPHIE · CH 09', 'ch_num'), P('La Chine', 'ch_title'),
          P('Des recompositions spatiales multiples · Thème conclusif', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment l'intégration de la Chine à la mondialisation recompose-t-elle ses territoires, à toutes les échelles ?", 'def_body'),
        ("Ce thème conclusif <b>synthétise</b> métropolisation, espaces productifs et espaces ruraux à l'échelle d'un État.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu du thème conclusif')); s.append(sp(7))

    s.append(tbox([
        ("Depuis les réformes de Deng Xiaoping (fin 1970s), la Chine s'ouvre et devient l'« <b>atelier du monde</b> », 2e puissance économique mondiale.", 'def_body'),
        ("<b>Métropolisation et littoralisation :</b> les grandes métropoles littorales (Shanghai, Shenzhen, Canton, Pékin) concentrent population, capitaux et activités. Mégalopole chinoise en formation.", 'def_body'),
        ("Zones économiques spéciales (ZES) sur le littoral : moteurs de l'intégration mondiale.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Une puissance qui se métropolise et se littoralise')); s.append(sp(7))

    s.append(tbox([
        ("<b>De fortes inégalités territoriales :</b> opposition entre la <b>Chine littorale</b> riche et intégrée et la <b>Chine intérieure et occidentale</b> moins développée.", 'def_body'),
        ("<b>Migrations internes massives</b> : des campagnes vers les villes (mingong), encadrées par le <b>hukou</b> (permis de résidence).", 'def_body'),
        ("Politiques de rééquilibrage : « Go West », villes nouvelles, grands aménagements (barrage des Trois-Gorges, lignes à grande vitesse).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Des recompositions et des inégalités')); s.append(sp(7))

    s.append(tbox([
        ("<b>Une puissance mondiale qui projette ses recompositions :</b> les « <b>Nouvelles routes de la soie</b> » (Belt and Road Initiative) intègrent la Chine au monde et étendent son influence.", 'def_body'),
        ("<b>Défis :</b> environnement (pollution, eau), vieillissement démographique, tensions sociales et territoriales, dépendance aux exportations.", 'def_body'),
        ("La Chine illustre une mondialisation qui recompose les territoires à toutes les échelles (locale, nationale, mondiale).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Une puissance mondiale aux défis multiples')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & VOCABULAIRE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>ZES (zone économique spéciale)</b> : espace à régime favorable pour attirer les investissements.", 'def_body'),
        ("<b>Littoralisation</b> : concentration des hommes et activités sur le littoral.", 'def_body'),
        ("<b>Mingong</b> : travailleurs migrants ruraux dans les villes chinoises.", 'def_body'),
        ("<b>Hukou</b> : système de permis de résidence contrôlant les migrations internes.", 'def_body'),
        ("<b>Nouvelles routes de la soie (BRI)</b> : réseau d'infrastructures projetant la puissance chinoise.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Vocabulaire essentiel')); s.append(sp(6))
    s.append(tbox([
        ("<b>~1,4 milliard</b> d'habitants ; <b>2e</b> économie mondiale.", 'math'),
        ("<b>Plus de 60 %</b> de Chinois vivent désormais en ville (contre ~20 % en 1980).", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Chiffres-repères')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Pourquoi la Chine est-elle qualifiée d'« atelier du monde » ?",
         "Parce qu'elle est devenue le premier espace de production manufacturière mondial, intégré aux chaînes de valeur."),
        ('Q2', "Qu'est-ce que la littoralisation en Chine ?",
         "La concentration de la population, des activités et des métropoles sur la façade littorale orientale."),
        ('Q3', "Quelle inégalité territoriale majeure structure la Chine ?",
         "L'opposition entre une Chine littorale riche et une Chine intérieure/occidentale moins développée."),
        ('Q4', "Qu'est-ce que le hukou ?",
         "Le permis de résidence qui contrôle et limite les migrations internes (notamment des mingong)."),
        ('Q5', "Que sont les Nouvelles routes de la soie ?",
         "Un vaste projet d'infrastructures (Belt and Road Initiative) qui intègre la Chine au monde et étend son influence."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Recompositions spatiales chinoises',
         "« La Chine : des recompositions spatiales multiples. » Plan.",
         "<b>I. Une intégration mondiale qui métropolise et littoralise</b> (atelier du monde, ZES, métropoles littorales). "
         "<b>II. Des recompositions productrices d'inégalités</b> (littoral/intérieur, migrations, hukou, rééquilibrage). "
         "<b>III. Une puissance mondiale qui projette et affronte des défis</b> (routes de la soie, environnement, démographie). "
         "<b>Ccl :</b> la Chine, laboratoire des recompositions territoriales de la mondialisation."),
        ('Croquis / schéma', 'L\'organisation du territoire chinois',
         "Réaliser un schéma de l'organisation spatiale de la Chine.",
         "Figurer : façade littorale dynamique et métropoles (Shanghai, Shenzhen, Pékin), Chine intérieure moins intégrée, "
         "Chine occidentale (« Go West »), flux migratoires intérieurs, ouverture maritime et routes de la soie. "
         "Légende organisée par échelle (centres / périphéries / dynamiques)."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH10 — MÉTHODOLOGIE & REPÈRES
# ════════════════════════════════════════════════════════════════════════════
def build_ch10():
    s = []
    s += [P('MÉTHODE · CH 10', 'ch_num'), P('Méthodologie & Repères', 'ch_title'),
          P('Composition · Étude critique de document(s) · Production graphique', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — LA COMPOSITION')); s.append(sp(8))
    s.append(tbox([
        ("<b>Objectif :</b> répondre à un sujet par une démonstration organisée et argumentée, appuyée sur des connaissances précises.", 'def_body'),
        ("<b>1. Analyser le sujet</b> : définir les termes, délimiter le cadre spatio-temporel, dégager une problématique.", 'def_body'),
        ("<b>2. Bâtir un plan</b> (2-3 parties équilibrées, chacune 2-3 sous-parties) répondant à la problématique.", 'def_body'),
        ("<b>3. Rédiger :</b> introduction (accroche, définition, problématique, annonce de plan) ; développement (arguments + exemples précis, transitions) ; conclusion (bilan + ouverture).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Méthode — La composition')); s.append(sp(6))
    s.append(tbox([
        ("✓ Une <b>idée par paragraphe</b>, illustrée d'un <b>exemple daté/localisé</b>.", 'def_body'),
        ("✓ Des <b>transitions</b> entre parties (bilan + lien logique).", 'def_body'),
        ("✗ Éviter le récit chronologique pur ou le catalogue d'exemples sans argumentation.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Réussir / éviter')); s.append(sp(10))

    s.append(section_hdr('PARTIE 2 — L\'ÉTUDE CRITIQUE DE DOCUMENT(S)', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>Objectif :</b> prélever des informations ET porter un regard critique, en s'appuyant sur la consigne.", 'def_body'),
        ("<b>1. Identifier</b> : nature, auteur, date, contexte, destinataire, point de vue.", 'def_body'),
        ("<b>2. Prélever et expliquer</b> : citer/relever, puis EXPLIQUER avec ses connaissances (ne pas paraphraser).", 'def_body'),
        ("<b>3. Critiquer</b> : portée et limites du document (parti pris, lacunes, source orientée, mise en perspective).", 'def_body'),
        ("Pour <b>deux documents</b> : confronter (points communs, divergences, complémentarité).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Méthode — L\'étude critique')); s.append(sp(10))

    s.append(section_hdr('PARTIE 3 — LA PRODUCTION GRAPHIQUE', color=DARK_GREEN)); s.append(sp(8))
    s.append(tbox([
        ("<b>Croquis</b> (à partir d'un texte) ou <b>schéma</b> (organisation simplifiée) : transformer une analyse en représentation cartographique.", 'def_body'),
        ("<b>Étapes :</b> sélectionner les informations → choisir des <b>figurés</b> adaptés (ponctuels, linéaires, de surface) → organiser une <b>légende</b> structurée (thématique) → soigner le titre, l'orientation, la propreté.", 'def_body'),
        ("<b>Règles :</b> couleurs codées (chaud = fort/attractif, froid = faible), hiérarchie visuelle, pas de surcharge.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Méthode — Croquis et schéma')); s.append(sp(10))

    s.append(section_hdr('PARTIE 4 — REPÈRES À MÉMORISER', color=DARK_RED)); s.append(sp(8))
    s.append(tbox([
        ("<b>Histoire — fil conducteur :</b> 1789 (Révolution) → 1815 (fin Empire) → 1848 (printemps des peuples) → 1871 (unités allemande/italienne, IIIe Rép.) → 1914-1918 (guerre totale, fin des empires).", 'def_body'),
        ("<b>Notions transversales d'histoire :</b> nation, souveraineté, citoyenneté, libéralisme, nationalités, laïcité, guerre totale.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Repères d\'Histoire')); s.append(sp(6))
    s.append(tbox([
        ("<b>Géographie — fil conducteur :</b> métropolisation → espaces productifs → espaces ruraux → synthèse (la Chine).", 'def_body'),
        ("<b>Notions transversales de géo :</b> métropolisation, mondialisation, inégalités, acteurs, multifonctionnalité, recompositions, échelles.", 'def_body'),
        ("<b>Réflexe d'analyse :</b> toujours <b>raisonner à plusieurs échelles</b> (locale, nationale, mondiale) et identifier les <b>acteurs</b>.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Repères de Géographie')); s.append(sp(10))

    s.append(section_hdr('AUTO-ÉVALUATION', color=DARK_NAVY)); s.append(sp(6))
    quiz_block(s, [
        ('Q1', "Quels sont les trois temps d'une introduction de composition ?",
         "Accroche + définition/contextualisation, problématique, annonce du plan."),
        ('Q2', "Que ne faut-il jamais faire dans une étude de document ?",
         "Paraphraser : il faut prélever PUIS expliquer avec ses connaissances, et critiquer le document."),
        ('Q3', "Quels sont les trois types de figurés d'un croquis ?",
         "Ponctuels (points), linéaires (flux, axes), de surface (zonages)."),
        ('Q4', "Quel réflexe d'analyse est central en géographie ?",
         "Raisonner à plusieurs échelles et identifier les acteurs."),
    ])
    return s


if __name__ == '__main__':
    render_chapter('CH07_Geo_Espaces_Productifs.pdf',   7, 'Espaces productifs',  build_ch07)
    render_chapter('CH08_Geo_Espaces_Ruraux.pdf',       8, 'Espaces ruraux',      build_ch08)
    render_chapter('CH09_Geo_La_Chine.pdf',             9, 'La Chine',            build_ch09)
    render_chapter('CH10_Methodologie_Reperes.pdf',    10, 'Méthodologie',        build_ch10)
