# Scripts de génération — Histoire-Géo

Génère les 10 PDFs depuis du code Python (reportlab + DejaVu Sans embarqué).

## Architecture

- **`common.py`** — styles, couleurs, mise en page ; enregistre la police DejaVu Sans
  (Unicode complet). `render_chapter()` écrit chaque PDF à la racine de la matière.
- **`gen_part1.py`** — CH01-03 Histoire (Révolution & Empire → Second Empire).
  Définit aussi les helpers `quiz_block`, `exo_block`, `chal_block`.
- **`gen_part2.py`** — CH04-05 Histoire (IIIe République, Première Guerre mondiale) + CH06 Géo (métropolisation).
- **`gen_part3.py`** — CH07-09 Géo (espaces productifs, ruraux, la Chine) + CH10 méthodologie.
- **`generate_all.py`** — orchestrateur (régénère les 10).

## Usage

```bash
pip install -r requirements.txt
python3 generate_all.py           # tout
python3 gen_part3.py             # un lot
```

## Modifier le contenu

Chaque `build_chXX()` renvoie une liste de *flowables* reportlab. Helpers : `P`, `tbox`
(boîte titrée), `section_hdr`, `quiz_block`, `chal_block`. Couleurs : `LBLUE` (enjeux /
chronologie), `YELLOW` (notions), `GREEN` (points-clés), `RED` (sujets type bac).

Markup : `<b>`, `<i>` ; échapper `<`/`>` en `&lt;`/`&gt;`.
