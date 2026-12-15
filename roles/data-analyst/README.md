# Data Analyst: structured interview rubric and question bank

> **Scope:** Individual contributor

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. Analytical rigor
2. SQL and tooling
3. Business understanding
4. Communication of insight
5. Prioritization and ownership

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| data-analyst-01 | B | Analytical rigor | Describe an analysis where the first answer turned out to be wrong. How did you find out and what did you do? |
| data-analyst-02 | S | Analytical rigor | A dashboard shows conversion dropped 20 percent overnight. How do you determine whether it is real? |
| data-analyst-03 | B | SQL and tooling | Tell me about the most complex query or pipeline you have built. What made it hard and how did you validate it? |
| data-analyst-04 | S | SQL and tooling | You need to join two tables where the key is not unique. How do you proceed? |
| data-analyst-05 | B | Business understanding | Give an example of an analysis that changed a decision. What was the decision before and after? |
| data-analyst-06 | S | Business understanding | A stakeholder asks for a report but you suspect they are asking the wrong question. What do you do? |
| data-analyst-07 | B | Communication of insight | Tell me about explaining a complex finding to a non-technical audience. How did you structure it? |
| data-analyst-08 | S | Communication of insight | Your result contradicts what the VP believes. How do you present it? |
| data-analyst-09 | B | Prioritization and ownership | Describe a time you had more requests than capacity. How did you triage? |
| data-analyst-10 | S | Prioritization and ownership | Two teams each claim their request is the top priority. What do you do? |
| data-analyst-11 | B | Business understanding | Describe a metric you helped define. What were its weaknesses? |
| data-analyst-12 | S | Analytical rigor | How would you test whether a new onboarding flow improved retention? What could mislead you? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### Analytical rigor

| Score | What the answer looks like |
|---|---|
| 5 | Checks data quality, definitions, segmentation and instrumentation changes before concluding; states confidence and caveats. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Reports the number as found, no validation step, cannot name possible data issues. |

### SQL and tooling

| Score | What the answer looks like |
|---|---|
| 5 | Describes grain, joins, window functions or CTEs fluently and validates row counts and reconciliations. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Cannot describe a non-trivial query, or relies entirely on someone else to pull data. |

### Business understanding

| Score | What the answer looks like |
|---|---|
| 5 | Clarifies the underlying decision first, ties analysis to an action, and quantifies the effect. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Delivers whatever is requested, no link to a decision or outcome. |

### Communication of insight

| Score | What the answer looks like |
|---|---|
| 5 | Leads with the answer, uses simple visuals, states uncertainty plainly, and invites challenge. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Buries the conclusion in method detail or softens the finding until it says nothing. |

### Prioritization and ownership

| Score | What the answer looks like |
|---|---|
| 5 | Uses impact and effort, negotiates openly, and sets expectations in writing. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | First come first served, or silently drops work. |

## Green flags

- Names the decision the analysis supported
- Volunteers limitations and data caveats
- Describes reconciling numbers against a second source
- Documents queries or definitions so others can reuse them

## Red flags

- Cannot explain how a metric is calculated
- Confuses correlation with causation when probed
- No example of pushing back on a request
- Presents charts but no recommendation

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
