# Human Review Attestation (template)

Draft template, two parts. Part 1 is the practitioner's record that they reviewed what AI wrote into the medical record. Part 2 is a periodic check, by someone other than the reviewer, that human review is happening in fact. The author's wording. Have counsel review before use. Not legal advice. Text in [square brackets] is a placeholder.

Supports: Texas Health & Safety Code §183.005(a)(3) (S7); the human oversight test in `../impact-assessment/` Step 4; CHAI 4.1.4.

## Why two parts

Texas permits a practitioner to use AI for diagnostic purposes on three conditions: the practitioner acts within the scope of their license, the use is not otherwise restricted or prohibited by state or federal law, and the practitioner reviews all records created with AI in a manner consistent with the medical records standards developed by the Texas Medical Board (§183.005(a), S7). Confirm the current Board standards with counsel; this kit has not verified them.

A signed sentence shows that someone clicked. It does not show that review was possible. A reviewer who is handed hundreds of items an hour is a rubber stamp, whatever they sign. Part 2 checks the conditions that make Part 1 true.

## Part 1. Practitioner attestation (per record)

Add to the note or order, as a statement the practitioner affirms at signing. Do not pre-check it and do not apply it automatically.

> I reviewed the content in this record that was created with artificial intelligence. I corrected what was wrong, and what remains reflects my own clinical judgment.
>
> [Practitioner name, credential], [date and time]

Configuration notes for the EHR team:

- The record keeps which parts were AI-created, so that "all records created with artificial intelligence" can be identified later.
- The attestation is a separate act from signing the note. A single click that does both is not evidence of review.
- Edits made before signing are retained. The share of AI drafts signed with no edits is one of the measures in Part 2.

## Part 2. Oversight attestation (per tool, per [quarter])

Completed by [department lead or system owner], who is not one of the reviewers, from system data and observation.

| Field | Entry |
| --- | --- |
| Tool and version | |
| Period covered | |
| Reviewer role (a named role, such as "rapid-response nurse", not "clinical staff") | |
| Number of reviewers in the period | |
| Items presented for review in the period | |
| Items per reviewer per hour: median and busiest hour | |
| Limit set at approval (items per hour above which review is not credible) | |
| Was the limit exceeded? When, and what was done | |
| Do reviewers have the authority to overrule the tool? Where is that written? | |
| Overrules in the period (count), with examples | |
| AI drafts signed with no edits (count and share) | |
| Time from output to review: median | |
| Reviewers trained on this tool and version (count of total) | |
| Safety events or complaints in the period involving this tool | |

**Reading the numbers.** Zero overrules across a large volume has two explanations: the tool is always right, or nobody is checking. Sample [20] items and have a second reviewer re-review them blind to find out which. The same applies to a very high share of drafts signed without edits.

**If the limit was exceeded,** review during that time is recorded as not performed, the affected items are listed, and the system owner decides whether they are re-reviewed. This goes to the AI governance committee as a reassessment trigger.

### Attestation

> For the period above, review of this tool's output was carried out by the named role, at a volume that allowed each item to be considered, by people with the authority to overrule it. Exceptions are listed above.

| | Name and title | Date | Signature |
| --- | --- | --- | --- |
| Completed by | | | |
| System owner | | | |

The signatures belong to people. The tool, its vendor and its audit log are sources for this form and cannot sign it.
