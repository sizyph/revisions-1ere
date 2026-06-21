#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CH04 outils (mouvements, figures, registres, versification), CH05 poésie + œuvres."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (
    P, bul, sp, hr, section_hdr, tbox, ans_box, render_chapter,
    LBLUE_BG, LBLUE_BRD, YELLOW_BG, YELLOW_BRD, RED_BG, RED_BRD,
    GREEN_BG, GREEN_BRD, DARK_NAVY, DARK_RED, DARK_GREEN,
)
from gen_part1 import quiz_block, step_block, box_block
from reportlab.platypus import KeepTogether


def oeuvre_fiche(titre, sous, lignes, bg=YELLOW_BG, brd=YELLOW_BRD):
    items = [(f'<b>{titre}</b> — <i>{sous}</i>', 'def_body')]
    items += [(l, 'def_body') for l in lignes]
    return tbox(items, bg=bg, brd=brd)


# ════════════════════════════════════════════════════════════════════════════
# CH04 — OUTILS D'ANALYSE LITTÉRAIRE
# ════════════════════════════════════════════════════════════════════════════
def build_ch04():
    s = []
    s += [P('OUTILS · CH 04', 'ch_num'), P('Outils d\'analyse littéraire', 'ch_title'),
          P('Mouvements · Figures de style · Registres · Versification', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — LES MOUVEMENTS LITTÉRAIRES')); s.append(sp(8))
    s.append(tbox([
        ("<b>Humanisme</b> (XVIe) — confiance en l'homme, savoir, Antiquité. Rabelais, Montaigne, Du Bellay.", 'def_body'),
        ("<b>Baroque</b> (fin XVIe-XVIIe) — mouvement, instabilité, illusion, démesure. D'Aubigné, Corneille (1res œuvres).", 'def_body'),
        ("<b>Classicisme</b> (XVIIe) — mesure, raison, règles, « plaire et instruire ». Molière, Racine, La Fontaine, La Bruyère.", 'def_body'),
        ("<b>Lumières</b> (XVIIIe) — raison, critique, progrès, tolérance. Voltaire, Rousseau, Diderot, Montesquieu.", 'def_body'),
        ("<b>Romantisme</b> (1ère moitié XIXe) — sentiments, moi, nature, lyrisme, engagement. Hugo, Lamartine, Musset.", 'def_body'),
        ("<b>Réalisme / Naturalisme</b> (2e moitié XIXe) — peindre le réel, la société, le déterminisme. Balzac, Flaubert, Zola.", 'def_body'),
        ("<b>Parnasse / Symbolisme</b> (2e moitié XIXe) — « l'art pour l'art » ; suggérer, musicalité, correspondances. Baudelaire, Verlaine, Rimbaud, Mallarmé.", 'def_body'),
        ("<b>Surréalisme</b> (XXe) — inconscient, rêve, écriture automatique, liberté. Breton, Éluard, Aragon.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Frise des mouvements (à mémoriser)')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — LES FIGURES DE STYLE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>Analogie :</b> comparaison (outil : comme), métaphore (sans outil), personnification, allégorie (idée abstraite incarnée).", 'def_body'),
        ("<b>Substitution :</b> métonymie (« boire un verre »), périphrase (« l'astre du jour » = soleil), synecdoque.", 'def_body'),
        ("<b>Opposition :</b> antithèse (idées opposées), oxymore (« soleil noir »), chiasme (structure ABBA).", 'def_body'),
        ("<b>Amplification / atténuation :</b> hyperbole (exagération), gradation, anaphore (répétition en tête), euphémisme, litote (« ne pas être laid »).", 'def_body'),
        ("<b>Sonorités / rythme :</b> allitération (consonnes), assonance (voyelles), parallélisme, énumération.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Classement par fonction')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — LES REGISTRES', color=DARK_GREEN)); s.append(sp(8))
    s.append(tbox([
        ("<b>Lyrique</b> : expression des sentiments (je, exclamations, thèmes : amour, fuite du temps).", 'def_body'),
        ("<b>Épique</b> : amplification, héroïsme, démesure (hyperboles, pluriels).", 'def_body'),
        ("<b>Tragique</b> : fatalité, mort, impuissance face au destin.", 'def_body'),
        ("<b>Comique</b> : faire rire (de mots, de gestes, de situation, de caractère).", 'def_body'),
        ("<b>Pathétique</b> : émouvoir, susciter la pitié.", 'def_body'),
        ("<b>Satirique / polémique / ironique</b> : critiquer, attaquer, dire le contraire pour dénoncer.", 'def_body'),
        ("<b>Didactique</b> : instruire ; <b>fantastique</b> : intrusion du surnaturel et du doute.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Reconnaître un registre')); s.append(sp(12))

    s.append(section_hdr('PARTIE 4 — LA VERSIFICATION & QUIZ', color=DARK_RED)); s.append(sp(8))
    s.append(tbox([
        ("<b>Mètre :</b> alexandrin (12 syllabes), décasyllabe (10), octosyllabe (8). Compter le <b>e</b> muet (prononcé sauf devant voyelle ou en fin de vers).", 'def_body'),
        ("<b>Hémistiche / césure :</b> l'alexandrin se coupe en deux moitiés de 6 syllabes (6//6).", 'def_body'),
        ("<b>Rimes :</b> disposition — plates (AABB), croisées (ABAB), embrassées (ABBA). Qualité — pauvres (1 son), suffisantes (2), riches (3+).", 'def_body'),
        ("<b>Diérèse</b> (« li-on » en 2 syllabes) / <b>synérèse</b> (1 syllabe).", 'def_body'),
        ("<b>Enjambement</b> (la phrase déborde sur le vers suivant), <b>rejet</b> (court élément rejeté), <b>contre-rejet</b>.", 'def_body'),
        ("<b>Strophes :</b> distique (2), tercet (3), quatrain (4), sizain (6). <b>Sonnet</b> : 2 quatrains + 2 tercets.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='Mémo de versification')); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Combien de syllabes dans un alexandrin, et où se place la césure ?",
         "12 syllabes, césure à l'hémistiche (6//6)."),
        ('Q2', "Différence entre métaphore et comparaison ?",
         "La comparaison a un outil (comme, tel, semblable à) ; la métaphore rapproche sans outil."),
        ('Q3', "Qu'est-ce qu'un oxymore ? Donnez un exemple.",
         "L'alliance de deux termes contradictoires : « soleil noir », « obscure clarté »."),
        ('Q4', "À quel mouvement rattacher Zola, et quelle est sa visée ?",
         "Au naturalisme : peindre le réel et le déterminisme social/héréditaire (« roman expérimental »)."),
        ('Q5', "Qu'est-ce qu'un enjambement et quel effet produit-il ?",
         "La continuation d'une phrase au-delà du vers ; il crée un effet de fluidité, de débordement ou met en relief le rejet."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH05 — OBJET D'ÉTUDE : LA POÉSIE (+ FICHES ŒUVRES)
# ════════════════════════════════════════════════════════════════════════════
def build_ch05():
    s = []
    s += [P('OBJET D\'ÉTUDE · CH 05', 'ch_num'), P('La Poésie (XIXe-XXIe)', 'ch_title'),
          P('Repères du genre + fiches œuvres au programme (session 2028)', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — REPÈRES DU GENRE')); s.append(sp(8))
    s.append(tbox([
        ("La poésie travaille le <b>langage</b> pour sa musicalité, ses images, sa densité. Elle <b>suggère</b> plus qu'elle ne dit.", 'def_body'),
        ("<b>Fonctions :</b> exprimer l'intime (lyrisme), célébrer, dénoncer (poésie engagée), explorer/renouveler le langage (poésie moderne).", 'def_body'),
        ("<b>Formes :</b> formes fixes (sonnet, ode), vers libéré puis <b>vers libre</b>, <b>poème en prose</b> (Baudelaire, Rimbaud, Ponge).", 'def_body'),
        ("<b>Évolution :</b> du lyrisme romantique → Parnasse et Symbolisme (Baudelaire, Verlaine, Rimbaud, Mallarmé) → modernité (Apollinaire, surréalistes) → poésie contemporaine.", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='L\'essentiel sur la poésie')); s.append(sp(12))

    s.append(section_hdr('PARTIE 2 — FICHES ŒUVRES AU PROGRAMME', color=DARK_NAVY)); s.append(sp(8))
    s.append(oeuvre_fiche(
        'Rimbaud, Cahier de Douai', 'Parcours : « Émancipations créatrices »',
        ["<b>Contexte :</b> 22 poèmes confiés à Paul Demeny en 1870 ; Rimbaud a 15-16 ans. Poésie de jeunesse, avant les grandes œuvres.",
         "<b>Thèmes :</b> liberté et fugue (« Ma Bohème », « Sensation »), révolte contre la société, l'Église et la bourgeoisie, sensualité, critique de la guerre (« Le Dormeur du val », « Le Mal », « Rages de Césars »).",
         "<b>Émancipation :</b> du jeune poète (face à l'ordre établi) et de la forme (le sonnet est détourné, la nature et le corps célébrés).",
         "<b>Poèmes-clés :</b> « Le Dormeur du val » (chute tragique : le soldat est mort), « Ma Bohème », « Roman », « Au Cabaret-Vert ».",
         "<b>Citation :</b> « Je m'en allais, les poings dans mes poches crevées… » (Ma Bohème)."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Ponge, La Rage de l\'expression', 'Parcours : « Dans l\'atelier du poète »',
        ["<b>Contexte :</b> recueil de 1952. Ponge donne à voir le <b>travail</b> du poème : brouillons, reprises, tâtonnements.",
         "<b>Projet :</b> le « parti pris des choses » — décrire les objets (le mimosa, l'œillet, le bois de pins, la guêpe) au plus près, en renouvelant le langage.",
         "<b>Originalité :</b> métapoésie — le poème montre sa propre fabrication ; la « rage » est l'effort obstiné d'exprimer le réel.",
         "<b>Textes-clés :</b> « Le Carnet du bois de pins », « Le Mimosa », « La Mounine ».",
         "<b>Enjeu :</b> émancipation à l'égard du lyrisme : la poésie devient recherche et atelier."]),
    ); s.append(sp(6))
    s.append(oeuvre_fiche(
        'Hélène Dorion, Mes forêts', 'Parcours : « La poésie, la nature, l\'intime »',
        ["<b>Contexte :</b> recueil de 2021 d'une poète québécoise contemporaine — première autrice vivante au programme du bac.",
         "<b>Thèmes :</b> la forêt comme métaphore de l'<b>intériorité</b>, du <b>vivant</b>, de la mémoire et du <b>temps</b> ; sensibilité écologique.",
         "<b>Forme :</b> vers libres, fragments, images de la nature ; une section dialogue avec Rimbaud (« Une lettre de Rimbaud »).",
         "<b>Sections :</b> « Mes forêts », « Une chambre dans les arbres », « Le bruissement du temps », « L'écorce incertaine ».",
         "<b>Enjeu :</b> relier l'intime et le monde naturel ; la forêt nous traverse autant que nous la traversons."]),
    ); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Quel est le parcours associé au Cahier de Douai de Rimbaud ?",
         "« Émancipations créatrices » : libération du poète et de la forme poétique."),
        ('Q2', "En quoi La Rage de l'expression de Ponge est-elle une métapoésie ?",
         "Le recueil montre le travail du poème (brouillons, reprises) : il prend pour sujet sa propre fabrication."),
        ('Q3', "Quelle métaphore centrale structure Mes forêts de Dorion ?",
         "La forêt comme image de l'intériorité, du vivant et du temps — lien entre la nature et l'intime."),
        ('Q4', "Citez deux fonctions de la poésie.",
         "Par exemple : exprimer l'intime (lyrisme) et explorer/renouveler le langage (modernité)."),
        ('Q5', "Qu'est-ce qu'un poème en prose ?",
         "Un poème sans vers ni mètre régulier, qui conserve les images, le rythme et la densité poétiques."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    box_block(s, [
        ('Dissertation', 'La poésie et le réel',
         "« La poésie ne sert-elle qu'à exprimer des sentiments ? » (à traiter avec l'œuvre et le parcours étudiés en classe).",
         "<b>I. La poésie, langage privilégié de l'intime</b> (lyrisme : amour, fuite du temps, mélancolie ; Rimbaud, Dorion). "
         "<b>II. Mais elle dit aussi le monde et le réel</b> (poésie descriptive, engagée, du quotidien et des choses ; Ponge, Rimbaud critique de la guerre). "
         "<b>III. Et elle est exploration du langage lui-même</b> (travail de la forme, métapoésie, renouvellement ; Ponge, modernité). "
         "<b>Ccl :</b> la poésie excède l'expression des sentiments : elle est aussi connaissance du monde et recherche sur le langage."),
        ('Commentaire', 'Préparer un texte poétique',
         "Méthode express pour commenter un poème inconnu.",
         "Repérer : forme (mètre, strophes, rimes), énonciation (je lyrique ?), réseaux lexicaux, images (métaphores), sonorités et rythme. "
         "Problématiser (quel est l'enjeu : célébrer ? troubler ? dénoncer ?). Bâtir 2-3 axes croisant forme et sens. Toujours : procédé → effet → sens."),
    ])
    return s


if __name__ == '__main__':
    render_chapter('CH04_Outils_Analyse.pdf',  4, 'Outils d\'analyse', build_ch04)
    render_chapter('CH05_Poesie.pdf',          5, 'La poésie',         build_ch05)
