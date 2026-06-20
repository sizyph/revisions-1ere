#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH04 IIIe République, CH05 Première Guerre mondiale, CH06 Géo — métropolisation."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from gen_part1 import quiz_block, exo_block, chal_block


# ════════════════════════════════════════════════════════════════════════════
# CH04 — LA TROISIÈME RÉPUBLIQUE AVANT 1914
# ════════════════════════════════════════════════════════════════════════════
def build_ch04():
    s = []
    s += [P('HISTOIRE · CH 04', 'ch_num'), P('La Troisième République avant 1914', 'ch_title'),
          P('Un régime politique, un empire colonial', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment la IIIe République enracine-t-elle un régime républicain durable, tout en bâtissant un empire colonial qui interroge ses valeurs ?", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu du chapitre')); s.append(sp(7))

    s.append(tbox([
        ("Née de la défaite de 1870, la République s'impose lentement (<b>lois constitutionnelles de 1875</b>).", 'def_body'),
        ("<b>Enracinement (années 1880) :</b> liberté de la presse (1881), liberté de réunion, syndicats (1884), <b>lois scolaires de Jules Ferry</b> (école gratuite, laïque et obligatoire, 1881-1882).", 'def_body'),
        ("Symboles républicains : Marianne, 14 juillet fête nationale (1880), Marseillaise. Diffusion d'une culture civique par l'école.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Enraciner la République')); s.append(sp(7))

    s.append(tbox([
        ("Le régime affronte des <b>crises</b> : boulangisme (fin 1880s), scandale de Panama, surtout l'<b>affaire Dreyfus (1894-1906)</b> qui divise la France (dreyfusards/antidreyfusards) et révèle l'antisémitisme.", 'def_body'),
        ("La République en sort renforcée et plus laïque : <b>loi de séparation des Églises et de l'État (1905)</b>.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Des crises surmontées')); s.append(sp(7))

    s.append(tbox([
        ("<b>Apogée colonial :</b> la France constitue le 2e empire colonial mondial (Afrique, Indochine). Conférence de Berlin (1884-85) règle le « partage » de l'Afrique.", 'def_body'),
        ("<b>Justifications</b> : économiques (matières premières, débouchés), stratégiques, idéologiques (prétendue « mission civilisatrice »).", 'def_body'),
        ("<b>Contradiction majeure :</b> une République fondée sur l'égalité impose la domination coloniale et le <b>Code de l'indigénat</b> (statut inférieur). Tension entre valeurs proclamées et réalité coloniale.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Un empire colonial')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & CHRONOLOGIE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>1875</b> — lois constitutionnelles fondant la IIIe République.", 'math'),
        ("<b>1881-1882</b> — lois scolaires de Jules Ferry (école gratuite, laïque, obligatoire).", 'math'),
        ("<b>1884-1885</b> — conférence de Berlin (partage de l'Afrique) ; loi sur les syndicats.", 'math'),
        ("<b>1894-1906</b> — affaire Dreyfus ; <b>1905</b> — séparation des Églises et de l'État.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Dates incontournables')); s.append(sp(6))
    s.append(tbox([
        ("<b>Laïcité</b> : séparation du politique et du religieux ; neutralité de l'État.", 'def_body'),
        ("<b>Colonisation / empire colonial</b> : domination politique et économique de territoires.", 'def_body'),
        ("<b>Code de l'indigénat</b> : régime juridique discriminatoire imposé aux colonisés.", 'def_body'),
        ("<b>Antisémitisme</b> : hostilité et discrimination envers les Juifs (révélé par l'affaire Dreyfus).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Notions-clés à maîtriser')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Que prévoient les lois scolaires de Jules Ferry ?",
         "Une école primaire gratuite, laïque et obligatoire (1881-1882), pour former des citoyens."),
        ('Q2', "Pourquoi l'affaire Dreyfus est-elle un tournant ?",
         "Elle divise la France, révèle l'antisémitisme, mais renforce la République et la laïcité (loi de 1905)."),
        ('Q3', "Quelle contradiction porte la République coloniale ?",
         "Proclamer l'égalité et les droits de l'Homme tout en imposant la domination coloniale et le Code de l'indigénat."),
        ('Q4', "Que signifie la loi de 1905 ?",
         "La séparation des Églises et de l'État : la République devient laïque."),
        ('Q5', "Vrai ou faux ? La IIIe République s'impose immédiatement après 1870.",
         "FAUX. Son enracinement est progressif (lois de 1875, consolidation dans les années 1880)."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'République et empire',
         "« La IIIe République avant 1914 : un régime qui s'enracine, un empire qui interroge ses valeurs. » Plan.",
         "<b>I. L'enracinement d'un régime républicain</b> (lois de 1875, libertés des années 1880, école laïque, symboles). "
         "<b>II. Un régime éprouvé mais consolidé</b> (boulangisme, affaire Dreyfus, laïcité de 1905). "
         "<b>III. Un empire colonial en contradiction avec les principes républicains</b> (expansion, justifications, indigénat). "
         "<b>Ccl :</b> une République solide mais traversée de tensions ; ouverture sur la Grande Guerre."),
        ('Étude de document', 'Discours colonial',
         "Analyser un extrait du discours de Jules Ferry sur la colonisation (1885).",
         "Relever les arguments : économiques (débouchés), de puissance (« races supérieures »), « devoir de civiliser ». "
         "Confronter aux valeurs républicaines (égalité, DDHC) → contradiction. Critique de la source : discours de justification, regard a posteriori."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH05 — LA PREMIÈRE GUERRE MONDIALE (1914-1919)
# ════════════════════════════════════════════════════════════════════════════
def build_ch05():
    s = []
    s += [P('HISTOIRE · CH 05', 'ch_num'), P('La Première Guerre mondiale', 'ch_title'),
          P('1914-1919 · Le « suicide de l\'Europe » et la fin des empires', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> pourquoi 1914-1918 est-elle une guerre d'un type nouveau, qui ébranle l'Europe et fait disparaître les empires ?", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu du chapitre')); s.append(sp(7))

    s.append(tbox([
        ("Déclenchement (été 1914) : jeu des alliances (Triple-Entente / Triple-Alliance), rivalités nationales et coloniales, attentat de Sarajevo (28 juin 1914).", 'def_body'),
        ("<b>Une guerre totale :</b> mobilisation de toutes les ressources (humaines, économiques, scientifiques). Guerre de position (<b>tranchées</b>), batailles d'usure (<b>Verdun, la Somme, 1916</b>), armes nouvelles (gaz, aviation, chars).", 'def_body'),
        ("<b>Mobilisation de l'arrière :</b> économie de guerre, travail des femmes et des colonisés, propagande (« bourrage de crâne »), censure, emprunts.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Une guerre totale et nouvelle')); s.append(sp(7))

    s.append(tbox([
        ("La violence extrême est vécue par les soldats (<b>« brutalisation »</b>) : combats, deuil, traumatismes. ~<b>10 millions de morts</b>, des millions de blessés (« gueules cassées »).", 'def_body'),
        ("<b>1917, année charnière :</b> mutineries dans plusieurs armées, <b>révolutions russes</b> (fév. et oct.), entrée en guerre des <b>États-Unis</b>. Génocide des Arméniens (1915-16) par l'Empire ottoman.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Violence de masse et 1917')); s.append(sp(7))

    s.append(tbox([
        ("<b>Sorties de guerre (1918-1919) :</b> armistice du 11 novembre 1918. <b>Traité de Versailles (1919)</b> : l'Allemagne, jugée responsable, est lourdement sanctionnée (« diktat »).", 'def_body'),
        ("<b>Fin des empires :</b> disparition des empires allemand, austro-hongrois, ottoman et russe. Nouvelles nations en Europe centrale (principe des nationalités, mais frontières contestées).", 'def_body'),
        ("Création de la <b>Société des Nations (SDN)</b> pour garantir la paix. Mais frustrations et instabilités préparent les crises à venir.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Sorties de guerre et recompositions')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & CHRONOLOGIE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>28 juin 1914</b> — attentat de Sarajevo ; <b>août 1914</b> — entrée en guerre.", 'math'),
        ("<b>1916</b> — Verdun, la Somme (batailles d'usure).", 'math'),
        ("<b>1917</b> — mutineries ; révolutions russes ; entrée des États-Unis.", 'math'),
        ("<b>11 novembre 1918</b> — armistice ; <b>1919</b> — traité de Versailles, SDN.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Dates incontournables')); s.append(sp(6))
    s.append(tbox([
        ("<b>Guerre totale</b> : mobilisation de toutes les forces d'une société (front et arrière).", 'def_body'),
        ("<b>Brutalisation</b> : banalisation et diffusion de la violence de guerre dans les sociétés.", 'def_body'),
        ("<b>Génocide</b> : destruction volontaire et systématique d'un groupe (Arméniens, 1915-16).", 'def_body'),
        ("<b>Diktat</b> : terme allemand qualifiant le traité de Versailles, ressenti comme imposé.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Notions-clés à maîtriser')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Qu'est-ce qu'une guerre totale ?",
         "Une guerre mobilisant toutes les ressources d'un pays : militaires, économiques, humaines, scientifiques, à l'avant comme à l'arrière."),
        ('Q2', "Pourquoi 1917 est-elle une année charnière ?",
         "Mutineries, révolutions russes, entrée des États-Unis : bascule militaire et politique du conflit."),
        ('Q3', "Que signifie la « brutalisation » des sociétés ?",
         "La diffusion durable de la violence de guerre dans les comportements et les mentalités d'après-guerre."),
        ('Q4', "Quelles conséquences territoriales en 1919 ?",
         "Disparition de quatre empires, naissance de nouveaux États, traité de Versailles, création de la SDN."),
        ('Q5', "Vrai ou faux ? Le traité de Versailles assure une paix durable.",
         "FAUX. Ressenti comme un « diktat », il nourrit des frustrations qui préparent de futures crises."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Une guerre d\'un type nouveau',
         "« La Première Guerre mondiale : une guerre totale qui bouleverse l'Europe. » Plan.",
         "<b>I. Une guerre totale et industrielle</b> (tranchées, batailles d'usure, mobilisation de l'arrière, armes nouvelles). "
         "<b>II. Une violence de masse et une expérience traumatique</b> (brutalisation, pertes, 1917, génocide arménien). "
         "<b>III. Des sorties de guerre qui recomposent l'Europe</b> (Versailles, fin des empires, nouvelles nations, SDN). "
         "<b>Ccl :</b> un « suicide de l'Europe » porteur d'instabilités futures."),
        ('Étude de document', 'Lettre de poilu',
         "Analyser une lettre de soldat (« poilu ») comme témoignage de l'expérience combattante.",
         "Relever : conditions matérielles (boue, froid, peur), camaraderie, rapport à la mort, regard sur l'arrière. "
         "Mettre en perspective : représentativité, censure du courrier, valeur et limites du témoignage individuel."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH06 — GÉO : LA MÉTROPOLISATION, UN PROCESSUS MONDIAL DIFFÉRENCIÉ
# ════════════════════════════════════════════════════════════════════════════
def build_ch06():
    s = []
    s += [P('GÉOGRAPHIE · CH 06', 'ch_num'), P('La métropolisation', 'ch_title'),
          P('Un processus mondial différencié', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment la métropolisation concentre-t-elle hommes, activités et pouvoirs, tout en produisant des inégalités à toutes les échelles ?", 'def_body'),
        ("<b>Métropolisation</b> : processus de concentration des populations, des activités et des fonctions de commandement dans les grandes villes (métropoles).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu et définition')); s.append(sp(7))

    s.append(tbox([
        ("Le monde s'urbanise : plus de <b>55 % de la population mondiale</b> vit en ville (et la part augmente).", 'def_body'),
        ("Les <b>métropoles</b> concentrent les fonctions de commandement : sièges sociaux, places financières, recherche, culture, hubs de transport.", 'def_body'),
        ("Les <b>villes mondiales</b> (New York, Londres, Tokyo, Paris, Shanghai…) sont au sommet d'un réseau hiérarchisé, connectées par les flux (mondialisation).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Un monde de métropoles')); s.append(sp(7))

    s.append(tbox([
        ("<b>Un processus différencié :</b> dans les pays développés, métropoles matures (étalement, rénovation) ; dans les pays émergents/du Sud, croissance urbaine très rapide (mégapoles, bidonvilles).", 'def_body'),
        ("<b>Inégalités intra-urbaines :</b> quartiers d'affaires (CBD), gentrification, ségrégation socio-spatiale, fragmentation (quartiers fermés vs informels).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Des métropoles inégales')); s.append(sp(7))

    s.append(tbox([
        ("<b>La métropolisation en France :</b> Paris, ville mondiale, domine (poids démographique, économique, décisionnel) → débat sur la « macrocéphalie ».", 'def_body'),
        ("Métropoles régionales (Lyon, Marseille, Toulouse, Bordeaux…) renforcées par la loi (statut de « métropole », 2014-2015) et par la métropolisation.", 'def_body'),
        ("Effets : attractivité mais aussi mise à l'écart des espaces périphériques (« France périphérique », fractures territoriales).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. La métropolisation en France')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & VOCABULAIRE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>Métropole</b> : grande ville concentrant des fonctions de commandement.", 'def_body'),
        ("<b>Ville mondiale (global city)</b> : métropole de rang mondial, nœud de la mondialisation.", 'def_body'),
        ("<b>CBD</b> (Central Business District) : quartier central des affaires.", 'def_body'),
        ("<b>Gentrification</b> : transformation d'un quartier populaire par des catégories plus aisées.", 'def_body'),
        ("<b>Étalement urbain / périurbanisation</b> : extension spatiale de la ville.", 'def_body'),
        ("<b>Macrocéphalie</b> : poids démesuré d'une métropole (ex. Paris en France).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Vocabulaire essentiel')); s.append(sp(6))
    s.append(tbox([
        ("<b>≈ 55 %</b> de l'humanité est urbaine (et davantage chaque année).", 'math'),
        ("<b>Paris</b> : ~12 millions d'habitants dans l'aire urbaine ; 1re métropole française.", 'math'),
        ("<b>22</b> métropoles en France (statut administratif).", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Chiffres-repères')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Définir la métropolisation.",
         "Concentration croissante des populations, activités et fonctions de commandement dans les grandes villes."),
        ('Q2', "Qu'est-ce qu'une ville mondiale ?",
         "Une métropole de rang mondial, nœud des flux de la mondialisation (finance, décision, culture)."),
        ('Q3', "Pourquoi parle-t-on d'un processus « différencié » ?",
         "Parce qu'il prend des formes variées selon les territoires (métropoles matures du Nord vs croissance rapide du Sud) et crée des inégalités."),
        ('Q4', "Qu'est-ce que la gentrification ?",
         "Le remplacement progressif des habitants populaires d'un quartier par des catégories plus aisées."),
        ('Q5', "Pourquoi la métropolisation pose-t-elle un problème en France ?",
         "Elle accentue la domination de Paris (macrocéphalie) et les fractures avec les espaces périphériques."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Métropolisation et inégalités',
         "« La métropolisation : un processus mondial producteur d'inégalités. » Plan.",
         "<b>I. Un processus mondial de concentration</b> (urbanisation, métropoles, villes mondiales, réseaux). "
         "<b>II. Un processus différencié et inégalitaire</b> (Nord/Sud, inégalités intra-urbaines, fragmentation). "
         "<b>III. À l'échelle de la France</b> (poids de Paris, métropoles régionales, fractures territoriales). "
         "<b>Ccl :</b> un moteur de la mondialisation aux effets ambivalents."),
        ('Croquis / schéma', 'Organiser une métropole',
         "Réaliser un schéma simple de l'organisation spatiale d'une métropole.",
         "Figurer : CBD (centre des affaires), centre historique, quartiers résidentiels aisés, quartiers populaires/informels, "
         "périurbain, axes de transport et hub (aéroport/port), zones d'activités. Légende organisée (centre / périphérie / flux). "
         "Soigner la nomenclature et la hiérarchie visuelle (figurés ponctuels, de surface, linéaires)."),
    ])
    return s


if __name__ == '__main__':
    render_chapter('CH04_Histoire_Troisieme_Republique.pdf',  4, 'IIIe République',     build_ch04)
    render_chapter('CH05_Histoire_Premiere_Guerre_Mondiale.pdf', 5, 'Première Guerre mondiale', build_ch05)
    render_chapter('CH06_Geo_Metropolisation.pdf',            6, 'Métropolisation',     build_ch06)
