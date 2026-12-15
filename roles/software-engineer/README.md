# Software Engineer: structured interview rubric and question bank

> **Scope:** Individual contributor, mid-level (adjust depth for junior or senior)

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. Technical problem solving
2. Code quality and ownership
3. Collaboration and communication
4. Learning and adaptability
5. Delivery and prioritization

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| software-engineer-01 | B | Technical problem solving | Tell me about a hard bug or performance problem you diagnosed. How did you narrow it down, and what did you change? |
| software-engineer-02 | S | Technical problem solving | You are handed a service that times out under load and you have no prior context. Walk me through your first two hours. |
| software-engineer-03 | B | Code quality and ownership | Describe a piece of code you wrote that you later regretted. What happened and what did you do about it? |
| software-engineer-04 | S | Code quality and ownership | A teammate's pull request works but is hard to read and has no tests. How do you review it? |
| software-engineer-05 | B | Collaboration and communication | Tell me about a time you disagreed with a teammate on a technical approach. How was it resolved? |
| software-engineer-06 | S | Collaboration and communication | A product manager asks for a feature you think will create heavy technical debt. What do you do? |
| software-engineer-07 | B | Learning and adaptability | Describe a time you had to learn an unfamiliar language, system or codebase quickly. How did you get productive? |
| software-engineer-08 | S | Learning and adaptability | Your team is switching a core component to a technology you have never used. How do you approach the first month? |
| software-engineer-09 | B | Delivery and prioritization | Tell me about a project that was at risk of slipping. What did you do? |
| software-engineer-10 | S | Delivery and prioritization | You have three urgent requests from three stakeholders and time for one. How do you decide? |
| software-engineer-11 | B | Technical problem solving | Walk me through a system you designed or significantly changed. What would you do differently now? |
| software-engineer-12 | S | Delivery and prioritization | A production incident wakes you at 2 a.m. and the cause is in code you did not write. What are your first five actions? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### Technical problem solving

| Score | What the answer looks like |
|---|---|
| 5 | Forms and tests hypotheses systematically, uses data (logs, profiles, traces), finds the root cause, and adds a guard so it does not recur. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Guesses or changes things at random, cannot describe how the cause was confirmed, or credits someone else for the fix. |

### Code quality and ownership

| Score | What the answer looks like |
|---|---|
| 5 | Names specific tradeoffs, owns the mistake, and describes concrete practices (tests, reviews, refactors). Feedback is kind and specific. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Blames deadlines or others, treats tests and review as optional, or gives only vague style opinions. |

### Collaboration and communication

| Score | What the answer looks like |
|---|---|
| 5 | Listens first, brings evidence, proposes options with costs, and commits to the decision once made. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Wins by escalating or going silent; cannot describe the other person's view fairly. |

### Learning and adaptability

| Score | What the answer looks like |
|---|---|
| 5 | Has a deliberate learning loop (reading, small experiments, asking targeted questions) and a concrete result. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Waits to be taught, avoids unfamiliar work, or cannot give a concrete example. |

### Delivery and prioritization

| Score | What the answer looks like |
|---|---|
| 5 | Surfaces risk early, cuts scope deliberately, communicates tradeoffs and still delivers the important part. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Hides problems until the deadline, or says yes to everything. |

## Green flags

- Explains tradeoffs and alternatives, not just the chosen solution
- Uses specific numbers or evidence when describing impact
- Talks about tests, monitoring and rollback without being prompted
- Credits teammates accurately and describes their own role precisely

## Red flags

- Cannot explain how their own code works at a basic level
- Every story ends with someone else being the problem
- Treats testing, review or on-call as someone else's job
- Answers stay abstract even after two follow-up probes

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
