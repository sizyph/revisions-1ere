# Scripts de génération — Français

Génère les 8 PDFs depuis du code Python (reportlab + DejaVu Sans embarqué).

## Architecture

- **`common.py`** — styles, couleurs, mise en page (boîtes colorées, en-têtes de section,
  pied de page) ; enregistre la police DejaVu Sans (Unicode complet : œ, é, «», →, …).
  `render_chapter()` écrit chaque PDF à la racine de la matière.
- **`gen_part1.py`** — CH01 commentaire, CH02 dissertation, CH03 oral (méthodes EAF).
- **`gen_part2.py`** — CH04 outils d'analyse, CH05 poésie (+ fiches œuvres).
- **`gen_part3.py`** — CH06 littérature d'idées, CH07 théâtre, CH08 roman (+ fiches œuvres).
- **`generate_all.py`** — orchestrateur (régénère les 8).

## Usage

```bash
pip install -r requirements.txt
python3 generate_all.py           # tout
python3 gen_part2.py              # un lot
```

## Modifier le contenu

Chaque `build_chXX()` renvoie une liste de *flowables* reportlab. Helpers (dans
`common.py` et `gen_part1.py`) : `P` (paragraphe), `tbox` (boîte titrée), `section_hdr`,
`oeuvre_fiche` (fiche d'une œuvre), `quiz_block`, `step_block`, `box_block`.

Markup : `<b>`, `<i>`, `x<super>2</super>`, `u<sub>n</sub>` ; échapper `<`/`>` en
`&lt;`/`&gt;`. Couleurs des boîtes : `LBLUE` (repères), `YELLOW` (notions/œuvres),
`GREEN` (à retenir), `RED` (sujets type bac).

## Mettre à jour les œuvres au programme

Le programme de français est renouvelé chaque année. Pour changer les œuvres, éditer les
appels `oeuvre_fiche(...)` dans `gen_part2.py` (poésie) et `gen_part3.py` (idées, théâtre,
roman).
