"""Write the sources of every download into the page, and data/SOURCES.md.

Run from the repository root after data/sources.json or the version in CITATION.cff changes:
    python scripts/build_sources.py

data/sources.json holds the sources (owner, title, link, license or terms), what each one is
used for (source, use, first and last year, parts of the data), and the parts that each
download on the page and each file in data/ contains. Writes data/SOURCES.md and the SRC
line in index.html, from which the page makes the sources sheet and SOURCES.txt.
"""
import json
import re

with open("data/sources.json", encoding="utf-8") as fh:
    src = json.load(fh)
with open("CITATION.cff", encoding="utf-8") as fh:
    version = re.search(r"(?m)^version: (\S+)", fh.read())[1]
PAGE = "https://www.complexitygroup.org/dashboard-california-ecological-footprint/"


def rows(parts, first, last):
    """[uses, source] for the parts of the data, over the years asked for."""
    out = {}
    for key, use, a, b, of in src["uses"]:
        if set(of.split()) & set(parts.split()) and a <= last and b >= first:
            if use not in out.setdefault(key, []):
                out[key].append(use)
    return [[". ".join(uses), *src["sources"][key]] for key, uses in out.items()]


used = {u[0] for u in src["uses"]}
assert used == set(src["sources"]), used ^ set(src["sources"])

md = ["# Sources and credits for the files in this folder", "",
      f"Compiled by Complexity Group for [California's Ecological Footprint, 1961 to 2026]({PAGE}), version {version}.", "",
      "The tables are under the GNU General Public License v3.0, like the dashboard. The source data remain under their own terms.", "",
      *(line + "\n" for line in src["about"])]
for name, (title, parts, first, last) in src["files"].items():
    md += [f"## `{name}`", "", f"{title}, {first} to {last}.", "", "| Used for | Source | License or terms |", "|---|---|---|"]
    md += [f"| {use} | {owner}, [{work}]({link}) | {terms} |" for use, owner, work, link, terms in rows(parts, first, last)]
    md.append("")
with open("data/SOURCES.md", "w", encoding="utf-8", newline="") as fh:
    fh.write("\n".join(md))

with open("index.html", encoding="utf-8", newline="") as fh:
    page = fh.read()
line = "const SRC=" + json.dumps({"version": version, **{k: src[k] for k in ("about", "sources", "uses", "downloads")}},
                                 ensure_ascii=False, separators=(",", ":")) + ";"
page, n = re.subn(r"(?m)^const SRC=.*$", lambda _: line, page)
assert n == 1, "SRC line not found in index.html"
with open("index.html", "w", encoding="utf-8", newline="") as fh:
    fh.write(page)
print(f"{len(src['sources'])} sources written for {len(src['files'])} files and {len(src['downloads'])} downloads")
