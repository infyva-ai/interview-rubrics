#!/usr/bin/env python3
"""Build the static GitHub Pages site in site/ from data/interview-bank.json and the Markdown docs.

Usage: python3 scripts/build.py && python3 scripts/build_site.py
"""
import html, json, os, re, shutil
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "https://github.com/infyva-ai/interview-rubrics"
BASE = "https://infyva-ai.github.io/interview-rubrics/"

CSS = """
:root{--blue:#0115e8;--ink:#070a1f;--muted:#585e78;--line:#e3e6f2;--bg:#f7f8fc}
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:#fff;line-height:1.6}
a{color:var(--blue)}header.top{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:5}
.bar{max-width:1040px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.bar img{height:34px}.bar nav{margin-left:auto;display:flex;gap:18px;flex-wrap:wrap}.bar nav a{color:var(--ink);text-decoration:none;font-weight:500}
main{max-width:1040px;margin:0 auto;padding:28px 20px 48px}
.hero{background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:32px;margin-bottom:28px}
.hero h1{font-size:2.1rem;line-height:1.2;margin:0 0 12px}.hero p{font-size:1.1rem;color:var(--muted);margin:0 0 18px}
.btn{display:inline-block;background:var(--blue);color:#fff;padding:10px 18px;border-radius:10px;text-decoration:none;font-weight:600;margin:4px 8px 4px 0}
.btn.alt{background:#fff;color:var(--blue);border:1px solid var(--blue)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.card{border:1px solid var(--line);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink);display:block;background:#fff}
.card:hover{border-color:var(--blue)}.card b{display:block;font-size:1.05rem}.card span{color:var(--muted);font-size:.92rem}
table{border-collapse:collapse;width:100%;margin:12px 0 22px;font-size:.95rem}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--bg)}
blockquote{border-left:4px solid var(--blue);margin:0 0 16px;padding:4px 14px;background:var(--bg);color:var(--muted)}
h2{margin-top:34px;border-bottom:1px solid var(--line);padding-bottom:6px}
input#q{width:100%;padding:12px 14px;border:1px solid var(--line);border-radius:10px;font-size:1rem;margin-bottom:14px}
footer{background:var(--ink);color:#c9cde0;margin-top:40px}.footer-in{max-width:1040px;margin:0 auto;padding:26px 20px;display:flex;gap:18px;flex-wrap:wrap;align-items:center}
footer a{color:#fff}.footer-in .sp{margin-left:auto}
.note{font-size:.92rem;color:var(--muted)}
"""

def page(title, body, desc, depth=0, canonical=""):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{canonical}">
<link rel="icon" href="{up}assets/favicon.png">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{BASE}assets/social-card.png">
<link rel="stylesheet" href="{up}assets/style.css"></head>
<body><header class="top"><div class="bar"><a href="{up}index.html"><img src="{up}assets/logo.png" alt="Infyva logo"></a>
<nav><a href="{up}index.html#roles">Roles</a><a href="{up}scoring-guide.html">Scoring guide</a><a href="{up}running-a-structured-interview.html">Process guide</a><a href="{REPO}">GitHub</a></nav></div></header>
<main>
{body}
</main>
<footer><div class="footer-in"><span>Structured Interview Rubrics &amp; Question Bank, MIT licensed.</span>
<span>Made by <a href="https://infyva.ai">Infyva</a> (infyva.ai)</span>
<span class="sp"><a href="https://www.infyva.ai/tools/interview-question-generator">Free interview question generator</a> · <a href="{REPO}">Source on GitHub</a></span></div></footer>
</body></html>
"""

def md(text):
    return markdown.markdown(text, extensions=["tables"])

def fix_links(h, depth):
    up = "../" * depth
    # role READMEs link to ../../docs/x.md and ../../README.md
    h = h.replace('href="../../docs/scoring-guide.md"', f'href="{up}scoring-guide.html"')
    h = h.replace('href="../../docs/running-a-structured-interview.md"', f'href="{up}running-a-structured-interview.html"')
    h = h.replace('href="../../README.md"', f'href="{up}index.html"')
    h = re.sub(r'href="docs/(scoring-guide|running-a-structured-interview).md"', r'href="\1.html"', h)
    h = re.sub(r'href="roles/([a-z0-9-]+)/README.md"', r'href="roles/\1.html"', h)
    h = h.replace('href="CONTRIBUTING.md"', f'href="{REPO}/blob/main/CONTRIBUTING.md"')
    h = h.replace('href="LICENSE"', f'href="{REPO}/blob/main/LICENSE"')
    h = re.sub(r'href="(data/[^"]+)"', lambda m: 'href="' + REPO + '/blob/main/' + m.group(1) + '"', h)
    return h

def main():
    bank = json.load(open(os.path.join(ROOT, "data", "interview-bank.json"), encoding="utf-8"))["roles"]
    nq = sum(len(r["questions"]) for r in bank)
    os.makedirs(os.path.join(SITE, "roles"), exist_ok=True)
    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    open(os.path.join(SITE, "assets", "style.css"), "w").write(CSS)
    shutil.copy(os.path.join(ROOT, "assets", "social-card.png"), os.path.join(SITE, "assets", "social-card.png"))
    open(os.path.join(SITE, ".nojekyll"), "w").write("")

    cards = "n".join(
        f'<a class="card" href="roles/{r["slug"]}.html" data-name="{html.escape(r["title"].lower())} {html.escape(" ".join(c["competency"].lower() for c in r["rubric"]))}"><b>{html.escape(r["title"])}</b><span>{len(r["questions"])} questions · {len(r["rubric"])} competencies</span></a>'
        for r in bank)
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    # take the explanatory sections from the README, drop the title, image and roles table
    start = readme.find("## What is a structured interview?")
    end = readme.find("## Roles")
    tail_start = readme.find("## Data files")
    intro = md(readme[start:end])
    tail = md(readme[tail_start:])
    body = f"""<section class="hero"><h1>Structured Interview Rubrics &amp; Question Bank</h1>
<p>Free, open-source interview questions, 1 to 5 anchored scoring rubrics, and red and green flags for {len(bank)} roles ({nq} questions). Use them to ask every candidate the same job-related questions and score answers the same way.</p>
<a class="btn" href="#roles">Browse the roles</a><a class="btn alt" href="{REPO}">View on GitHub</a><a class="btn alt" href="scoring-guide.html">Scoring guide</a></section>
{intro}
<h2 id="roles">Roles ({len(bank)})</h2>
<input id="q" type="search" placeholder="Filter roles or competencies, e.g. sales, empathy, SQL" aria-label="Filter roles">
<div class="grid" id="roles-grid">
{cards}
</div>
{tail}
<script>
document.getElementById('q').addEventListener('input',function(e){{var v=e.target.value.toLowerCase();document.querySelectorAll('#roles-grid .card').forEach(function(c){{c.style.display=c.dataset.name.indexOf(v)>-1?'':'none';}});}});
</script>"""
    body = fix_links(body, 0)
    open(os.path.join(SITE, "index.html"), "w", encoding="utf-8").write(page(
        "Structured Interview Rubrics & Question Bank by Infyva", body,
        f"Free MIT-licensed structured interview questions and 1 to 5 anchored scoring rubrics for {len(bank)} roles.", 0, ""))

    for r in bank:
        src = open(os.path.join(ROOT, "roles", r["slug"], "README.md"), encoding="utf-8").read()
        h = fix_links(md(src), 1)
        nav = f'<p><a href="../index.html#roles">&larr; All roles</a> · <a href="{REPO}/blob/main/roles/{r["slug"]}/README.md">Edit this rubric on GitHub</a></p>'
        open(os.path.join(SITE, "roles", r["slug"] + ".html"), "w", encoding="utf-8").write(page(
            f'{r["title"]} interview questions and scoring rubric', nav + h,
            f'{len(r["questions"])} structured interview questions for {r["title"]} with 1 to 5 anchored scoring rubrics, green flags and red flags.', 1, f'roles/{r["slug"]}.html'))

    for name in ("scoring-guide", "running-a-structured-interview"):
        src = open(os.path.join(ROOT, "docs", name + ".md"), encoding="utf-8").read()
        h = fix_links(md(src), 0)
        open(os.path.join(SITE, name + ".html"), "w", encoding="utf-8").write(page(
            name.replace("-", " ").capitalize() + " | Structured Interview Rubrics", h, "Guide from the Structured Interview Rubrics & Question Bank by Infyva.", 0, name + ".html"))

    urls = [""] + ["scoring-guide.html", "running-a-structured-interview.html"] + [f'roles/{r["slug"]}.html' for r in bank]
    open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("site pages:", len(urls))

if __name__ == "__main__":
    main()
