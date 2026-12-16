# Structured Interview Rubrics & Question Bank

![Structured Interview Rubrics and Question Bank, made by Infyva](assets/social-card.png)

**Website:** https://infyva-ai.github.io/interview-rubrics/ · **Data:** [JSON](data/interview-bank.json) · [CSV](data/questions.csv) · **License:** MIT

Free, MIT-licensed interview questions, 1 to 5 anchored scoring rubrics, and red and green flags for 35 common roles, in Markdown, JSON and CSV. Copy them, adapt them, and use them in your own hiring process.

> Made by Infyva (https://infyva.ai) — try the free question generator https://www.infyva.ai/tools/interview-question-generator

## What is a structured interview?

A structured interview is one where every candidate for a role is asked the same job-related questions, in the same order, and every answer is rated against the same predefined scale. The US Office of Personnel Management describes it as a method that measures job-related competencies by systematically asking about past behavior or proposed behavior in hypothetical situations, with all candidates asked the same predetermined questions and all responses evaluated on the same rating scale.

The opposite is the unstructured interview: a free-flowing conversation where each candidate gets different questions and the interviewer forms an overall impression.

## Why bother? What the research says

- **Structured interviews predict job performance better than unstructured ones.** Schmidt and Hunter's 1998 review of 85 years of selection research in *Psychological Bulletin* reported operational validity estimates of .51 for structured interviews and .38 for unstructured interviews ([doi:10.1037/0033-2909.124.2.262](https://doi.org/10.1037/0033-2909.124.2.262)). McDaniel, Whetzel, Schmidt and Maurer (1994), a meta-analysis based on 245 validity coefficients, also found that structured interviews had higher validity than unstructured ones ([doi:10.1037/0021-9010.79.4.599](https://doi.org/10.1037/0021-9010.79.4.599)).
- **The size of the estimates has been revised downward.** Sackett, Zhang, Berry and Lievens (2022) showed that range-restriction corrections commonly used in earlier meta-analyses often overcorrect, so the validity of many selection procedures had been substantially overestimated. Their revised estimates put structured interviews at .42 and unstructured interviews at .19, with mean estimates reduced by .10 to .20 points for most procedures; structured interviews emerged as the top-ranked selection procedure, and most procedures that ranked high before remained high ([doi:10.1037/apl0000994](https://doi.org/10.1037/apl0000994); figures as tabulated in [Annual Review of Organizational Psychology and Organizational Behavior, Table 1](https://www.annualreviews.org/content/table/10.1146/annurev-orgpsych-020924-072127.t1)).
- **Structure has many components.** Campion, Palmer and Campion (1997) reviewed the ways interviews can be structured and identified fifteen components that may enhance either the content of the interview or the evaluation process, and concluded that interviews can be enhanced by using components of structure ([doi:10.1111/j.1744-6570.1997.tb00709.x](https://doi.org/10.1111/j.1744-6570.1997.tb00709.x)). Levashina, Hartwell, Morgeson and Campion (2014) reviewed two decades of later research on topics including the definition of structure, reducing bias through structure, situational versus past-behavior questions, developing rating scales, and probing and follow-up ([doi:10.1111/peps.12052](https://doi.org/10.1111/peps.12052)).
- **Practitioner guidance agrees.** Google's re:Work guide describes using vetted, role-relevant questions, recording comprehensive notes of answers, scoring with standardized rubrics so reviewers share an understanding of what outstanding, solid, borderline and poor responses look like, and training and calibrating interviewers. It also notes that rubrics are hard to develop, which is the gap this repository tries to fill.

Validity figures are population estimates from meta-analyses. They say that structure helps on average, not that any one interview or score is accurate.

## What's inside

- **35 role rubrics**, each with 5 competencies, 12 interview questions (behavioral and situational), role-specific anchors for scores 5 and 1, and green and red flags.
- **Two guides:** a [scoring guide](docs/scoring-guide.md) and a [guide to running a structured interview](docs/running-a-structured-interview.md).
- **Machine-readable data:** every question and rubric in [JSON](data/interview-bank.json), and one row per question in [CSV](data/questions.csv), easy to load into a spreadsheet, an ATS template or a notebook.
- **A browsable website:** https://infyva-ai.github.io/interview-rubrics/

## How to use this repository

1. **Pick a role** from the table below and open its page, or browse the [website](https://infyva-ai.github.io/interview-rubrics/).
2. **Choose 5 to 8 questions** that cover its competencies. Write the list down and use the same list for every candidate.
3. **Brief interviewers** with the [scoring guide](docs/scoring-guide.md) and the [interview process guide](docs/running-a-structured-interview.md).
4. **Take notes during the interview**, quoting what the candidate said. Score each competency right after the interview, before talking to other interviewers.
5. **Calibrate.** Have two interviewers score the same candidates independently, discuss every gap of two or more points, and tighten the anchors.
6. **Decide** with a person in charge, based on the scored evidence. Do not let a single strong or weak answer decide.

## Scoring scale

| Score | Meaning |
|---|---|
| 5 | Strong: specific, relevant, and shows the skill at the level the role needs |
| 4 | Good: relevant example with the candidate's own actions and a result; minor gaps |
| 3 | Adequate: relevant but thin on detail, own actions or results; needed prompting |
| 2 | Weak: vague or off-topic; little evidence of the skill |
| 1 | Poor: no relevant example, or behavior that conflicts with the role's requirements |

Each role README has role-specific anchors for 5 and 1.

## Roles

<!-- ROLES:START -->
| Role | Questions | Folder |
|---|---|---|
| Software Engineer | 12 | [roles/software-engineer](roles/software-engineer/README.md) |
| Data Analyst | 12 | [roles/data-analyst](roles/data-analyst/README.md) |
| Sales Development Representative (SDR) | 12 | [roles/sales-development-rep](roles/sales-development-rep/README.md) |
| Account Executive (AE) | 12 | [roles/account-executive](roles/account-executive/README.md) |
| Customer Support Agent | 12 | [roles/customer-support-agent](roles/customer-support-agent/README.md) |
| Registered Nurse (RN) | 12 | [roles/registered-nurse](roles/registered-nurse/README.md) |
| Warehouse Associate | 12 | [roles/warehouse-associate](roles/warehouse-associate/README.md) |
| Recruiter (Talent Acquisition) | 12 | [roles/recruiter](roles/recruiter/README.md) |
| Product Manager | 12 | [roles/product-manager](roles/product-manager/README.md) |
| Engineering Manager | 12 | [roles/engineering-manager](roles/engineering-manager/README.md) |
| UX / Product Designer | 12 | [roles/ux-designer](roles/ux-designer/README.md) |
| Marketing Manager | 12 | [roles/marketing-manager](roles/marketing-manager/README.md) |
| Accountant | 12 | [roles/accountant](roles/accountant/README.md) |
| HR Generalist | 12 | [roles/hr-generalist](roles/hr-generalist/README.md) |
| Project Manager | 12 | [roles/project-manager](roles/project-manager/README.md) |
| Customer Success Manager | 12 | [roles/customer-success-manager](roles/customer-success-manager/README.md) |
| Sales Manager | 12 | [roles/sales-manager](roles/sales-manager/README.md) |
| Financial Analyst | 12 | [roles/financial-analyst](roles/financial-analyst/README.md) |
| Administrative Assistant | 12 | [roles/administrative-assistant](roles/administrative-assistant/README.md) |
| Retail Sales Associate | 12 | [roles/retail-associate](roles/retail-associate/README.md) |
| Restaurant Server | 12 | [roles/restaurant-server](roles/restaurant-server/README.md) |
| Commercial Truck Driver | 12 | [roles/truck-driver](roles/truck-driver/README.md) |
| K-12 Teacher | 12 | [roles/teacher](roles/teacher/README.md) |
| Field Service Technician | 12 | [roles/field-service-technician](roles/field-service-technician/README.md) |
| DevOps / Site Reliability Engineer | 12 | [roles/devops-engineer](roles/devops-engineer/README.md) |
| Data Scientist | 12 | [roles/data-scientist](roles/data-scientist/README.md) |
| Operations Manager | 12 | [roles/operations-manager](roles/operations-manager/README.md) |
| QA / Test Engineer | 12 | [roles/qa-engineer](roles/qa-engineer/README.md) |
| Security Engineer | 12 | [roles/security-engineer](roles/security-engineer/README.md) |
| Business Analyst | 12 | [roles/business-analyst](roles/business-analyst/README.md) |
| Executive Assistant | 12 | [roles/executive-assistant](roles/executive-assistant/README.md) |
| Account Manager | 12 | [roles/account-manager](roles/account-manager/README.md) |
| Pharmacist | 12 | [roles/pharmacist](roles/pharmacist/README.md) |
| Machine Learning Engineer | 12 | [roles/machine-learning-engineer](roles/machine-learning-engineer/README.md) |
| Technical Support Engineer | 12 | [roles/technical-support-engineer](roles/technical-support-engineer/README.md) |

**35 roles, 420 questions.**
<!-- ROLES:END -->

## Use the data in your own tools

```python
import json
bank = json.load(open("data/interview-bank.json", encoding="utf-8"))
role = next(r for r in bank["roles"] if r["slug"] == "customer-support-agent")
for q in role["questions"]:
    print(q["id"], q["type"], q["question"])
```

```bash
# Rebuild the role pages, data files and website after editing src/roles/*.txt
python3 scripts/build.py
pip install markdown && python3 scripts/build_site.py
```

## Data files

- [`data/interview-bank.json`](data/interview-bank.json): every role with its questions, rubric anchors and flags.
- [`data/questions.csv`](data/questions.csv): one row per question (id, role, competency, type, question).

## Important notes

- **This is not legal advice.** Interview practices are regulated differently in different places. Keep questions job-related, do not ask about protected characteristics, apply the same process to everyone, offer reasonable accommodations, and check the rules where you hire.
- **Credentials need separate verification.** Licences, certifications and right-to-work checks are not replaced by an interview.
- **Adapt to your job.** These are starting points for typical roles. Edit competencies and anchors to match your own job analysis, level and context.
- **Do not use flags as automatic rejections.** They are prompts for follow-up.

## Contributing

New roles, better questions and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Sources

- Schmidt, F. L., & Hunter, J. E. (1998). The validity and utility of selection methods in personnel psychology: Practical and theoretical implications of 85 years of research findings. *Psychological Bulletin, 124*(2), 262-274. https://doi.org/10.1037/0033-2909.124.2.262
- Sackett, P. R., Zhang, C., Berry, C. M., & Lievens, F. (2022). Revisiting meta-analytic estimates of validity in personnel selection: Addressing systematic overcorrection for restriction of range. *Journal of Applied Psychology, 107*(11), 2040-2068. https://doi.org/10.1037/apl0000994
- McDaniel, M. A., Whetzel, D. L., Schmidt, F. L., & Maurer, S. D. (1994). The validity of employment interviews: A comprehensive review and meta-analysis. *Journal of Applied Psychology, 79*(4), 599-616. https://doi.org/10.1037/0021-9010.79.4.599
- Campion, M. A., Palmer, D. K., & Campion, J. E. (1997). A review of structure in the selection interview. *Personnel Psychology, 50*(3), 655-702. https://doi.org/10.1111/j.1744-6570.1997.tb00709.x
- Levashina, J., Hartwell, C. J., Morgeson, F. P., & Campion, M. A. (2014). The structured employment interview: Narrative and quantitative review of the research literature. *Personnel Psychology, 67*(1), 241-293. https://doi.org/10.1111/peps.12052
- Google re:Work. A guide to structured interviewing for better hiring practices. https://rework.withgoogle.com/intl/en/guides/a-guide-to-structured-interviewing-for-better-hiring-practices
- US Office of Personnel Management. Structured Interviews. https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/

## License

[MIT](LICENSE). Use it for anything, including commercial hiring, with the copyright notice kept. Attribution to Infyva is appreciated but not required beyond that.

---

Made by Infyva (https://infyva.ai) — try the free question generator https://www.infyva.ai/tools/interview-question-generator
