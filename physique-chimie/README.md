# Cours Physique-Chimie — 1ère Spécialité

Cours complet de physique-chimie pour la classe de **1ère spécialité** (programme officiel français 2019),
au formalisme rigoureux et orienté **préparation Maths Sup** (PCSI/MPSI).

## Contenu

**10 chapitres** ordonnés, chacun structuré en 4 parties :

1. **COURS** — Définitions formelles, lois fondamentales avec conditions de validité, démonstrations clés.
2. **QUIZ** — 10 questions de compréhension profonde (vrai/faux justifiés, identification d'erreurs).
3. **EXERCICES** — 8 exercices couvrant les méthodes attendues d'un très bon élève.
4. **CHALLENGES** — 3 questions très pointues, niveau Terminale / Sup.

| # | Chapitre | Fichier |
|---|---|---|
| 01 | Composition d'un système chimique | [`CH01_Composition_Systeme_Chimique.pdf`](CH01_Composition_Systeme_Chimique.pdf) |
| 02 | Modélisation microscopique de la matière | [`CH02_Modelisation_Microscopique.pdf`](CH02_Modelisation_Microscopique.pdf) |
| 03 | Transformations chimiques (acide-base, redox) | [`CH03_Transformations_Chimiques.pdf`](CH03_Transformations_Chimiques.pdf) |
| 04 | Synthèse organique | [`CH04_Synthese_Organique.pdf`](CH04_Synthese_Organique.pdf) |
| 05 | Description statique des fluides | [`CH05_Fluides_Statique.pdf`](CH05_Fluides_Statique.pdf) |
| 06 | Mouvement et lois de Newton | [`CH06_Mouvement_Newton.pdf`](CH06_Mouvement_Newton.pdf) |
| 07 | Aspects énergétiques mécaniques | [`CH07_Energie_Mecanique.pdf`](CH07_Energie_Mecanique.pdf) |
| 08 | Aspects énergétiques électriques | [`CH08_Energie_Electrique.pdf`](CH08_Energie_Electrique.pdf) |
| 09 | Ondes mécaniques et acoustique | [`CH09_Ondes_Mecaniques.pdf`](CH09_Ondes_Mecaniques.pdf) |
| 10 | Optique géométrique et modèles de la lumière | [`CH10_Optique_Lumiere.pdf`](CH10_Optique_Lumiere.pdf) |

## Skill Socratique pour Claude Code

Le dossier [`skill/`](skill/) contient un **professeur particulier IA** utilisant exclusivement
la **méthode socratique**. Spécificités physique-chimie : il interroge systématiquement sur les
unités, demande des ordres de grandeur, exige le schéma et le bilan des forces / espèces / énergies
avant tout calcul.

**Installation :** copier `skill/prof-physique-chimie.md` dans `~/.claude/skills/`, puis invoquer
`/prof-physique-chimie` dans Claude Code.

## Régénérer les PDFs

Les PDFs sont générés via **reportlab** avec **DejaVu Sans** embarqué (Unicode complet pour
les symboles physiques : α, β, π, ∞, ≤, →, ⟹, etc.).

```bash
# Prérequis : Python 3.10+, police DejaVu Sans
# macOS :  brew install --cask font-dejavu
# Linux :  apt install fonts-dejavu

pip install -r scripts/requirements.txt
python3 scripts/generate_all.py
```

## Méthode de travail recommandée

1. Lis le **COURS** d'un chapitre, schéma en main.
2. Réponds au **QUIZ** sans regarder les réponses, puis vérifie.
3. Travaille les **EXERCICES** en respectant la démarche : schéma → bilan → équation littérale → application numérique avec unités → vérification.
4. Tente les **CHALLENGES** — ils ouvrent vers Maths Sup.
5. Utilise le skill `/prof-physique-chimie` pour les blocages — il guide socratiquement sans donner.

## Voir aussi

Le cours de mathématiques 1ère spé est dans le repo jumeau :
[`cours-maths-1ere-specialite`](https://github.com/Sizyph/cours-maths-1ere-specialite).

## Licence

[CC BY-SA 4.0](LICENSE) — Attribution-ShareAlike. Tu peux partager et adapter, à condition de
créditer et de partager sous la même licence.
