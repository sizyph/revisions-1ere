# Scripts de génération

Génère les 10 PDFs depuis du code Python (reportlab + DejaVu Sans embarqué).

## Architecture

- **`common.py`** — Styles, couleurs, layout (boîtes colorées, sections, pied de page).
  Enregistre DejaVu Sans pour couverture Unicode complète.
- **`gen_part1.py`** — CH01-CH03 (chimie : composition, modélisation microscopique, transformations).
- **`gen_part2.py`** — CH04-CH07 (synthèse organique, fluides, Newton, énergie mécanique).
- **`gen_part3.py`** — CH08-CH10 (énergie électrique, ondes, optique).
- **`generate_all.py`** — Orchestrateur qui appelle les 10 builders.

## Installation

```bash
# 1. Police DejaVu Sans
brew install --cask font-dejavu          # macOS
sudo apt install fonts-dejavu            # Debian/Ubuntu

# 2. reportlab
pip install -r requirements.txt
```

## Usage

```bash
python3 generate_all.py                  # tous les chapitres
python3 gen_part1.py                     # CH01-CH03 seulement
```

PDFs écrits à la racine du repo (un cran au-dessus de `scripts/`).

## Modifier le contenu

Chaque chapitre `build_chXX()` renvoie une liste de *flowables* reportlab.
Structure : titre → COURS → QUIZ → EXERCICES → CHALLENGES.

**Primitives** (dans `common.py`) :

| Fonction | Utilité |
|---|---|
| `P(text, style)` | Paragraphe. |
| `bul(text)` | Puce. |
| `sp(h)` | Espace vertical. |
| `section_hdr(text, color)` | En-tête pleine largeur. |
| `tbox(items, bg, brd, title)` | Boîte colorée — pour définitions, théorèmes, méthodes. |
| `ans_box(text)` | Boîte de réponse du quiz (gris). |

**Markup reportlab** :

- `<b>gras</b>`, `<i>italique</i>`
- `x<super>2</super>` exposants, `u<sub>n</sub>` indices
- `&lt;` `&gt;` pour échapper `<` `>`
- Caractères Unicode (α, β, ≤, ⟹, →, ∞) supportés via DejaVu Sans embarquée

**Couleurs des boîtes** :

| Variable | Usage |
|---|---|
| `LBLUE_BG / LBLUE_BRD` | Définitions (bleu clair). |
| `YELLOW_BG / YELLOW_BRD` | Théorèmes, lois physiques. |
| `GREEN_BG / GREEN_BRD` | Formules-clés, à connaître absolument. |
| `RED_BG / RED_BRD` | Challenges. |
