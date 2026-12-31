#!/usr/bin/env python3
"""Build the website and the PDF from guide/guide.dj.

    python3 build.py path/to/scholium

guide.dj is the only source. This script divides it into pages, points links
between sections at the page they are now on, gives each page the references
it cites, and has Scholium set the result into docs/.
"""
import pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SCHOLIUM = sys.argv[1] if len(sys.argv) > 1 else "scholium"
PAGES, OUT = HERE / "pages", HERE / "docs"
PDF = "ai-doomers-guide.pdf"
URL = "https://davidcox.github.io/ai-doomers-guide"

# At the foot of every page, since a reader may arrive at any of them
NOTICE = ("General information, not financial, legal, medical or other professional advice. "
          "The views are the author’s own and do not represent those of any employer.")

# file, name in the bar, title, first line, where it begins in the guide
PLAN = [
    ("start", "Start here", "What to do first", "Fourteen actions, ranked by likelihood, harm and cost.", "## What to do first"),
    ("income", "Income", "Income, insurance and legal papers", "How to withstand a job loss, and what to check before one.", "## Income, insurance and legal papers"),
    ("security", "Security", "Digital security and AI-era fraud", "Cloned voices, hijacked assistants, and how to verify what is real.", "## Digital security and AI-era fraud"),
    ("accounts", "Accounts", "Financial accounts and custody", "What insurance leaves out, and how to divide savings from spending.", "## Financial accounts and custody"),
    ("portfolio", "Portfolio", "Portfolio and real estate", "Concentration, stagflation, title fraud and closing wires.", "## Portfolio and real estate"),
    ("supply", "Supply chains", "Geopolitical and structural blind spots", "Medicines, chips, transformers, cables and currencies.", "## Geopolitical and structural blind spots"),
    ("power", "Power", "Power, shelter and communications", "Batteries, solar panels, generators and one warm room.", "## Critical infrastructure and physical continuity"),
    ("water", "Water", "Water", "How much to store, where to find more, and when not to treat it.", "### Water storage and purification"),
    ("food", "Food", "Food and cooking", "A pantry for 30 to 90 days, and how to cook without a grid.", "### Food for 30–90"),
    ("medical", "Medical", "Medical supplies and cold storage", "A kit, and how to keep medicines cold.", "### Medical kit and sanitation"),
    ("checklists", "Checklists", "Checklists", "What to do in 72 hours, 30 days, 90 days, and every 6 months.", "## Action lists"),
    ("emergency", "Emergency card", "Emergency card: the first 15 minutes", "Print this page and keep it offline.", "## Emergency card: the first 15"),
]

def main():
    text = (HERE / "guide/guide.dj").read_text()
    version = re.search(r'version="([^"]+)"', text)[1]
    title = re.search(r"^# (.+)$", text, re.M)[1]
    disclaimer = re.search(r"^\*Disclaimer:\* (.+)$", text, re.M)[1]

    # The references, by name
    a = text.index("{.unnumbered}\n## References"); b = text.index("{#card")
    refs = dict(re.findall(r"^- \{#(\w+)\}\n  (.+)$", text[a:b], re.M))
    # An address in full is wider than a phone; on the web its host is enough
    refs = {k: re.sub(r"<(https?://(?:www\.)?([^/>]+)[^>]*)>", r"[\2](\1)", v) for k, v in refs.items()}
    body = text[:a] + text[b:]

    # Where each page begins; a line of attributes above a heading goes with it
    starts = []
    for page in PLAN:
        at = body.index("\n" + page[4]) + 1
        above = body.rfind("\n", 0, at - 1) + 1
        starts.append(above if body[above] == "{" else at)
    parts = {}
    for i, page in enumerate(PLAN):
        part = body[starts[i]:starts[i + 1] if i + 1 < len(PLAN) else len(body)]
        own = re.match(r"(?:\{([^}]*)\}\n)?#+ .+\n", part)
        parts[page[0]] = [re.findall(r"#([\w-]+)", own[1] or ""), part[own.end():].strip()]

    home = {n: p for p, (names, _) in parts.items() for n in names}
    named = {n: p for p, (_, t) in parts.items() for n in re.findall(r"^\{#([\w-]+)", t, re.M)}

    shutil.rmtree(PAGES, ignore_errors=True); PAGES.mkdir()
    for order, (name, short, heading, lede, _) in enumerate(PLAN, 1):
        t = parts[name][1]
        if name == "emergency": t = t.replace("Print this page and keep it offline.\n", "", 1)
        t = re.sub(r"^###", "##", t, flags=re.M)
        cited = [r for r in refs if f"[](#{r})" in t]
        def link(m):
            n = m[1]
            if n in cited or named.get(n) == name: return m[0]
            if n in home: return f"[]({home[n]}.dj)"
            return f"[]({named[n]}.dj#{n})"
        t = re.sub(r"\[\]\(#([\w-]+)\)", link, t)
        t += "\n\n{title=\"Disclaimer\"}\n::: note\n" + NOTICE + "\n:::"
        if order < len(PLAN): t += f"\n\n_Next:_ [{PLAN[order][2]}]({PLAN[order][0]}.dj)"
        if cited:
            t += "\n\n## References\n\n::: references\n" + "\n".join(f"- {{#{r}}}\n  {refs[r]}" for r in cited) + "\n:::"
        (PAGES / f"{name}.dj").write_text(
            f'{{short="{short}" order="{order}" numbers="no" forms="pages"}}\n# {heading}\n\n{{.lede}}\n{lede}\n\n{t}\n')

    front = (HERE / "guide/home.dj").read_text()
    for k, v in dict(URL=URL, TITLE=title, DISCLAIMER=disclaimer[0].upper() + disclaimer[1:], VERSION=version, PDF=PDF).items():
        front = front.replace(f"@{k}@", v)
    (PAGES / "index.dj").write_text(front)

    run = lambda *a: subprocess.run([SCHOLIUM, *map(str, a)], check=True)
    run("pages", HERE / "guide/guide.dj", "--out", PAGES / PDF)
    shutil.rmtree(OUT, ignore_errors=True)
    run("site", PAGES, "--out", OUT)
    # The fonts and scripts on every page have licenses of their own, which go where they go
    shutil.copytree(HERE / "licenses", OUT / "licenses")

main()
