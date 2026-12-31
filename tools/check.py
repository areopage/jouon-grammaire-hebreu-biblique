"""Contrôle les fichiers (aucune dépendance). / Checks the files (no dependency).

    python tools/check.py
"""
import csv
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOID = {"br", "img", "meta"}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.bad = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack.pop() != tag:
            self.bad.append((tag, self.getpos()))


def read(name):
    with open(ROOT / "data" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    errors = []
    sections, units, notes, index = (read(f"{n}.tsv") for n in ("sections", "paragraphs", "notes", "bible_index"))
    s_ids, u_ids = {s["id"] for s in sections}, {u["id"] for u in units}
    if len(s_ids) != len(sections) or len(u_ids) != len(units):
        errors.append("identifiants en double / duplicate identifiers")
    errors += [f"§ {n}" for n in range(1, 178) if f"{n:03d}" not in s_ids and not 106 <= n <= 110]
    errors += [f"section: {u['id']}" for u in units if u["section"] not in s_ids]
    errors += [f"note: {n['section']} {n['number']}" for n in notes if n["section"] not in s_ids]
    errors += [f"index: {r['book']} {r['paragraph']}" for r in index if not r["chapter"] or not r["verse"]]
    pages = {p: p.read_text(encoding="utf-8") for p in [*ROOT.glob("*.md"), *(ROOT / "texte").glob("*.md"), *(ROOT / "docs").glob("*.md")]}
    names = {p: set(re.findall(r'name="([^"]+)"', t)) for p, t in pages.items()}
    links = 0
    for p, text in pages.items():
        for target in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"', text):
            target = target[0] or target[1]
            if target.startswith("http"):
                continue
            links += 1
            file, _, anchor = target.partition("#")
            q = (p.parent / file).resolve() if file else p
            if not q.exists() or (anchor and "texte" in q.parts and anchor not in names[q]):
                errors.append(f"lien / link: {p.name} -> {target}")
            if p.parent.name == "texte" and not file and anchor not in names[p]:
                errors.append(f"note: {p.name} #{anchor}")
        if p.parent.name == "texte":
            for block in text.split("\n\n"):
                if block.startswith("<"):
                    b = Balance()
                    b.feed(block)
                    if b.bad or b.stack:
                        errors.append(f"balises / tags: {p.name} {block[:60]}")
    shown = "\n".join(t for p, t in pages.items() if p.parent.name == "texte")
    errors += [f"absent de / missing from texte/: {s['id']}" for s in sections if not (ROOT / "texte" / f"{s['id']}.md").exists()]
    page = (ROOT / "jouon.html").read_text(encoding="utf-8")
    ids = set(re.findall(r'\bid="([^"]+)"', page))
    errors += [f"jouon.html: #{a}" for a in set(re.findall(r'href="#([^"]+)"', page)) - ids]
    print(f"{len(sections)} sections, {len(units)} paragraphs, {len(notes)} notes, {len(index)} index entries, "
          f"{shown.count('<table')} tables, {links} links")
    print("OK" if not errors else "\n".join(errors[:40]) + f"\n{len(errors)} erreurs / errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
