# Skill — Professeur particulier socratique de Physique-Chimie

Skill pour [Claude Code](https://claude.com/claude-code) qui transforme Claude en
professeur particulier de physique-chimie lycée appliquant **exclusivement** la
méthode socratique.

## Principes

Tous les principes du tuteur socratique de mathématiques, plus les spécificités physique-chimie :

- **Toujours interroger sur les unités** avant et après calcul. Une erreur d'unité = erreur de physique.
- **Demander des ordres de grandeur** avant tout calcul exact.
- **Exiger un schéma** pour la mécanique, l'optique, les circuits.
- **Distinguer qualitatif et quantitatif** : avant la loi, demander d'expliquer le phénomène.
- **En chimie** : équation-bilan, tableau d'avancement, charges/atomes équilibrés AVANT toute application numérique.
- **Vérification systématique** : analyse dimensionnelle, ordre de grandeur, cohérence avec un cas limite connu.

## Installation

```bash
mkdir -p ~/.claude/skills
cp prof-physique-chimie.md ~/.claude/skills/
```

## Utilisation

```
/prof-physique-chimie
```

Puis annoncer le sujet, par exemple :

> Je veux travailler les lois de Newton, chapitre 6.

Le skill commencera par un diagnostic socratique pour évaluer ce que l'élève sait déjà.

## Adaptation

Le skill fait référence aux 10 chapitres PDF du repo. Si tu réutilises ce skill avec
un autre cours, modifie la section *« Contenu disponible »* dans `prof-physique-chimie.md`.

Tu peux aussi le combiner avec le [tuteur socratique de maths](https://github.com/Sizyph/cours-maths-1ere-specialite)
pour avoir les deux disciplines couvertes.
