# AI Tool Intake Form (template)

Draft template. One form per tool, or per embedded AI feature being switched on. A blank field is an open item, and the form does not go to the committee with open items in Parts A to C. Text in [square brackets] is a placeholder.

Supports: RUAIH.04.01.01 EP1, EP4, EP5; RUAIH.06.01.01 EP1; CHAI 2.3, 3.10, 4.1.1, 4.2.1.

## Part A. The request (completed by the requester)

| Field | Entry |
| --- | --- |
| Tool or feature, vendor, version | |
| Requester and department | |
| Proposed system owner (a named person) | |
| New purchase, embedded feature, or built in-house | |
| Intended use, in one sentence | |
| Decision it influences, and who makes that decision today | |
| What it will not be used for | |
| Patients or staff affected, and the setting | |
| Does a human review each output before anything happens? Who, and how many outputs per hour? | |
| What happens if the tool is unavailable | |

## Part B. What the vendor or developer provided (completed with vendor management)

Use `../vendor-assessment/vendor-questionnaire.csv`. Record what was received, not what was promised.

| Item | Received? | Reference |
| --- | --- | --- |
| Intended-use statement and exclusions (V01) | | |
| FDA status and rationale (V02) | | |
| Validation evidence (V05) | | |
| Known limitations (V06) | | |
| Errors by patient group (V08) | | |
| Model card or equivalent (V11) | | |
| Any question the vendor refused | | |

## Part C. Data and security (completed with privacy and security)

| Field | Entry |
| --- | --- |
| Does the tool create, receive, store or send protected health information? | |
| Business associate agreement or data use agreement in place? Reference | |
| Does the vendor use our data to train or improve models? | |
| Security review completed? Reference | |

## Part D. Risk categorization (completed by the committee's reviewer)

Rate each domain and give the reason. The highest rating sets the category.

| Domain | Low / medium / high | Reason |
| --- | --- | --- |
| Patient safety | | |
| Financial | | |
| Legal and regulatory | | |
| Operational | | |

| Field | Entry |
| --- | --- |
| Risk category | |
| Validation required before go-live | |
| Pilot required before wider deployment? Reason | |
| Monitoring required, and how often | |
| Training required, and for which roles | |
| Impact assessment required? (`../impact-assessment/`) | |
| Patient disclosure required? (`clinician-disclosure-script.md`) | |

## Part E. Decision

| Field | Entry |
| --- | --- |
| Decision: approve, approve with conditions, pilot only, decline | |
| Conditions | |
| Decided by (name, title) | |
| Date | |
| Entered in the AI inventory on | |
| Next review due | |

The decision is made and signed by a person with the authority to make it. A vendor's recommendation or a tool's output is input to this form, not a signature on it.
