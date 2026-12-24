# vendor-assessment

A due-diligence questionnaire for a health-AI vendor: 30 questions, each with the evidence to ask for and the answer that should worry you.

Status: **author** method (see `../SOURCES.md` for status values). The mapping of each question to CHAI controls and RUAIH certification EPs is the author's judgment. Not yet tested in a real procurement. Not legal advice; have counsel review contract terms.

## Why it exists

The certification standards put the burden on the organization, not the vendor. At intake the organization obtains validation evidence, intended use, bias evaluation and known risks from the vendor (RUAIH.06.01.01 EP1), reviews that evidence and then verifies locally (RUAIH.04.01.01 EP3). A vendor's statement is where the work starts.

One thing changed late in 2026. ONC's HTI-5 final rule removes the source attribute ("model card") requirements from the decision support criterion of health IT certification, effective December 28, 2026 (S15). A certified EHR is no longer required to hand you that documentation for the AI inside it. Ask for it by contract (question V11).

## Files

| File | What it is |
| --- | --- |
| `vendor-questionnaire.csv` | 30 questions in 11 sections, with `evidence_to_request`, `red_flag`, the CHAI controls and RUAIH EPs each one supports, and its basis |
| `vendor-response-template.csv` | One row per question for the vendor's answer and your reviewer's status |

Sections: A intended use and regulatory status; B development data and validation; C bias; D documentation and transparency; E monitoring and change; F security; G data use and privacy; H safety events; I human oversight and training; J patient transparency; K contract terms.

## How to use it

1. Send the questions before the demo, not after the contract is drafted. Drop sections that cannot apply (for example, G for a tool that never touches patient data) and say why in the record.
2. Record the vendor's answer in `vendor_response` and what they sent in `evidence_ref`.
3. Have a named reviewer set `status` for each row:

   | Status | Meaning |
   | --- | --- |
   | `evidenced` | The vendor answered and sent a document that supports the answer |
   | `stated only` | The vendor answered, with nothing to support it |
   | `refused` | The vendor declined, or answered "proprietary" |
   | `not applicable` | The question cannot apply to this product; reason recorded |

4. Treat a refusal as a finding. A blank and a refusal are different things, and only one of them is the vendor's choice.
5. Carry the answers into the intake form (`../policy-templates/ai-intake-form.md`) and, for a higher-risk tool, into the impact assessment (`../impact-assessment/`).

## Decision rule

The author's proposal; set your own and write it into the AI policy.

- Any `refused` in sections B, C, E or G needs either a compensating control you operate yourself or a recorded exception from the AI governance committee before purchase.
- `stated only` on validation (V05) or errors by group (V08) means local verification has to produce that evidence before go-live.
- A product whose regulatory status the vendor cannot explain (V02) does not go to a clinical pilot.

No score is produced. Thirty answers of uneven weight do not add up to a number worth having.

## Limits

- The questions fit predictive and generative clinical tools sold to a provider. A payer-side tool, or a model built in-house, needs different questions in sections A and G.
- V02 asks about FDA status and does not decide it. That is a regulatory question for counsel and the vendor (S14).
- V09 supports the organization's own duty under 45 CFR 92.210 (S13). It does not make the vendor responsible for that duty.
