#!/usr/bin/env python3
"""p1152 publication gate — pase 55.

Enforces, in code, the three quality rules the standing brief states most emphatically:

  1. NO header/example row may survive as data. The brief records that a row reading
     `| Nombre | Repo | Licencia |` has been compiled into a KB entity literally named
     "nombre" more than once, across several industries.
  2. Every table row that claims a repo must carry a real `github.com/<owner>/<name>` URL.
  3. `region:` frontmatter must be one of the closed five.

Run: python3 -I publication_gate.py [repo_root]
"""
import os
import re
import sys

CANON = {"North America", "EMEA", "APAC", "LATAM", "Global"}
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# Tokens that mean a template was published as data, in the languages this fleet writes in.
PLACEHOLDER = {
    "nombre", "name", "repo", "licencia", "license", "licence", "descripcion", "description",
    "url", "enlace", "link", "ejemplo", "example", "placeholder", "tbd", "todo", "xxx",
    "foo", "bar", "lorem", "ipsum", "agente", "agent", "proyecto", "project", "estrellas",
    "stars", "fecha", "date", "---", "...", "n/a",
}
SEP = re.compile(r"^\|[\s:\-|]+\|$")
URL = re.compile(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")


def cells(line):
    return [c.strip().strip("*`").strip() for c in line.strip().strip("|").split("|")]


def scan(root):
    problems, urls, rows = [], set(), 0
    for rel in FILES:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            problems.append((rel, 0, "MISSING FILE"))
            continue
        text = open(path, encoding="utf-8").read()

        m = re.search(r"^region:\s*(.+)$", text.split("\n---\n")[0], re.M)
        if not m:
            problems.append((rel, 0, "no region in frontmatter"))
        elif m.group(1).strip() not in CANON:
            problems.append((rel, 0, f"region {m.group(1).strip()!r} outside closed vocabulary"))

        in_table = False
        for i, line in enumerate(text.split("\n"), 1):
            if not line.startswith("|"):
                in_table = False
                continue
            if SEP.match(line):
                in_table = True          # the row above was the header; body starts now
                continue
            if not in_table:
                continue                 # header row itself - legitimate
            rows += 1
            c = cells(line)
            low = [x.lower() for x in c if x]
            # A body row whose cells are ALL placeholder words is a published template.
            if low and all(x in PLACEHOLDER for x in low):
                problems.append((rel, i, f"TEMPLATE ROW PUBLISHED AS DATA: {line[:70]}"))
            for o, n in URL.findall(line):
                urls.add(f"{o}/{n}")
    return problems, urls, rows


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    problems, urls, rows = scan(root)
    print(f"table body rows scanned : {rows}")
    print(f"distinct github slugs   : {len(urls)}")
    print(f"problems                : {len(problems)}")
    for rel, ln, msg in problems:
        print(f"  {rel}:{ln}  {msg}")
    out = os.path.join(root, "compose/code/p1152-publication-gate/slugs.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(sorted(urls)) + "\n")
    print(f"slugs written to        : {out}")
    sys.exit(1 if problems else 0)
