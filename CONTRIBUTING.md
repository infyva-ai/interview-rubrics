# Contributing

Thank you for helping make interviews more consistent and fairer. This repository is a practical resource, so quality and usefulness matter more than quantity.

## What we welcome

- **New roles** (see the checklist below).
- **Better or additional questions** for existing roles.
- **Sharper rubric anchors** and realistic red and green flags.
- **Fixes** for typos, accuracy, unclear wording and broken links.
- **Translations** of role folders (open an issue first so we can agree on structure).

## How the repository is organized

Role content lives in plain-text source files under `src/roles/`. The Markdown role folders, `data/interview-bank.json` and `data/questions.csv` are generated from them by `scripts/build.py`. **Edit the source files, not the generated Markdown**, then run:

```bash
python3 scripts/build.py
```

Commit both the source change and the generated output.

### Source format

Each role is a block of pipe-separated lines:

```text
ROLE|slug|Display title|Scope or level note
C|Competency|Behavioral question|Situational question|5: what a 5 looks like|1: what a 1 looks like
X|Extra question|B or S|Competency it belongs to
G|Green flag
R|Red flag
```

Do not use the `|` character inside text.

## New role checklist

- [ ] 4 to 6 competencies, each with one behavioral and one situational question.
- [ ] 0 to 3 extra questions. Each role must end up with **10 to 15 questions**.
- [ ] Role-specific anchors for 5 and 1 on every competency (4, 3 and 2 are shared).
- [ ] At least 3 green flags and 3 red flags.
- [ ] Questions are job-related and answerable by a qualified candidate from experience or reasoning.
- [ ] No question asks about, or is a proxy for, a protected characteristic.
- [ ] Credential or licensing requirements are noted in the scope line and are not assessed by the interview.
- [ ] `python3 scripts/build.py` runs cleanly.

## Style

- Plain, specific, neutral language. No jargon unless the job uses it.
- Questions should be open-ended and invite examples.
- Anchors describe behavior and evidence, not personality traits.
- Do not include marketing or promotional content for any company or product.

## Pull requests

1. Fork the repository and create a branch.
2. Make your change in `src/roles/` (or the docs), and run the build script.
3. Open a pull request describing what you changed and why. Link a source if you are adding a factual claim.

By contributing you agree your contribution is released under the [MIT license](LICENSE).

## Legal note

This repository is not legal advice. Do not contribute content that would encourage discriminatory hiring.
