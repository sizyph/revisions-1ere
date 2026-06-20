#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HISTOIRE — CH01 Révolution & Empire, CH02 Restauration/révolutions, CH03 1848-1871."""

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

def exo_block(s, exos):
    for t, sub, stmt, hints in exos:
        items = [P(f'<b>{t}</b> — <i>{sub}</i>', 'ex_hdr'), sp(3), P(stmt, 'normal'), sp(3)]
        for h in hints: items.append(bul(h))
        items.append(sp(10))
        s.append(KeepTogether(items))

def chal_block(s, chs):
    for t, sub, stmt, sol in chs:
        s.append(tbox([
            P(f'<b>{t}</b> — <i>{sub}</i>', 'ch_hdr'), sp(4),
            P(stmt, 'normal'), sp(6),
            P('<b>Corrigé / plan :</b> ' + sol, 'normal'),
        ], bg=RED_BG, brd=RED_BRD))
        s.append(sp(10))


# ════════════════════════════════════════════════════════════════════════════
# CH01 — LA RÉVOLUTION FRANÇAISE ET L'EMPIRE (1789-1815)
# ════════════════════════════════════════════════════════════════════════════
def build_ch01():
    s = []
    s += [P('HISTOIRE · CH 01', 'ch_num'), P('La Révolution française et l\'Empire', 'ch_title'),
          P('1789-1815 · Une nouvelle conception de la nation', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment la Révolution puis l'Empire refondent-ils la nation et bouleversent-ils l'Europe ?", 'def_body'),
        ("La <b>nation</b> devient l'ensemble des citoyens égaux en droits, source de la souveraineté (et non plus le sujet d'un roi).", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu du chapitre')); s.append(sp(7))

    s.append(tbox([
        ("<b>1789 — la fin de l'Ancien Régime.</b> Crise financière, convocation des États généraux (mai). Le Tiers État se proclame <b>Assemblée nationale</b> (17 juin), serment du Jeu de paume (20 juin).", 'def_body'),
        ("Prise de la Bastille (<b>14 juillet 1789</b>). Abolition des privilèges (nuit du 4 août). <b>Déclaration des droits de l'Homme et du citoyen (26 août 1789)</b> : liberté, égalité, souveraineté nationale.", 'def_body'),
        ("<b>1791</b> : première Constitution, monarchie constitutionnelle. Fuite du roi à Varennes (juin 1791) : rupture de confiance.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. Refonder la nation (1789-1791)')); s.append(sp(7))

    s.append(tbox([
        ("<b>1792</b> : guerre contre l'Autriche et la Prusse. « <b>La patrie en danger</b> », bataille de Valmy (20 sept.). Proclamation de la <b>Ire République (22 sept. 1792)</b>.", 'def_body'),
        ("<b>1793</b> : exécution de Louis XVI (21 janvier). Guerre civile (Vendée), guerre étrangère. <b>la Terreur</b> (Comité de salut public, Robespierre) : ~16 000 condamnations à mort. Chute de Robespierre (9 thermidor, juillet 1794).", 'def_body'),
        ("<b>1795-1799</b> : le <b>Directoire</b>, régime instable, coups d'État. La République peine à se stabiliser.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. La République en guerre et la Terreur (1792-1799)')); s.append(sp(7))

    s.append(tbox([
        ("<b>9-10 novembre 1799</b> (18 brumaire) : coup d'État de <b>Bonaparte</b>. Consulat puis <b>Empire (1804)</b> : Napoléon Ier sacré empereur.", 'def_body'),
        ("<b>Stabilisation et héritage institutionnel :</b> Code civil (1804), Banque de France, lycées, préfets, Concordat (1801), Légion d'honneur. La méritocratie remplace les privilèges de naissance.", 'def_body'),
        ("<b>Ambivalence :</b> consolide des acquis révolutionnaires (égalité civile, propriété) MAIS régime autoritaire (censure, police, rétablissement de l'esclavage en 1802).", 'def_body'),
        ("<b>Conquêtes européennes</b> : diffusion des idées (Code civil, nation) mais aussi pillages et occupations → naissance de sentiments nationaux contre la France. Chute en <b>1814-1815</b> (Waterloo, 18 juin 1815).", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Napoléon : stabiliser et diffuser (1799-1815)')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & CHRONOLOGIE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>1789</b> — États généraux ; 14 juillet, Bastille ; 26 août, DDHC.", 'math'),
        ("<b>1791</b> — Constitution, monarchie constitutionnelle ; fuite à Varennes.", 'math'),
        ("<b>1792</b> — Valmy ; 22 septembre, Ire République.", 'math'),
        ("<b>1793-1794</b> — Exécution de Louis XVI ; la Terreur.", 'math'),
        ("<b>1799</b> — 18 brumaire, Bonaparte au pouvoir (Consulat).", 'math'),
        ("<b>1804</b> — Code civil ; sacre de Napoléon Ier (Empire).", 'math'),
        ("<b>1815</b> — Waterloo, fin de l'Empire.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Dates incontournables')); s.append(sp(6))
    s.append(tbox([
        ("<b>Souveraineté nationale</b> : le pouvoir émane de la nation (des citoyens), non du roi.", 'def_body'),
        ("<b>Citoyen</b> : individu titulaire de droits politiques et civils.", 'def_body'),
        ("<b>Suffrage censitaire</b> : droit de vote réservé aux plus imposés.", 'def_body'),
        ("<b>Terreur</b> : politique de répression d'État (1793-94) pour sauver la République.", 'def_body'),
        ("<b>Code civil (1804)</b> : unification du droit ; égalité civile, propriété, laïcité de l'état civil.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Notions-clés à maîtriser')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Que proclame la DDHC du 26 août 1789 ?",
         "Liberté, égalité en droits, souveraineté nationale, droit de propriété. Rupture avec la société d'ordres."),
        ('Q2', "Date de la proclamation de la Ire République ?",
         "22 septembre 1792 (au lendemain de Valmy)."),
        ('Q3', "Vrai ou faux ? Le Code civil abolit tous les acquis révolutionnaires.",
         "FAUX. Il les consolide en partie (égalité civile, propriété) tout en servant un régime autoritaire."),
        ('Q4', "Qu'est-ce que le suffrage censitaire ?",
         "Le droit de vote réservé aux citoyens payant un certain montant d'impôt (le cens) — donc inégalitaire."),
        ('Q5', "En quoi l'Empire diffuse-t-il et trahit-il à la fois la Révolution ?",
         "Diffuse : Code civil, égalité civile, idée de nation en Europe. Trahit : autoritarisme, censure, rétablissement de l'esclavage (1802)."),
        ('Q6', "Pourquoi les conquêtes napoléoniennes nourrissent-elles les nationalismes européens ?",
         "L'occupation française provoque des résistances : les peuples s'identifient comme nations face à l'envahisseur."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'La Révolution et l\'Empire',
         "« La Révolution française et l'Empire : une nouvelle conception de la nation. » Construire un plan de composition.",
         "<b>Intro :</b> définir nation (avant : sujets du roi ; après : citoyens souverains). Problématique : comment 1789-1815 invente-t-il la nation moderne ? "
         "<b>I. 1789 fonde la nation des citoyens</b> (DDHC, souveraineté nationale, fin des privilèges, Constitution 1791). "
         "<b>II. La République radicalise et défend la nation</b> (1792-99 : guerre, levée en masse, « patrie en danger », Terreur, ambiguïtés). "
         "<b>III. Napoléon stabilise et diffuse — non sans contradictions</b> (Code civil, méritocratie ; autoritarisme ; diffusion en Europe et naissance des nationalismes adverses). "
         "<b>Conclusion :</b> héritage durable (citoyenneté, égalité civile) ; ouverture sur l'Europe des nationalités (1814-1848)."),
        ('Étude de document', 'La DDHC',
         "À partir d'un extrait de la DDHC (1789), montrer en quoi le texte rompt avec l'Ancien Régime.",
         "Relever : art. 1 (« Les hommes naissent et demeurent libres et égaux en droits ») → fin de la société d'ordres ; "
         "art. 3 (souveraineté réside dans la nation) → fin de la monarchie absolue de droit divin ; "
         "art. 6 (la loi expression de la volonté générale) → légitimité nouvelle. "
         "Critique : « citoyens » excluant femmes et esclaves ; suffrage censitaire à venir. Portée universelle malgré ses limites."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH02 — L'EUROPE ENTRE RESTAURATION ET RÉVOLUTION (1814-1848)
# ════════════════════════════════════════════════════════════════════════════
def build_ch02():
    s = []
    s += [P('HISTOIRE · CH 02', 'ch_num'), P('L\'Europe entre restauration et révolution', 'ch_title'),
          P('1814-1848 · L\'ordre de Vienne face au printemps des peuples', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment les aspirations libérales et nationales contestent-elles l'ordre conservateur imposé en 1815 ?", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu du chapitre')); s.append(sp(7))

    s.append(tbox([
        ("<b>Congrès de Vienne (1814-1815)</b> : les vainqueurs de Napoléon (Autriche de Metternich, Russie, Prusse, Royaume-Uni) redessinent l'Europe.", 'def_body'),
        ("Principes : <b>légitimité</b> (retour des dynasties), <b>équilibre</b> des puissances, refus des idées révolutionnaires.", 'def_body'),
        ("La <b>Sainte-Alliance</b> coordonne la répression des mouvements libéraux et nationaux. Frontières tracées sans tenir compte des peuples.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. L\'ordre conservateur de 1815')); s.append(sp(7))

    s.append(tbox([
        ("Deux idéaux montent en puissance, souvent liés :", 'def_body'),
        ("• <b>Libéralisme</b> : libertés individuelles, constitution, souveraineté nationale, parlementarisme.", 'def_body'),
        ("• <b>Nationalisme / principe des nationalités</b> : chaque peuple a droit à former un État (Italiens, Allemands, Grecs, Polonais…).", 'def_body'),
        ("Vecteurs : romantisme, sociétés secrètes (carbonari), presse, bourgeoisie cultivée.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Libéralisme et nationalités')); s.append(sp(7))

    s.append(tbox([
        ("<b>Années 1820-1830 :</b> indépendance de la Grèce (1830, soutien philhellène), révolution de 1830 en France (« Trois Glorieuses », monarchie de Juillet), indépendance de la Belgique (1830).", 'def_body'),
        ("<b>1848 — le « printemps des peuples »</b> : vague révolutionnaire européenne. En France : IIe République, <b>suffrage universel masculin</b>, abolition de l'esclavage (Schœlcher).", 'def_body'),
        ("Échec partiel : la plupart des révolutions de 1848 sont réprimées (Autriche, Allemagne, Italie) — mais elles ancrent durablement les revendications nationales.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. Vagues révolutionnaires (1820-1848)')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & CHRONOLOGIE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>1814-1815</b> — Congrès de Vienne ; Sainte-Alliance.", 'math'),
        ("<b>1830</b> — Trois Glorieuses (France) ; indépendances grecque et belge.", 'math'),
        ("<b>1848</b> — Printemps des peuples ; IIe République française ; suffrage universel masculin ; abolition de l'esclavage.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Dates incontournables')); s.append(sp(6))
    s.append(tbox([
        ("<b>Restauration</b> : retour des monarchies et de l'ordre d'avant 1789.", 'def_body'),
        ("<b>Libéralisme</b> : doctrine des libertés et du gouvernement représentatif.", 'def_body'),
        ("<b>Principe des nationalités</b> : à chaque nation, un État.", 'def_body'),
        ("<b>Suffrage universel (masculin, 1848)</b> : droit de vote à tous les hommes adultes.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Notions-clés à maîtriser')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Quels sont les principes du Congrès de Vienne ?",
         "Légitimité (retour des dynasties), équilibre des puissances, rejet des idées révolutionnaires."),
        ('Q2', "Qu'est-ce que le principe des nationalités ?",
         "L'idée que chaque peuple (nation) a le droit de constituer son propre État."),
        ('Q3', "Que se passe-t-il en France en 1848 ?",
         "Révolution, proclamation de la IIe République, suffrage universel masculin, abolition de l'esclavage."),
        ('Q4', "Vrai ou faux ? Les révolutions de 1848 réussissent partout.",
         "FAUX. La plupart sont réprimées, mais elles enracinent durablement les revendications nationales et libérales."),
        ('Q5', "Pourquoi parle-t-on de « printemps des peuples » ?",
         "Vague de révolutions quasi simultanées en Europe (1848) portées par les aspirations nationales et libérales."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Restauration vs révolution',
         "« L'Europe entre restauration et révolution (1814-1848). » Proposer un plan.",
         "<b>I. L'ordre conservateur de 1815</b> (Vienne, Sainte-Alliance, légitimité, équilibre). "
         "<b>II. La montée des contestations libérales et nationales</b> (idéaux, vecteurs, 1820-1830). "
         "<b>III. 1848, apogée et limites du printemps des peuples</b> (vague révolutionnaire, IIe République, répressions). "
         "<b>Ccl :</b> l'ordre de Vienne est ébranlé ; ouverture sur les unifications nationales (Italie, Allemagne)."),
        ('Étude de document', 'Une caricature de 1848',
         "Méthode : analyser un document iconographique (caricature, gravure) du printemps des peuples.",
         "Identifier : nature, auteur, date, contexte (1848). Décrire les symboles (Marianne, drapeaux nationaux, chaînes brisées). "
         "Interpréter : message libéral/national. Mettre en perspective : portée et limites (répression à venir, regard critique sur la source militante)."),
    ])
    return s


# ════════════════════════════════════════════════════════════════════════════
# CH03 — LA FRANCE 1848-1871 : LE SECOND EMPIRE
# ════════════════════════════════════════════════════════════════════════════
def build_ch03():
    s = []
    s += [P('HISTOIRE · CH 03', 'ch_num'), P('La France dans l\'Europe des nationalités', 'ch_title'),
          P('1848-1871 · Politique et société : le Second Empire', 'ch_sub'), hr(), sp(8)]

    s.append(section_hdr('PARTIE 1 — COURS')); s.append(sp(8))
    s.append(tbox([
        ("<b>Problématique :</b> comment, entre 1848 et 1871, la France traverse-t-elle une entrée difficile dans l'âge démocratique, dans une Europe qui se recompose autour des nations ?", 'def_body'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Enjeu du chapitre')); s.append(sp(7))

    s.append(tbox([
        ("<b>IIe République (1848-1852)</b> : suffrage universel masculin, mais tensions sociales (journées de juin 1848 réprimées).", 'def_body'),
        ("<b>Louis-Napoléon Bonaparte</b>, élu président (déc. 1848), réalise un <b>coup d'État (2 décembre 1851)</b> puis rétablit l'Empire : <b>Second Empire (1852-1870)</b>, Napoléon III.", 'def_body'),
        ("Empire d'abord <b>autoritaire</b> (censure, plébiscites) puis <b>« libéral »</b> dans les années 1860 (libertés élargies, opposition tolérée).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='1. De la IIe République au Second Empire')); s.append(sp(7))

    s.append(tbox([
        ("<b>Modernisation économique et sociale :</b> révolution industrielle, chemins de fer, grands travaux (<b>Haussmann</b> à Paris), banques, essor du commerce. Exposition universelle (1855, 1867).", 'def_body'),
        ("Société en mutation : essor de la <b>bourgeoisie</b> et d'un <b>monde ouvrier</b> (premières lois sociales, droit de grève 1864).", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='2. Moderniser la France')); s.append(sp(7))

    s.append(tbox([
        ("<b>Politique des nationalités :</b> Napoléon III soutient l'unité italienne (Solférino, 1859 ; Nice et Savoie à la France, 1860).", 'def_body'),
        ("<b>Unifications :</b> <b>Italie</b> (royaume proclamé en 1861, Rome capitale en 1870) et <b>Allemagne</b> (artisan : Bismarck, Prusse).", 'def_body'),
        ("<b>Guerre franco-prussienne (1870-1871)</b> : défaite de Sedan (sept. 1870), chute de l'Empire. Proclamation de l'<b>Empire allemand</b> (Versailles, janvier 1871) ; la France perd l'<b>Alsace-Lorraine</b>. La <b>Commune de Paris</b> (printemps 1871) est écrasée.", 'def_body'),
    ], bg=GREEN_BG, brd=GREEN_BRD, title='3. La France et l\'Europe des nationalités')); s.append(sp(7))

    s.append(section_hdr('PARTIE 2 — REPÈRES & CHRONOLOGIE', color=DARK_NAVY)); s.append(sp(8))
    s.append(tbox([
        ("<b>1848</b> — IIe République ; journées de juin.", 'math'),
        ("<b>2 décembre 1851</b> — coup d'État de Louis-Napoléon Bonaparte.", 'math'),
        ("<b>1852-1870</b> — Second Empire (Napoléon III).", 'math'),
        ("<b>1861</b> — royaume d'Italie ; <b>1870-71</b> — guerre franco-prussienne, Sedan, IIIe République.", 'math'),
        ("<b>1871</b> — Empire allemand proclamé ; perte de l'Alsace-Lorraine ; Commune de Paris.", 'math'),
    ], bg=LBLUE_BG, brd=LBLUE_BRD, title='Dates incontournables')); s.append(sp(6))
    s.append(tbox([
        ("<b>Plébiscite</b> : vote par oui/non approuvant le pouvoir en place (usage bonapartiste).", 'def_body'),
        ("<b>Bonapartisme</b> : régime autoritaire s'appuyant sur le peuple et un homme fort.", 'def_body'),
        ("<b>Haussmannisation</b> : transformation urbaine de Paris (grands boulevards).", 'def_body'),
        ("<b>Unité nationale (Italie, Allemagne)</b> : constitution d'États-nations par unification.", 'def_body'),
    ], bg=YELLOW_BG, brd=YELLOW_BRD, title='Notions-clés à maîtriser')); s.append(sp(12))

    s.append(section_hdr('PARTIE 3 — QUIZ', color=DARK_GREEN)); s.append(sp(8))
    quiz_block(s, [
        ('Q1', "Comment Louis-Napoléon Bonaparte établit-il le Second Empire ?",
         "Élu président en 1848, il fait un coup d'État le 2 décembre 1851, puis rétablit l'Empire en 1852 (Napoléon III)."),
        ('Q2', "Distinguez Empire autoritaire et Empire libéral.",
         "Années 1850 : autoritaire (censure, plébiscites). Années 1860 : libéral (libertés élargies, opposition tolérée, droit de grève 1864)."),
        ('Q3', "Quel rôle joue la France dans l'unité italienne ?",
         "Napoléon III soutient le Piémont contre l'Autriche (Solférino, 1859) ; reçoit Nice et la Savoie (1860)."),
        ('Q4', "Conséquences de la guerre de 1870-1871 pour la France ?",
         "Défaite de Sedan, chute de l'Empire, IIIe République, perte de l'Alsace-Lorraine, Commune de Paris écrasée."),
        ('Q5', "Vrai ou faux ? L'unité allemande se fait avec l'appui de la France.",
         "FAUX. Elle se fait CONTRE la France (Bismarck), parachevée par la victoire de 1871."),
    ])

    s.append(section_hdr('PARTIE 4 — SUJET TYPE BAC', color=DARK_RED)); s.append(sp(8))
    chal_block(s, [
        ('Composition', 'Le Second Empire',
         "« Le Second Empire : un régime autoritaire et modernisateur (1852-1870). » Plan.",
         "<b>I. Un régime né d'un coup de force et d'abord autoritaire</b> (coup d'État 1851, plébiscites, censure). "
         "<b>II. Un Empire modernisateur</b> (industrialisation, Haussmann, chemins de fer, essor social). "
         "<b>III. Une évolution libérale et une fin brutale</b> (libéralisation des années 1860 ; politique des nationalités ; défaite de 1870). "
         "<b>Ccl :</b> bilan ambivalent ; transition vers la IIIe République."),
        ('Étude de document', 'Le Paris d\'Haussmann',
         "Analyser un plan ou une photographie du Paris haussmannien comme reflet de la modernisation impériale.",
         "Décrire : percées, boulevards, immeubles uniformes, gares. Expliquer les objectifs : hygiène, circulation, prestige, contrôle (large boulevards = barricades plus difficiles). "
         "Mettre en perspective : coût social (expulsions populaires vers la périphérie), portée politique du régime."),
    ])
    return s


if __name__ == '__main__':
    render_chapter('CH01_Histoire_Revolution_Empire.pdf',          1, 'Révolution & Empire',      build_ch01)
    render_chapter('CH02_Histoire_Restauration_Revolutions.pdf',   2, 'Restauration 1814-1848',   build_ch02)
    render_chapter('CH03_Histoire_Second_Empire.pdf',              3, 'Second Empire 1848-1871',  build_ch03)
