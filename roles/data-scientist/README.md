# Data Scientist: structured interview rubric and question bank

> **Scope:** Applied ML or statistics

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. Statistical and ML fundamentals
2. Problem framing
3. Experimentation
4. Communication
5. Engineering and reproducibility

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| data-scientist-01 | B | Statistical and ML fundamentals | Tell me about a model you built. How did you choose and validate it? |
| data-scientist-02 | S | Statistical and ML fundamentals | Your model has great accuracy on the test set but poor results in production. What do you check? |
| data-scientist-03 | B | Problem framing | Describe a time you reframed a vague business request. |
| data-scientist-04 | S | Problem framing | Stakeholders ask for AI to reduce churn. How do you begin? |
| data-scientist-05 | B | Experimentation | Tell me about an experiment you designed. What could have gone wrong? |
| data-scientist-06 | S | Experimentation | How do you decide sample size and duration for a test? |
| data-scientist-07 | B | Communication | Tell me about explaining model limits to non-technical leaders. |
| data-scientist-08 | S | Communication | A model flags certain groups more often. What do you do? |
| data-scientist-09 | B | Engineering and reproducibility | How do you make your work reproducible and maintainable? |
| data-scientist-10 | S | Engineering and reproducibility | You must hand off a notebook to engineering. How do you prepare it? |
| data-scientist-11 | B | Statistical and ML fundamentals | Describe a modeling approach you rejected and why. |
| data-scientist-12 | S | Statistical and ML fundamentals | How do you handle missing or biased training data? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### Statistical and ML fundamentals

| Score | What the answer looks like |
|---|---|
| 5 | Looks at leakage, drift, distribution shift, metrics suited to the problem. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Reports accuracy only. |

### Problem framing

| Score | What the answer looks like |
|---|---|
| 5 | Clarifies the decision, defines the target, and checks data feasibility. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Starts modeling. |

### Experimentation

| Score | What the answer looks like |
|---|---|
| 5 | Considers power, effect size, novelty effects, guardrails. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Stops when significant. |

### Communication

| Score | What the answer looks like |
|---|---|
| 5 | Investigates fairness, impacts, and reports honestly. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Dismisses. |

### Engineering and reproducibility

| Score | What the answer looks like |
|---|---|
| 5 | Clean code, tests, documentation, and monitoring. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Throws over the wall. |

## Green flags

- Explains limits and assumptions
- Ties modeling to decisions
- Cares about monitoring
- Honest about failures

## Red flags

- Only uses buzzwords
- No validation approach
- Ignores data quality
- Cannot explain the model simply

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
