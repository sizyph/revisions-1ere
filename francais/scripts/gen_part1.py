#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FRANÇAIS — CH01 commentaire, CH02 dissertation, CH03 oral (EAF)."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from reportlab.platypus import KeepTogether


def quiz_block(s, quiz):
    for qid, q, a in quiz:
        s.append(KeepTogether([P(f'<b>{qid}.</b> {q}', 'q_hdr'), sp(3), ans_box(a), sp(8)]))

def step_block(s, steps):
    for t, sub, body in steps:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3)]
        for b in body: items.append(bul(b))
        items.append(sp(10))
        s.append(KeepTogether(items))

def box_block(s, chs, title_color=DARK_RED, label='Corrigé'):
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P(f'<b>{label} :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))


# ════════════════════════════════════════════════════════════════════════════
# CH01 — LE COMMENTAIRE LITTÉRAIRE
# ════════════════════════════════════════════════════════════════════════════
def build_ch01():
    s = []
    s += [P('MÉTHODE · CH 01', 'ch_num'), P('Le Commentaire littéraire', 'ch_title'),
          P('Épreuve écrite (EAF) · Analyser un texte et son sens', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — PRINCIPES')); s.append(sp(8))
    s.append(tbox([
        ("Le <b>commentaire</b> est une démonstration organisée qui montre <b>comment</b> un texte produit du sens et des effets.", 'def_body'),
        ("Il ne raconte pas le texte (≠ paraphrase) et ne se contente pas de lister des procédés : il <b>interprète</b>.", 'def_body'),
        ("Principe-clé : toujours lier <b>un procédé → un effet → un sens</b> (« l'auteur emploie X, ce qui produit Y, et signifie Z »).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Qu\'est-ce qu\'un commentaire ?')); s.append(sp(7))

    s.append(tbox([
        ("Sur 20 points. Le candidat choisit le commentaire OU la dissertation.", 'def_body'),
        ("On attend : une <b>problématique</b>, un <b>plan</b> en 2-3 axes (parties) thématiques ou orientés sens, des <b>analyses précises</b> appuyées sur des citations.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='L\'épreuve')); s.append(sp(10))

    s.append(section_hdr('PARTIE 2 — LA MÉTHODE PAS À PAS', color=DARK_NAVY)); s.append(sp(8))
    step_block(s, [
        ('Étape 1', 'Lecture analytique (au brouillon)',
         ["Lire plusieurs fois ; repérer le thème, le registre, l'énonciation, la structure.",
          "Relever les procédés (lexique, figures, syntaxe, sonorités, rythme) AVEC leur effet.",
          "Regrouper les remarques par grandes idées (= futurs axes)."]),
        ('Étape 2', 'Problématique',
         ["Formuler une question qui oriente toute la lecture (l'enjeu majeur du texte).",
          "Ex. : « Comment le poète transforme-t-il une scène banale en expérience sensible ? »"]),
        ('Étape 3', 'Plan',
         ["2 ou 3 <b>axes</b> (parties), chacun en 2-3 <b>sous-parties</b>.",
          "Les axes répondent à la problématique et progressent (du plus évident au plus profond).",
          "Éviter le plan « fond / forme » : croiser toujours forme et sens."]),
        ('Étape 4', 'Rédaction',
         ["<b>Introduction</b> : présentation (auteur, œuvre, contexte, situation du passage) → lecture → problématique → annonce du plan.",
          "<b>Développement</b> : chaque sous-partie = une idée + citations analysées + interprétation. Transitions entre axes.",
          "<b>Conclusion</b> : bilan répondant à la problématique + ouverture (autre texte, autre œuvre, parcours)."]),
    ])

    s.append(section_hdr('PARTIE 3 — EXEMPLE RÉDIGÉ (extrait)', color=DARK_GREEN)); s.append(sp(8))
    s.append(tbox([
        ("<b>Support :</b> un poème lyrique décrivant un paysage au crépuscule.", 'def_body'),
        ("<b>Problématique :</b> comment le paysage devient-il le miroir d'un état d'âme ?", 'def_body'),
        ("<b>Axe I — Un tableau sensoriel du crépuscule.</b> Sous-partie : le lexique des couleurs et de la lumière déclinante (« or », « ombre ») crée une atmosphère ; analyse d'une métaphore filée de la lumière. Effet : immersion sensorielle.", 'def_body'),
        ("<b>Axe II — Du paysage au sentiment (le lyrisme).</b> Sous-partie : la première personne et les exclamations traduisent l'émotion ; le rythme (enjambements) mime le flux intérieur. Sens : le paysage est intériorisé.", 'def_body'),
        ("<b>Phrase-type d'analyse :</b> « L'enjambement du vers 4 au vers 5, en suspendant la phrase, mime l'hésitation du regard et traduit le trouble du locuteur. »", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Mise en œuvre')); s.append(sp(10))

    s.append(section_hdr('PARTIE 4 — QUIZ & ERREURS À ÉVITER', color=DARK_RED)); s.append(sp(8))
    box_block(s, [
        ('Erreur 1', 'La paraphrase',
         "« Le poète dit que le soir tombe et qu'il est triste. »",
         "Reformuler n'est pas analyser. Il faut nommer le procédé (lexique mélancolique, rythme) et expliquer l'effet produit."),
        ('Erreur 2', 'Le catalogue de procédés',
         "« On trouve une métaphore, une allitération, une anaphore. »",
         "Lister sans interpréter ne vaut rien. Chaque procédé doit être relié à un effet et à un sens."),
        ('Erreur 3', 'Le plan « fond / forme »',
         "Partie 1 = les idées, Partie 2 = le style.",
         "Toujours croiser forme et sens dans chaque axe : la forme SERT le sens."),
    ])
    s.append(sp(2))
    quiz_block(s, [
        ('Q1', "Quelle est la règle d'or de l'analyse d'un procédé ?",
         "Procédé → effet → sens. Ne jamais relever un procédé sans expliquer ce qu'il produit."),
        ('Q2', "Que contient une introduction de commentaire ?",
         "Présentation (auteur/œuvre/contexte/situation), lecture, problématique, annonce du plan."),
        ('Q3', "Pourquoi éviter le plan fond/forme ?",
         "Parce qu'il sépare artificiellement le sens et le style, alors que la forme produit le sens."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH02 — LA DISSERTATION SUR ŒUVRE
# ════════════════════════════════════════════════════════════════════════════
def build_ch02():
    s = []
    s += [P('MÉTHODE · CH 02', 'ch_num'), P('La Dissertation sur œuvre', 'ch_title'),
          P('Épreuve écrite (EAF) · Œuvre intégrale + parcours', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — PRINCIPES')); s.append(sp(8))
    s.append(tbox([
        ("La <b>dissertation</b> répond à une question portant sur une <b>œuvre au programme</b> et son <b>parcours</b>.", 'def_body'),
        ("Il faut mobiliser : sa <b>connaissance précise de l'œuvre</b> (personnages, scènes, citations), le <b>parcours associé</b>, et sa <b>culture littéraire</b> (lectures cursives).", 'def_body'),
        ("On juge la capacité à <b>problématiser</b>, à <b>argumenter</b> et à <b>illustrer</b> par des exemples tirés de l'œuvre.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Qu\'est-ce qu\'une dissertation littéraire ?')); s.append(sp(10))

    s.append(section_hdr('PARTIE 2 — MÉTHODE PAS À PAS', color=DARK_NAVY)); s.append(sp(8))
    step_block(s, [
        ('Étape 1', 'Analyser le sujet',
         ["Définir chaque terme ; repérer les présupposés et les enjeux.",
          "Attention aux mots de la consigne : « dans quelle mesure », « seulement », « peut-on réduire… ».",
          "Reformuler le sujet avec ses mots pour être sûr de l'avoir compris."]),
        ('Étape 2', 'Problématiser',
         ["Dégager la tension/le débat que pose le sujet (souvent une opposition).",
          "Formuler une problématique qui ne se contente pas de reprendre le sujet."]),
        ('Étape 3', 'Choisir un plan',
         ["<b>Plan dialectique</b> (thèse / antithèse / dépassement) : adapté aux sujets discutables (« peut-on dire que… »).",
          "<b>Plan thématique/analytique</b> : explore les facettes d'une notion (sujets « en quoi… »).",
          "Chaque partie = 2-3 sous-parties, chacune appuyée sur l'œuvre."]),
        ('Étape 4', 'Mobiliser les exemples',
         ["Puiser dans l'œuvre (scènes, personnages, citations) ET le parcours.",
          "Compléter par des œuvres lues (lectures cursives, culture personnelle).",
          "Un argument = une idée + un exemple précis + une analyse."]),
        ('Étape 5', 'Rédiger',
         ["Intro : amorce, présentation de l'œuvre, problématique, annonce du plan.",
          "Développement : parties équilibrées, transitions argumentées.",
          "Conclusion : réponse synthétique + ouverture."]),
    ])

    s.append(section_hdr('PARTIE 3 — EXEMPLE DE SUJET TRAITÉ', color=DARK_GREEN)); s.append(sp(8))
    s.append(tbox([
        ("<b>Sujet (type) :</b> « Le personnage de roman doit-il être un modèle pour le lecteur ? »", 'def_body'),
        ("<b>Problématique :</b> la valeur d'un personnage tient-elle à son exemplarité, ou à sa complexité humaine ?", 'def_body'),
        ("<b>I. Le personnage peut être un modèle</b> (héros vertueux, valeurs transmises, fonction édifiante).", 'def_body'),
        ("<b>II. Mais les personnages marquants sont souvent ambigus, voire négatifs</b> (anti-héros, personnages en marge : leur intérêt naît de leurs failles).", 'def_body'),
        ("<b>III. Le personnage vaut surtout par ce qu'il révèle</b> (du monde, de l'humain, du lecteur lui-même) : ni modèle ni repoussoir, mais miroir.", 'def_body'),
        ("<i>Illustrer chaque partie avec l'œuvre au programme et le parcours étudiés en classe.</i>", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Mise en œuvre')); s.append(sp(10))

    s.append(section_hdr('PARTIE 4 — QUIZ & ERREURS', color=DARK_RED)); s.append(sp(8))
    box_block(s, [
        ('Erreur 1', 'Réciter l\'œuvre',
         "Raconter l'intrigue sans répondre au sujet.",
         "L'œuvre est une réserve d'exemples AU SERVICE d'une démonstration, pas un résumé à restituer."),
        ('Erreur 2', 'Ignorer le parcours',
         "Ne parler que de l'œuvre sans le parcours associé.",
         "Le parcours élargit la réflexion : il faut l'intégrer (autres textes, problématique du parcours)."),
        ('Erreur 3', 'Plan déséquilibré',
         "Une thèse longue, une antithèse bâclée.",
         "Équilibrer les parties ; soigner les transitions qui font progresser le raisonnement."),
    ])
    s.append(sp(2))
    quiz_block(s, [
        ('Q1', "Quand choisir un plan dialectique ?",
         "Pour un sujet discutable, qui invite à peser le pour et le contre (« peut-on dire que… »)."),
        ('Q2', "Que doit mobiliser une dissertation sur œuvre ?",
         "L'œuvre au programme, le parcours associé, et la culture personnelle / lectures cursives."),
        ('Q3', "Un bon argument se compose de…",
         "une idée + un exemple précis (tiré de l'œuvre) + une analyse qui relie l'exemple à l'idée."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH03 — L'ORAL (EAF)
# ════════════════════════════════════════════════════════════════════════════
def build_ch03():
    s = []
    s += [P('MÉTHODE · CH 03', 'ch_num'), P('L\'Oral du Bac de français', 'ch_title'),
          P('Explication linéaire · Question de grammaire · Entretien', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — L\'ÉPREUVE')); s.append(sp(8))
    s.append(tbox([
        ("Durée : <b>20 min de préparation</b>, <b>20 min de passage</b>. Sur 20 points.", 'def_body'),
        ("<b>1re partie (12 pts) :</b> explication linéaire d'un texte étudié (8 pts) + question de grammaire (2 pts) + lecture à voix haute (2 pts).", 'def_body'),
        ("<b>2e partie (8 pts) :</b> entretien sur une <b>œuvre choisie</b> par le candidat (parmi les lectures de l'année).", 'def_body'),
        ("L'examinateur choisit le texte dans le <b>récapitulatif</b> (descriptif) préparé en classe.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Organisation')); s.append(sp(10))

    s.append(section_hdr('PARTIE 2 — L\'EXPLICATION LINÉAIRE', color=DARK_NAVY)); s.append(sp(8))
    step_block(s, [
        ('Principe', 'Suivre le fil du texte',
         ["Expliquer le texte <b>dans l'ordre</b> (linéairement), en suivant ses <b>mouvements</b> (étapes).",
          "≠ commentaire (qui regroupe par axes) : ici on progresse vers le sens au fil de la lecture."]),
        ('Structure', 'Introduction → mouvements → conclusion',
         ["<b>Intro</b> : situer (auteur, œuvre, passage), lire le texte, annoncer les mouvements et une problématique.",
          "<b>Développement</b> : analyser chaque mouvement (citation → procédé → effet → sens).",
          "<b>Conclusion</b> : bilan (réponse à la problématique) + ouverture."]),
        ('Conseil', 'Au fil du texte',
         ["Ne pas paraphraser : à chaque citation, nommer un procédé et l'interpréter.",
          "Montrer la progression du sens d'un mouvement à l'autre."]),
    ])

    s.append(section_hdr('PARTIE 3 — LA QUESTION DE GRAMMAIRE', color=DARK_GREEN)); s.append(sp(8))
    s.append(tbox([
        ("Sur 2 points. Porte sur une phrase du texte. Programme de 1re :", 'def_body'),
        ("• <b>La négation</b> (totale/partielle ; « ne… que » restrictif).", 'def_body'),
        ("• <b>L'interrogation</b> (totale/partielle ; directe/indirecte ; marques).", 'def_body'),
        ("• <b>Les propositions subordonnées</b> (relatives, conjonctives, interrogatives indirectes).", 'def_body'),
        ("<b>Méthode :</b> identifier la nature et la fonction → justifier par les marques → analyser l'effet de sens éventuel.", 'def_body'),
        ("<i>Ex. : « Je ne crains que Dieu » → négation restrictive « ne… que » = seulement ; met en relief l'unique objet de la crainte.</i>", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Méthode — Analyse grammaticale')); s.append(sp(10))

    s.append(section_hdr('PARTIE 4 — L\'ENTRETIEN & AUTO-ÉVALUATION', color=DARK_RED)); s.append(sp(8))
    box_block(s, [
        ('Entretien', 'Présenter et défendre une œuvre',
         "Le candidat présente une œuvre lue dans l'année et en discute avec l'examinateur (8 pts).",
         "Structure : présenter l'œuvre et l'auteur, expliquer son <b>choix</b> (ce qui a marqué, plu, interrogé), "
         "développer une lecture personnelle argumentée, puis dialoguer (écouter, nuancer, justifier). "
         "Préparer : un résumé, 2-3 passages marquants, des arguments personnels, des liens avec le programme."),
    ])
    s.append(sp(2))
    quiz_block(s, [
        ('Q1', "Différence entre explication linéaire et commentaire ?",
         "L'explication suit le texte dans l'ordre (mouvements) ; le commentaire regroupe par axes thématiques."),
        ('Q2', "Que vaut la question de grammaire et sur quoi porte-t-elle ?",
         "2 points ; sur la négation, l'interrogation ou les propositions subordonnées, dans une phrase du texte."),
        ('Q3', "Comment réussir l'entretien ?",
         "Présenter l'œuvre, justifier son choix par une lecture personnelle argumentée, puis dialoguer en nuançant."),
        ('Q4', "Que faut-il faire à chaque citation en explication linéaire ?",
         "Nommer un procédé et l'interpréter (procédé → effet → sens), sans paraphraser."),
    ])
    return s


if __name__ == '__main__':
    render_chapter('CH01_Methode_Commentaire.pdf',   1, 'Le commentaire',   build_ch01)
    render_chapter('CH02_Methode_Dissertation.pdf',  2, 'La dissertation',  build_ch02)
    render_chapter('CH03_Methode_Oral.pdf',          3, 'L\'oral (EAF)',    build_ch03)
