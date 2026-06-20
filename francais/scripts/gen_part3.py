#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH06 littérature d'idées, CH07 théâtre, CH08 roman (+ fiches œuvres)."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from gen_part1 import quiz_block, step_block, box_block
from gen_part2 import oeuvre_fiche


# ════════════════════════════════════════════════════════════════════════════
# CH06 — LITTÉRATURE D'IDÉES (XVIe-XVIIIe)
# ════════════════════════════════════════════════════════════════════════════
def build_ch06():
    s = []
    s += [P('OBJET D\'ÉTUDE · CH 06', 'ch_num'), P('La Littérature d\'idées', 'ch_title'),
          P('XVIe-XVIIIe · Repères + fiches œuvres (session 2027)', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — REPÈRES DU GENRE')); s.append(sp(8))
    s.append(tbox([
        ("La littérature d'idées cherche à <b>faire réfléchir</b> et à <b>agir sur le lecteur</b>.", 'def_body'),
        ("<b>Visées :</b> <b>convaincre</b> (raison, arguments, preuves), <b>persuader</b> (émotions, registres), <b>délibérer</b> (peser le pour et le contre).", 'def_body'),
        ("<b>Argumentation directe</b> : essai, traité, discours, lettre ouverte (la thèse est explicite).", 'def_body'),
        ("<b>Argumentation indirecte</b> : apologue, fable, conte philosophique, utopie, dialogue (la thèse passe par la fiction).", 'def_body'),
        ("<b>De l'Humanisme aux Lumières :</b> Montaigne, Rabelais → Voltaire, Rousseau, Diderot, Montesquieu (raison, critique, tolérance, progrès).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='L\'essentiel sur la littérature d\'idées')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — FICHES ŒUVRES AU PROGRAMME', color=DARK_NAVY)); s.append(sp(8))
    s.append(oeuvre_fiche(
        'La Boétie, Discours de la servitude volontaire', 'Parcours : « Défendre et entretenir la liberté »',
        ["<b>Contexte :</b> texte écrit vers 1548 par le jeune La Boétie (ami de Montaigne) ; réflexion politique fondatrice.",
         "<b>Thèse :</b> les peuples obéissent <b>volontairement</b> au tyran ; la servitude repose sur l'habitude, l'aliénation et une pyramide de complicités.",
         "<b>Appel :</b> il suffirait de cesser d'obéir pour être libre (« soyez résolus à ne plus servir, et vous voilà libres »).",
         "<b>Enjeu du parcours :</b> penser les conditions de la liberté et de la résistance à l'oppression.",
         "<b>Postérité :</b> source de la pensée de la désobéissance civile."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Fontenelle, Entretiens sur la pluralité des mondes', 'Parcours : « Le goût de la science »',
        ["<b>Contexte :</b> 1686, à l'aube des Lumières. Œuvre de <b>vulgarisation scientifique</b>.",
         "<b>Forme :</b> dialogues galants, la nuit dans un jardin, entre un philosophe et une marquise, sur l'astronomie.",
         "<b>Thèses :</b> héliocentrisme, pluralité des mondes peut-être habités ; la raison et l'observation contre les préjugés.",
         "<b>Projet :</b> rendre la science <b>accessible et plaisante</b>, notamment à un public féminin.",
         "<b>Enjeu du parcours :</b> le plaisir de connaître, la diffusion du savoir."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Graffigny, Lettres d\'une Péruvienne', 'Parcours : « Un nouvel univers s\'est offert à mes yeux »',
        ["<b>Contexte :</b> 1747, roman épistolaire à succès. Regard d'une étrangère sur la société française.",
         "<b>Intrigue :</b> Zilia, princesse inca enlevée par les Espagnols puis conduite en France, écrit à son fiancé Aza.",
         "<b>Critique :</b> de la société, de la condition et de l'éducation des femmes (regard « éloigné », comme les Lettres persanes).",
         "<b>Originalité :</b> Zilia refuse le mariage et choisit l'autonomie par le <b>savoir</b> et l'écriture — fin émancipatrice.",
         "<b>Enjeu du parcours :</b> la découverte, l'étonnement, l'ouverture au monde et à soi."]),
    ); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Distinguez convaincre et persuader.",
         "Convaincre = s'adresser à la raison (arguments, preuves) ; persuader = toucher les émotions (registres, exemples frappants)."),
        ('Q2', "Argumentation directe vs indirecte ?",
         "Directe : la thèse est explicite (essai, discours). Indirecte : la thèse passe par une fiction (fable, conte, dialogue)."),
        ('Q3', "Quelle est la thèse du Discours de la servitude volontaire ?",
         "Les peuples obéissent volontairement au tyran ; il suffirait de cesser d'obéir pour redevenir libres."),
        ('Q4', "Quel est le projet de Fontenelle dans les Entretiens ?",
         "Vulgariser la science (astronomie) en la rendant accessible et plaisante, dans des dialogues galants."),
        ('Q5', "En quoi les Lettres d'une Péruvienne sont-elles émancipatrices ?",
         "Zilia choisit l'autonomie et le savoir plutôt que le mariage, et porte un regard critique sur la société et la condition féminine."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    box_block(s, [
        ('Dissertation', 'Fiction et argumentation',
         "« La fiction est-elle un moyen efficace pour défendre des idées ? » (avec l'œuvre et le parcours).",
         "<b>I. La fiction rend les idées vivantes et accessibles</b> (plaisir, exemples concrets, identification ; dialogue de Fontenelle, roman de Graffigny). "
         "<b>II. Elle permet de contourner la censure et de toucher</b> (détour, ironie, regard éloigné ; critique sociale indirecte). "
         "<b>III. Mais l'argumentation directe garde une force propre</b> (clarté, appel explicite ; La Boétie). "
         "<b>Ccl :</b> fiction et argumentation directe sont complémentaires ; l'efficacité dépend du but et du public."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH07 — LE THÉÂTRE (XVIIe-XXIe)
# ════════════════════════════════════════════════════════════════════════════
def build_ch07():
    s = []
    s += [P('OBJET D\'ÉTUDE · CH 07', 'ch_num'), P('Le Théâtre (XVIIe-XXIe)', 'ch_title'),
          P('Repères du genre + fiches œuvres (session 2027)', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — REPÈRES DU GENRE')); s.append(sp(8))
    s.append(tbox([
        ("Le théâtre est un <b>texte</b> destiné à la <b>représentation</b> : il se lit ET se joue (didascalies, mise en scène, jeu).", 'def_body'),
        ("<b>Double énonciation :</b> un personnage parle à un autre, mais aussi au public.", 'def_body'),
        ("<b>Genres :</b> tragédie (fatalité, registre noble), comédie (faire rire et corriger les mœurs), drame (mélange, XIXe).", 'def_body'),
        ("<b>Règles classiques (XVIIe) :</b> trois unités (action, lieu, temps), bienséance, vraisemblance.", 'def_body'),
        ("<b>Le comique :</b> de mots, de gestes, de situation (quiproquo), de caractère. <b>Procédés :</b> monologue, aparté, stichomythie, coup de théâtre.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='L\'essentiel sur le théâtre')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — FICHES ŒUVRES AU PROGRAMME', color=DARK_NAVY)); s.append(sp(8))
    s.append(oeuvre_fiche(
        'Corneille, Le Menteur', 'Parcours : « Mensonge et comédie »',
        ["<b>Contexte :</b> comédie de 1644. Corneille y excelle dans un registre léger (avant ses grandes tragédies).",
         "<b>Intrigue :</b> Dorante, jeune homme brillant et <b>menteur</b> invétéré, multiplie inventions et quiproquos amoureux.",
         "<b>Ressort :</b> le mensonge est un <b>art</b> et un moteur comique ; il rapproche le menteur du dramaturge (le théâtre est illusion).",
         "<b>Enjeu du parcours :</b> les liens entre mensonge, imagination et plaisir théâtral.",
         "<b>Citation-clé :</b> l'aisance verbale de Dorante fait du mensonge un véritable spectacle."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Musset, On ne badine pas avec l\'amour', 'Parcours : « Les jeux du cœur et de la parole »',
        ["<b>Contexte :</b> « proverbe » dramatique de 1834 (théâtre romantique).",
         "<b>Intrigue :</b> Perdican et Camille s'aiment mais leur <b>orgueil</b> et leurs jeux de paroles les perdent ; Rosette en meurt.",
         "<b>Mélange :</b> comédie (chœur, personnages grotesques) et <b>tragédie</b> (issue funeste) — esthétique romantique du mélange des genres.",
         "<b>Sens du titre :</b> jouer avec les sentiments (« badiner ») est dangereux et peut tuer.",
         "<b>Enjeu du parcours :</b> la parole comme jeu périlleux du cœur."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Sarraute, Pour un oui ou pour un non', 'Parcours : « Théâtre et dispute »',
        ["<b>Contexte :</b> pièce de 1982 ; « nouveau théâtre », théâtre du <b>langage</b>.",
         "<b>Intrigue :</b> deux amis (H1 et H2) se brouillent pour un « presque rien » : un ton de voix sur « c'est bien… ça ».",
         "<b>Originalité :</b> la <b>sous-conversation</b> — sous les mots banals affleurent des tensions, des non-dits, des blessures.",
         "<b>Forme :</b> dialogue dépouillé, sans intrigue traditionnelle ; le conflit naît de la parole elle-même.",
         "<b>Enjeu du parcours :</b> comment une dispute minuscule révèle l'abîme entre deux êtres."]),
    ); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Qu'est-ce que la double énonciation au théâtre ?",
         "Un personnage s'adresse à un autre personnage et, simultanément, au public."),
        ('Q2', "Citez les trois unités classiques.",
         "Unité d'action, de lieu, de temps (auxquelles s'ajoutent bienséance et vraisemblance)."),
        ('Q3', "Pourquoi le mensonge de Dorante est-il « théâtral » ?",
         "Parce que mentir, c'est inventer une fiction et la mettre en scène : le menteur fait comme le dramaturge."),
        ('Q4', "Quel mélange de genres caractérise la pièce de Musset ?",
         "Comédie et tragédie (drame romantique) : le ton léger bascule dans une issue funeste."),
        ('Q5', "Qu'est-ce que la sous-conversation chez Sarraute ?",
         "Les mouvements intérieurs (tensions, non-dits) qui affleurent sous les paroles apparemment banales."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    box_block(s, [
        ('Dissertation', 'Le conflit au théâtre',
         "« Le théâtre est-il avant tout l'art du conflit ? » (avec l'œuvre et le parcours étudiés).",
         "<b>I. Le conflit, moteur de l'action dramatique</b> (oppositions de personnages, de valeurs, de désirs ; ressort comique ou tragique). "
         "<b>II. Le conflit peut être intérieur ou naître du langage</b> (dilemme, sous-conversation ; Sarraute, Musset). "
         "<b>III. Mais le théâtre est aussi spectacle, jeu et plaisir</b> (illusion, comique, mise en scène ; Corneille). "
         "<b>Ccl :</b> le conflit est central mais le théâtre est aussi fête de la parole et du spectacle."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH08 — LE ROMAN ET LE RÉCIT (les deux séries d'œuvres)
# ════════════════════════════════════════════════════════════════════════════
def build_ch08():
    s = []
    s += [P('OBJET D\'ÉTUDE · CH 08', 'ch_num'), P('Le Roman et le Récit', 'ch_title'),
          P('Repères + fiches œuvres (objet renouvelé : deux séries)', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — REPÈRES DU GENRE')); s.append(sp(8))
    s.append(tbox([
        ("Le roman est un genre <b>protéiforme</b> : récit de fiction en prose, du Moyen Âge au XXIe siècle.", 'def_body'),
        ("<b>Narrateur et focalisation :</b> narrateur interne/externe ; points de vue (zéro/omniscient, interne, externe).", 'def_body'),
        ("<b>Le personnage :</b> héros, anti-héros, personnage en marge ; il porte une vision du monde.", 'def_body'),
        ("<b>Courants :</b> roman courtois (Moyen Âge), réalisme (Balzac, Stendhal), naturalisme (Zola), récits du moi et du monde (XXe-XXIe).", 'def_body'),
        ("<b>Fonctions :</b> divertir (romanesque), peindre la société, explorer l'intériorité, dire le monde et la mémoire.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='L\'essentiel sur le roman')); s.append(sp(7))
    s.append(tbox([
        ("<b>Important :</b> l'objet d'étude « roman » a été renouvelé. Selon l'année de ta classe, tu étudies <b>une</b> œuvre parmi <b>deux séries possibles</b>. Repère ci-dessous celle de ton professeur.", 'def_body'),
    ], bg=RED_BG, brd=RED_BRD)); s.append(sp(10))

    s.append(section_hdr('PARTIE 2 — SÉRIE RENOUVELÉE (programmes récents)', color=DARK_NAVY)); s.append(sp(8))
    s.append(oeuvre_fiche(
        'Chrétien de Troyes, Le Chevalier de la charrette', 'Parcours : « Le roman et l\'invention de l\'amour »',
        ["<b>Contexte :</b> roman courtois en vers (XIIe s.), à lire en édition bilingue. Matière de Bretagne (légende arthurienne).",
         "<b>Intrigue :</b> Lancelot part délivrer la reine Guenièvre enlevée ; il accepte l'humiliation de la charrette par amour.",
         "<b>Amour courtois (fin'amor) :</b> dévotion absolue à la dame, épreuves, tension entre honneur et passion.",
         "<b>Enjeu du parcours :</b> comment le roman invente une certaine idée de l'amour."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Zola, Pot-Bouille', 'Parcours : « Dévoiler les rouages de la société »',
        ["<b>Contexte :</b> roman naturaliste (1882), cycle des Rougon-Macquart. Satire de la <b>bourgeoisie</b>.",
         "<b>Cadre :</b> un immeuble bourgeois parisien, façade respectable cachant adultères, hypocrisies et calculs.",
         "<b>Projet naturaliste :</b> observer et « dévoiler » les mécanismes sociaux et les déterminismes.",
         "<b>Enjeu du parcours :</b> le roman comme révélateur critique des rouages de la société."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Schwarz-Bart, Pluie et vent sur Télumée Miracle', 'Parcours : « Tisser les mémoires, habiter le monde »',
        ["<b>Contexte :</b> roman de 1972, en Guadeloupe ; mémoire de l'esclavage et de la <b>créolité</b>.",
         "<b>Intrigue :</b> la vie de Télumée, dans une lignée de femmes fortes (transmission, dignité face à l'adversité).",
         "<b>Style :</b> langue poétique mêlant français et créole ; nature tropicale, oralité, proverbes.",
         "<b>Enjeu du parcours :</b> tisser la mémoire collective et individuelle pour habiter le monde."]),
    ); s.append(sp(10))

    s.append(section_hdr('PARTIE 3 — SÉRIE PRÉCÉDENTE (maintenue jusqu\'à récemment)', color=DARK_GREEN)); s.append(sp(8))
    s.append(oeuvre_fiche(
        'Abbé Prévost, Manon Lescaut', 'Parcours : « Personnages en marge, plaisirs du romanesque »',
        ["<b>Contexte :</b> roman-mémoires (1731). Passion scandaleuse et fatale.",
         "<b>Intrigue :</b> le chevalier des Grieux sacrifie tout (rang, morale) pour Manon, séduisante et inconstante.",
         "<b>Personnages en marge :</b> tricherie, prison, exil — des héros hors des normes sociales.",
         "<b>Enjeu du parcours :</b> le plaisir romanesque né de la passion et de la transgression."],
        bg=GREEN_BG, brd=GREEN_BRD,
    )); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Balzac, La Peau de chagrin', 'Parcours : « Les romans de l\'énergie : création et destruction »',
        ["<b>Contexte :</b> roman de 1831, entre réalisme et fantastique.",
         "<b>Intrigue :</b> Raphaël obtient une peau magique qui exauce ses désirs mais rétrécit — et raccourcit sa vie — à chaque vœu.",
         "<b>Symbole :</b> tension entre <b>désir</b> (énergie vitale) et sa consommation destructrice.",
         "<b>Enjeu du parcours :</b> l'énergie comme force de création et de destruction."],
        bg=GREEN_BG, brd=GREEN_BRD,
    )); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Colette, Sido suivi de Les Vrilles de la vigne', 'Parcours : « La célébration du monde »',
        ["<b>Contexte :</b> textes de Colette (1929-1930) célébrant l'enfance, la mère (Sido) et la nature.",
         "<b>Thèmes :</b> les sens, le jardin, les animaux, le lien à la mère ; un regard émerveillé sur le vivant.",
         "<b>Style :</b> écriture sensorielle et poétique, attention au détail concret.",
         "<b>Enjeu du parcours :</b> la littérature comme célébration du monde et des sensations."],
        bg=GREEN_BG, brd=GREEN_BRD,
    )); s.append(sp(10))

    s.append(section_hdr('PARTIE 4 — QUIZ & SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Qu'est-ce que la focalisation interne ?",
         "Le récit est filtré par le regard et la conscience d'un personnage (on ne sait que ce qu'il sait)."),
        ('Q2', "Qu'est-ce qu'un personnage en marge ? Donnez un exemple.",
         "Un personnage hors des normes sociales (Manon et des Grieux ; les marginaux romanesques) : sa transgression nourrit le romanesque."),
        ('Q3', "Quel est le projet du roman naturaliste ?",
         "Observer et dévoiler les déterminismes sociaux et héréditaires (Zola), comme une « expérience »."),
        ('Q4', "Pourquoi le roman est-il dit « protéiforme » ?",
         "Parce qu'il prend des formes très variées (courtois, réaliste, naturaliste, poétique, mémoriel) à travers les siècles."),
    ])
    s.append(sp(2))
    box_block(s, [
        ('Dissertation', 'Le personnage de roman',
         "« Le roman doit-il représenter le réel ou nous en faire rêver ? » (avec l'œuvre et le parcours).",
         "<b>I. Le roman peint le réel</b> (réalisme/naturalisme, peinture sociale ; Zola). "
         "<b>II. Mais il fait aussi rêver et célèbre le romanesque</b> (passion, aventure, merveilleux, célébration ; Manon Lescaut, Chrétien de Troyes, Colette). "
         "<b>III. Souvent il fait les deux : transfigurer le réel</b> (énergie balzacienne, mémoire poétique ; Balzac, Schwarz-Bart). "
         "<b>Ccl :</b> le roman oscille entre miroir du monde et puissance d'imaginaire — et c'est sa richesse."),
    ])
    return s


if __name__ == '__main__':
    render_chapter('CH06_Litterature_Idees.pdf',  6, 'Littérature d\'idées', build_ch06)
    render_chapter('CH07_Theatre.pdf',            7, 'Le théâtre',           build_ch07)
    render_chapter('CH08_Roman.pdf',              8, 'Le roman',             build_ch08)
