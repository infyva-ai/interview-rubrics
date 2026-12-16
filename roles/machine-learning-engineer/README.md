# Machine Learning Engineer: structured interview rubric and question bank

> **Scope:** Builds, deploys and maintains ML models in production

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. ML problem framing and modeling
2. Data quality and evaluation
3. Deployment and production
4. Software engineering practices
5. Communication and collaboration

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| machine-learning-engineer-01 | B | ML problem framing and modeling | Tell me about a machine learning problem you worked on from start to finish. How did you define success? |
| machine-learning-engineer-02 | S | ML problem framing and modeling | A team wants to predict customer churn. How would you approach the problem before training any model? |
| machine-learning-engineer-03 | B | Data quality and evaluation | Describe a time data problems affected a model. How did you find and fix them? |
| machine-learning-engineer-04 | S | Data quality and evaluation | Your model's offline accuracy is high, but users say its predictions are poor. What do you investigate? |
| machine-learning-engineer-05 | B | Deployment and production | Tell me about a model you deployed. How did you monitor it afterwards? |
| machine-learning-engineer-06 | S | Deployment and production | A model's performance slowly degrades over three months in production. What do you do? |
| machine-learning-engineer-07 | B | Software engineering practices | Describe how you keep machine learning code reproducible and maintainable. |
| machine-learning-engineer-08 | S | Software engineering practices | A teammate's experiment cannot be reproduced because the data and parameters were not recorded. What do you suggest? |
| machine-learning-engineer-09 | B | Communication and collaboration | Tell me about explaining a model's results or limitations to a non-technical stakeholder. |
| machine-learning-engineer-10 | S | Communication and collaboration | A product manager asks for a model that is "100% accurate". How do you respond? |
| machine-learning-engineer-11 | S | Deployment and production | Walk me through how you would detect and handle data drift. |
| machine-learning-engineer-12 | B | Data quality and evaluation | Tell me about a model you decided not to deploy. Why? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### ML problem framing and modeling

| Score | What the answer looks like |
|---|---|
| 5 | Clarifies the business goal, defines metrics that match it, sets a baseline, and chooses models for good reasons. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Starts with a complex model without defining the goal or a baseline. |

### Data quality and evaluation

| Score | What the answer looks like |
|---|---|
| 5 | Checks data quality, leakage and splits, evaluates on relevant slices, and compares against real-world behavior. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Trusts a single accuracy number, or ignores data issues. |

### Deployment and production

| Score | What the answer looks like |
|---|---|
| 5 | Plans for serving, monitoring, drift detection, rollback and retraining, and understands latency and cost constraints. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Treats deployment as handing off a notebook, or has no plan for monitoring. |

### Software engineering practices

| Score | What the answer looks like |
|---|---|
| 5 | Uses version control, testing, experiment tracking and code review, and writes code others can run. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Cannot reproduce their own results, or treats engineering practices as unnecessary. |

### Communication and collaboration

| Score | What the answer looks like |
|---|---|
| 5 | Explains tradeoffs and limitations clearly, sets realistic expectations, and works well with product and data partners. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Overpromises, or cannot explain results outside technical terms. |

## Green flags

- Mentions baselines and appropriate evaluation metrics
- Talks about data leakage or train-test split issues without prompting
- Considers monitoring, drift and retraining
- Explains tradeoffs between model complexity, latency and cost

## Red flags

- Cannot explain how they evaluated a model
- Claims results without describing the data or baseline
- Ignores production constraints entirely
- Overstates what a model can do

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
