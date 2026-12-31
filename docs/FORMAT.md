# Format des tableaux

[English](#english)

Tableaux TSV : texte UTF-8, une ligne par enregistrement, colonnes séparées par des tabulations, noms des colonnes sur la première ligne, aucun guillemet de protection.

| Fichier | Colonnes |
|---|---|
| `sections.tsv` | `id` (nom du fichier dans `texte/`), `title`, `first_page`, `last_page` |
| `paragraphs.tsv` | `id`, `section`, `letter`, `type` (`text`, `list`, `table`, `heading`), `pages`, `text` (texte seul, sans les notes) |
| `notes.tsv` | `section`, `number`, `text` |
| `bible_index.tsv` | `book`, `chapter`, `verse`, `paragraph` (§ et lettre ; `N` : note) |
| `corrections.tsv` | `section`, `printed` (texte imprimé ; vide si un signe manquait), `corrected` |

**Identifiants.** `018` : § 18 ; `096A` : § 96 A ; `18-b.2` : § 18, lettre *b*, deuxième alinéa. Dans `texte/`, chaque lettre a son adresse : `texte/018.md#p18_b`, `texte/096A.md#p96_A_b`.

**Pages.** Numéros de l'édition imprimée ; `12*` désigne les pages des paradigmes et des index. Plusieurs pages sont séparées par `|`.

**Index des textes.** C'est l'index imprimé. Chapitres et versets suivent la Bible hébraïque.

---

## English

TSV tables: UTF-8 text, one record per line, tab-separated columns, column names on the first line, no quoting.

| File | Columns |
|---|---|
| `sections.tsv` | `id` (file name in `texte/`), `title`, `first_page`, `last_page` |
| `paragraphs.tsv` | `id`, `section`, `letter`, `type` (`text`, `list`, `table`, `heading`), `pages`, `text` (plain text, without notes) |
| `notes.tsv` | `section`, `number`, `text` |
| `bible_index.tsv` | `book` (French name), `chapter`, `verse`, `paragraph` (§ and letter; `N`: note) |
| `corrections.tsv` | `section`, `printed` (text as printed; empty if a sign was missing), `corrected` |

**Identifiers.** `018`: § 18; `096A`: § 96 A; `18-b.2`: § 18, letter *b*, second unit. In `texte/` each letter has its own address: `texte/018.md#p18_b`, `texte/096A.md#p96_A_b`.

**Pages.** Numbers of the printed edition; `12*` refers to the pages of the paradigms and indexes. Several pages are separated by `|`.

**Index of texts.** This is the printed index. Chapters and verses follow the Hebrew Bible.
