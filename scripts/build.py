#!/usr/bin/env python3
"""Build the role folders and combined data files from src/roles/*.txt.

Usage: python3 scripts/build.py
"""
import csv, glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIC = {
    4: "Good: a relevant example with the candidate's own actions and a result; only minor gaps.",
    3: "Adequate: a relevant example, but thin on detail, own actions or results; needed prompting.",
    2: "Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill.",
}
PREFIX = {}

def parse():
    roles, cur = [], None
    for path in sorted(glob.glob(os.path.join(ROOT, "src", "roles", "*.txt"))):
        for line in open(path, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line.strip():
                continue
            parts = line.split("|")
            k = parts[0]
            if k == "ROLE":
                cur = {"slug": parts[1], "title": parts[2], "scope": parts[3], "competencies": [], "extra": [], "green": [], "red": []}
                roles.append(cur)
            elif k == "C":
                five = parts[4].split(":", 1)[1].strip()
                one = parts[5].split(":", 1)[1].strip()
                cur["competencies"].append({"name": parts[1], "behavioral": parts[2], "situational": parts[3], "five": five, "one": one})
            elif k == "X":
                cur["extra"].append({"question": parts[1], "type": "behavioral" if parts[2] == "B" else "situational", "competency": parts[3]})
            elif k == "G":
                cur["green"].append(parts[1])
            elif k == "R":
                cur["red"].append(parts[1])
    return roles

def short(slug):
    return "".join(w[0] for w in slug.split("-"))[:4]

def build():
    roles = parse()
    bank, rows = [], []
    for r in roles:
        pre = short(r["slug"])
        n = 0
        qs = []
        for c in r["competencies"]:
            for t in ("behavioral", "situational"):
                n += 1
                qs.append({"id": "%s-%02d" % (r["slug"], n), "competency": c["name"], "type": t, "question": c[t]})
        for x in r["extra"]:
            n += 1
            qs.append({"id": "%s-%02d" % (r["slug"], n), "competency": x["competency"], "type": x["type"], "question": x["question"]})
        assert 10 <= len(qs) <= 15, (r["slug"], len(qs))
        rubric = []
        for c in r["competencies"]:
            rubric.append({"competency": c["name"], "anchors": {"5": c["five"], "4": GENERIC[4], "3": GENERIC[3], "2": GENERIC[2], "1": c["one"]}})
        entry = {"slug": r["slug"], "title": r["title"], "scope": r["scope"], "questions": qs, "rubric": rubric, "green_flags": r["green"], "red_flags": r["red"]}
        bank.append(entry)
        for q in qs:
            rows.append({"id": q["id"], "role_slug": r["slug"], "role": r["title"], "competency": q["competency"], "type": q["type"], "question": q["question"]})
        write_role(entry)
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "interview-bank.json"), "w", encoding="utf-8") as f:
        json.dump({"license": "MIT", "source": "https://github.com/infyva-ai/interview-rubrics", "roles": bank}, f, indent=2, ensure_ascii=False)
    with open(os.path.join(ROOT, "data", "questions.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "role_slug", "role", "competency", "type", "question"])
        w.writeheader(); w.writerows(rows)
    write_readme_table(bank, len(rows))
    print("roles", len(bank), "questions", len(rows))

def write_role(e):
    d = os.path.join(ROOT, "roles", e["slug"])
    os.makedirs(d, exist_ok=True)
    L = []
    L.append("# %s: structured interview rubric and question bank\n" % e["title"])
    L.append("> **Scope:** %s\n" % e["scope"])
    L.append("Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).\n")
    L.append("## Competencies\n")
    for i, c in enumerate(e["rubric"], 1):
        L.append("%d. %s" % (i, c["competency"]))
    L.append("")
    L.append("## Questions (%d)\n" % len(e["questions"]))
    L.append("Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.\n")
    L.append("| ID | Type | Competency | Question |\n|---|---|---|---|")
    for q in e["questions"]:
        L.append("| %s | %s | %s | %s |" % (q["id"], "B" if q["type"] == "behavioral" else "S", q["competency"], q["question"].replace("|", "/")))
    L.append("")
    L.append("Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*\n")
    L.append("## Scoring rubric (1 to 5)\n")
    L.append("Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.\n")
    for c in e["rubric"]:
        L.append("### %s\n" % c["competency"])
        L.append("| Score | What the answer looks like |\n|---|---|")
        L.append("| 5 | %s |" % c["anchors"]["5"])
        for s in ("4", "3", "2"):
            L.append("| %s | %s |" % (s, c["anchors"][s]))
        L.append("| 1 | %s |" % c["anchors"]["1"])
        L.append("")
    L.append("## Green flags\n")
    L += ["- " + g for g in e["green_flags"]]
    L.append("\n## Red flags\n")
    L += ["- " + g for g in e["red_flags"]]
    L.append("\nFlags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.\n")
    L.append("---\n")
    L.append("Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator\n")
    open(os.path.join(d, "README.md"), "w", encoding="utf-8").write("\n".join(L))

def write_readme_table(bank, nq):
    p = os.path.join(ROOT, "README.md")
    if not os.path.exists(p):
        return
    s = open(p, encoding="utf-8").read()
    rows = ["| Role | Questions | Folder |", "|---|---|---|"]
    for e in bank:
        rows.append("| %s | %d | [roles/%s](roles/%s/README.md) |" % (e["title"], len(e["questions"]), e["slug"], e["slug"]))
    block = "<!-- ROLES:START -->\n" + "\n".join(rows) + "\n\n**%d roles, %d questions.**\n<!-- ROLES:END -->" % (len(bank), nq)
    s = re.sub(r"<!-- ROLES:START -->.*?<!-- ROLES:END -->", lambda m: block, s, flags=re.S)
    open(p, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    build()
