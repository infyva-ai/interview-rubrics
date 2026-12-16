# Security Engineer: structured interview rubric and question bank

> **Scope:** Application, cloud or product security

Ask every candidate for this role the same questions, score each answer on the 1 to 5 anchored scale below, and decide only after all interviewers have scored independently. See the [scoring guide](../../docs/scoring-guide.md) and the [interview process guide](../../docs/running-a-structured-interview.md).

## Competencies

1. Threat modeling and risk
2. Technical depth
3. Incident response
4. Working with engineering teams
5. Keeping current and ethics

## Questions (12)

Type: **B** = behavioral (past experience), **S** = situational (hypothetical). Pick the questions you will use before the first interview, then use them for every candidate.

| ID | Type | Competency | Question |
|---|---|---|---|
| security-engineer-01 | B | Threat modeling and risk | Tell me about a system you threat modeled. What threats did you find, and what changed? |
| security-engineer-02 | S | Threat modeling and risk | A team plans to launch a file-upload feature next month. How would you assess its security risks? |
| security-engineer-03 | B | Technical depth | Describe a vulnerability you found or fixed. How did you confirm it and how was it fixed? |
| security-engineer-04 | S | Technical depth | You see user input being placed directly into a database query in a code review. What do you tell the developer? |
| security-engineer-05 | B | Incident response | Tell me about a security incident you helped handle. What was your role? |
| security-engineer-06 | S | Incident response | An alert suggests a production server may be compromised. What are your first steps? |
| security-engineer-07 | B | Working with engineering teams | Tell me about a time you had to convince a team to fix a security issue they did not prioritize. |
| security-engineer-08 | S | Working with engineering teams | A product team says your security requirement will delay their launch by two weeks. What do you do? |
| security-engineer-09 | B | Keeping current and ethics | How do you keep up with new vulnerabilities and attack techniques? |
| security-engineer-10 | S | Keeping current and ethics | You discover a vulnerability in a third-party product your company uses. What do you do? |
| security-engineer-11 | S | Technical depth | Walk me through how you would secure secrets such as API keys in a CI/CD pipeline. |
| security-engineer-12 | B | Working with engineering teams | Tell me about a security control you introduced that developers actually liked using. Why did it work? |

Follow-up probes that work for any question: *What was your specific role? What did you do first? What was the result? What would you do differently?*

## Scoring rubric (1 to 5)

Score each competency separately, using the evidence in the candidate's answers. Anchors 5 and 1 are specific to this role; 4, 3 and 2 are shared across all roles in this repository.

### Threat modeling and risk

| Score | What the answer looks like |
|---|---|
| 5 | Identifies assets, entry points and realistic attackers, ranks risks by impact and likelihood, and proposes controls proportional to the risk. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Lists generic vulnerabilities without context, or treats every finding as equally critical. |

### Technical depth

| Score | What the answer looks like |
|---|---|
| 5 | Explains the root cause accurately, shows how to reproduce it safely, and recommends a fix that addresses the cause. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Names tools or buzzwords without explaining the underlying issue, or suggests fixes that do not address the cause. |

### Incident response

| Score | What the answer looks like |
|---|---|
| 5 | Contains first, preserves evidence, communicates clearly, and follows up with a review of what allowed the incident. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Rushes to fix without preserving evidence, hides the problem, or has no sense of priorities. |

### Working with engineering teams

| Score | What the answer looks like |
|---|---|
| 5 | Explains risk in business terms, offers practical alternatives, and builds habits like secure defaults and reviews. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | Relies on authority or fear, blocks work without options, or treats developers as adversaries. |

### Keeping current and ethics

| Score | What the answer looks like |
|---|---|
| 5 | Follows trusted sources, practices within authorization, and handles disclosure responsibly. |
| 4 | Good: a relevant example with the candidate's own actions and a result; only minor gaps. |
| 3 | Adequate: a relevant example, but thin on detail, own actions or results; needed prompting. |
| 2 | Weak: the example is vague, off-topic or mostly about other people; little evidence of the skill. |
| 1 | No habit of learning, or describes testing systems without permission. |

## Green flags

- Explains tradeoffs between security and usability or delivery speed
- Describes responsible disclosure or authorization boundaries without prompting
- Uses concrete examples with root causes and fixes
- Talks about prevention and secure defaults, not only detection

## Red flags

- Describes accessing systems without authorization
- Cannot explain a common vulnerability such as injection or XSS at a basic level
- Treats compliance checklists as the whole of security
- Dismisses developers' constraints entirely

Flags are prompts for follow-up questions, not automatic pass or fail decisions. Base the final decision on the scored evidence.

---

Part of [Structured Interview Rubrics & Question Bank](../../README.md), MIT licensed. Made by Infyva (https://infyva.ai). Try the free question generator: https://www.infyva.ai/tools/interview-question-generator
