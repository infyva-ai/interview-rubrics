# QA / Test Engineer: structured interview rubric and question bank

> **Scope:** Manual and automated testing of web or mobile software

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. Test design and coverage
2. Automation and tooling
3. Bug reporting and communication
4. Quality mindset and risk
5. Curiosity and learning

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| qa-engineer-01 | B | Test design and coverage | Tell me about a feature where you found a serious bug that others had missed. How did you design the tests that caught it? |
| qa-engineer-02 | S | Test design and coverage | You are given a new password-reset flow and one day to test it. How do you decide what to test? |
| qa-engineer-03 | B | Automation and tooling | Describe a test suite you automated or improved. What did you automate first, and why? |
| qa-engineer-04 | S | Automation and tooling | Your regression suite takes three hours and fails randomly about once a week. What do you do? |
| qa-engineer-05 | B | Bug reporting and communication | Tell me about a bug report you wrote that a developer pushed back on. What happened? |
| qa-engineer-06 | S | Bug reporting and communication | A developer says a bug you filed is "working as designed" two days before release. How do you handle it? |
| qa-engineer-07 | B | Quality mindset and risk | Describe a release you were worried about. What did you raise, and what was decided? |
| qa-engineer-08 | S | Quality mindset and risk | You find a medium-severity bug on release day. The team wants to ship. What do you do? |
| qa-engineer-09 | B | Curiosity and learning | Tell me about a testing technique or tool you learned on your own. How did you apply it? |
| qa-engineer-10 | S | Curiosity and learning | You join a team whose product and stack are new to you. How do you get to useful testing in the first weeks? |
| qa-engineer-11 | S | Test design and coverage | Walk me through how you would test an API endpoint that creates an order. |
| qa-engineer-12 | B | Quality mindset and risk | Tell me about a time a bug escaped to production. What did you change afterwards? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### Test design and coverage

| Score | What the answer looks like |
|---|---|
| 5 | Breaks the feature into risks, covers happy paths, boundaries, errors and edge cases, and explains why each test matters. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Lists only the obvious happy path, or cannot explain how test cases were chosen. |

### Automation and tooling

| Score | What the answer looks like |
|---|---|
| 5 | Automates where it saves the most repeated effort, keeps tests independent and readable, and treats flaky tests as defects to fix. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Automates without a reason, or ignores flaky tests or simply reruns them. |

### Bug reporting and communication

| Score | What the answer looks like |
|---|---|
| 5 | Writes clear steps, expected and actual results and evidence, and discusses disagreements with facts and the user impact. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Vague reports, takes pushback personally, or escalates without evidence. |

### Quality mindset and risk

| Score | What the answer looks like |
|---|---|
| 5 | Weighs severity, likelihood and user impact, states the risk clearly, and respects that the release decision belongs to the team. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Treats every bug the same, blocks releases without reasoning, or stays silent about known risks. |

### Curiosity and learning

| Score | What the answer looks like |
|---|---|
| 5 | Explores the product deliberately, learns the domain and tools, and turns that learning into better tests. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Waits to be told exactly what to test, or cannot give an example of learning. |

## Green flags

- Asks about user impact and risk, not just pass or fail
- Describes steps to reproduce clearly and precisely
- Mentions exploratory testing alongside scripted tests
- Talks about preventing bugs, not only finding them

## Red flags

- Cannot explain the difference between severity and priority
- Blames developers for every escaped bug
- Sees testing as clicking through a checklist only
- No example of a bug they found themselves

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
