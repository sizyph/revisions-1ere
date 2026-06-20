# Révisions 1ère — Physique-Chimie · Français · Histoire-Géo

Ressources de révision pour la classe de **1ère générale** (programmes français 2019),
pensées pour un élève ambitieux visant une **prépa Maths Sup**.

Trois matières, un format commun : cours / fiches denses, quiz d'auto-évaluation,
et **sujets type bac corrigés**. Tous les PDFs sont générés depuis du code Python
(reportlab, police DejaVu Sans embarquée pour un rendu Unicode parfait).

> 📐 Le cours de **mathématiques** 1ère spé est dans un repo jumeau dédié :
> [`cours-maths-1ere-specialite`](https://github.com/Sizyph/cours-maths-1ere-specialite).

## Les trois matières

### ⚛️ [Physique-Chimie](physique-chimie/) — 10 chapitres
Cours complet orienté **prépa** (PCSI/MPSI) : composition d'un système, modélisation
microscopique, transformations chimiques, synthèse organique, fluides, mécanique de
Newton, énergie (mécanique et électrique), ondes, optique. Chaque chapitre :
**cours · quiz · exercices · challenges**. Inclut un **skill Claude Code** de tutorat
socratique (`/prof-physique-chimie`).

### 📚 [Français](francais/) — 8 chapitres
Préparation aux **épreuves anticipées (EAF, session 2027)** : méthodologie (commentaire,
dissertation, oral), outils d'analyse (mouvements, figures, registres, versification),
et les **4 objets d'étude** (poésie, littérature d'idées, théâtre, roman) avec des
**fiches par œuvre au programme**. Chaque chapitre : **repères · fiches œuvres ·
quiz · sujet type bac**.

### 🌍 [Histoire-Géographie](histoire-geo/) — 10 chapitres
**Histoire** : « Nations, empires, nationalités (1789-1919) » (Révolution & Empire,
1814-1848, Second Empire, IIIe République, Première Guerre mondiale). **Géographie** :
métropolisation, espaces productifs, espaces ruraux, la Chine (thème conclusif). Plus
un chapitre de **méthodologie** (composition, étude critique de document, croquis).
Chaque chapitre : **cours · repères & chronologie · quiz · sujet type bac**.

## Régénérer les PDFs

```bash
# Prérequis : Python 3.10+, police DejaVu Sans
# macOS :  brew install --cask font-dejavu
# Linux :  apt install fonts-dejavu

pip install -r physique-chimie/scripts/requirements.txt   # reportlab

# Régénérer une matière
python3 physique-chimie/scripts/generate_all.py
python3 francais/scripts/generate_all.py
python3 histoire-geo/scripts/generate_all.py
```

Chaque matière est autonome (son dossier `scripts/` contient un `common.py` identique
gérant le style et la police).

## Note sur le programme de français

Le programme national de français est renouvelé par quart chaque année. Ces fiches
couvrent la liste de la **session 2027** (élève en 1ère en 2025-2026), et — pour
l'objet « roman », récemment renouvelé — **les deux séries d'œuvres possibles**, afin
que celle de ta classe soit forcément couverte. Vérifie auprès de ton professeur les
**4 œuvres exactes** (une par objet d'étude) que vous étudiez.

## Licence

[CC BY-SA 4.0](LICENSE) — Attribution-ShareAlike : partage et adaptation libres, à
condition de créditer et de partager sous la même licence.
