# DevOps / Site Reliability Engineer: structured interview rubric and question bank

> **Scope:** Infrastructure, CI/CD and operations

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. Reliability and incident response
2. Automation and infrastructure
3. Security and risk awareness
4. Collaboration with developers
5. Observability and capacity

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| devops-engineer-01 | B | Reliability and incident response | Tell me about the worst incident you handled. What was your role and what changed after? |
| devops-engineer-02 | S | Reliability and incident response | An alert fires at 3 a.m. for elevated error rates. What are your first steps? |
| devops-engineer-03 | B | Automation and infrastructure | Describe automation you built that saved time or reduced risk. |
| devops-engineer-04 | S | Automation and infrastructure | A manual deployment step keeps causing errors. What do you do? |
| devops-engineer-05 | B | Security and risk awareness | Describe a security issue you found or handled. |
| devops-engineer-06 | S | Security and risk awareness | A secret was committed to a repository. What do you do? |
| devops-engineer-07 | B | Collaboration with developers | Tell me about working with a team that resisted a change. |
| devops-engineer-08 | S | Collaboration with developers | Developers want to deploy on Fridays. How do you respond? |
| devops-engineer-09 | B | Observability and capacity | How do you decide what to monitor and alert on? |
| devops-engineer-10 | S | Observability and capacity | Alerts are noisy and the team ignores them. What do you do? |
| devops-engineer-11 | B | Automation and infrastructure | Walk me through your CI/CD pipeline design. |
| devops-engineer-12 | S | Reliability and incident response | How would you migrate a service with minimal downtime? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### Reliability and incident response

| Score | What the answer looks like |
|---|---|
| 5 | Triage, mitigate, communicate, then blameless post-incident learning. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Hero fixes without follow-up. |

### Automation and infrastructure

| Score | What the answer looks like |
|---|---|
| 5 | Automates, tests, documents, measures effect. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Keeps workaround. |

### Security and risk awareness

| Score | What the answer looks like |
|---|---|
| 5 | Rotate immediately, investigate, and prevent recurrence. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Deletes the commit only. |

### Collaboration with developers

| Score | What the answer looks like |
|---|---|
| 5 | Explains risk, offers guardrails, collaborates. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Blocks without a plan. |

### Observability and capacity

| Score | What the answer looks like |
|---|---|
| 5 | Reduces noise, defines SLOs. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Adds more alerts. |

## Green flags

- Blameless post-incident culture
- Quantified improvements (MTTR, deploy frequency)
- Talks about SLOs
- Documents runbooks

## Red flags

- Blames individuals
- No monitoring stories
- Ignores security
- Manual-only mindset

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
