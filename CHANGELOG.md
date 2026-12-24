# Changelog

## v0.2.0 — 2026-12-24
- `readiness-assessment/` built: `questionnaire.csv` (33 questions, one per RUAIH certification EP, each with the evidence that answers it and the CHAI controls behind it), `responses-template.csv`, `score.py` (gap report by standard; a yes without evidence, or with evidence older than the element's period, counts as partial; no percentage), tests, and a synthetic example
- `evidence-map/` built: `evidence-map.csv`, 69 artifacts across the 40 controls, each with the EPs it supports through its control, a suggested owner role, a cadence and its basis
- `vendor-assessment/` built: `vendor-questionnaire.csv`, 30 questions in 11 sections with evidence to request, red flags, and the CHAI controls and EPs each supports; response template; decision rule
- `policy-templates/` built: AI policy, intake form, patient disclosure script (Texas Health & Safety Code §183.005(b) and Business & Commerce Code §552.051) and human-review attestation
- `tools/check_consistency.py` added: checks control IDs, EP IDs, source IDs and file references across the kit
- Sources S15 (HTI-5 final rule: decision support source attributes removed from certification, effective 2026-12-28) and S16 (Texas Business & Commerce Code §552.051, enrolled text) added to `SOURCES.md`
- README: status table and reading order updated; CITATION moved to 0.2.0
- `impact-assessment/` added: an eight-part method (Step 0 declaration through Step 7 sign-off, with a hazard-analysis gate and a pre-registered validation protocol) for one clinical AI system, worked through on an inpatient sepsis early-warning model. Requires a licensed clinical approver alongside the system owner and accountable executive. Sources S10–S14 added to `SOURCES.md`
- `ruaih_certification` column filled for all 40 controls from the Joint Commission certification manual (final draft 2026-05-29): five chapters, nine standards, 33 EPs. `sources/ruaih-certification-standards.csv` added with paraphrased EPs and attribution. Gap lists in both directions added to `crosswalk/README.md`

## v0.1.0 — 2026-10-19
- Repository transferred to the certavon GitHub organization (2026-10-19); CITATION updated
- Crosswalk expanded from 8 domain rows to 40 control rows using CHAI's baseline operational controls (governance.chai.org/introduction, read 2026-10-19); `sources/chai-baseline-controls.csv` added with paraphrased controls and attribution
- `hipaa_nprm` column renamed `hipaa`; cells now cite the current rule where it applies and label NPRM items as proposed
- README: CC BY-NC-ND note on CHAI material
- Corrected: removed the claim that SB 1188 prohibits training AI on patient data; §183.005 imposes only license scope, no other legal bar, TMB-standard review of AI-created records, and patient disclosure
- Corrected: URAC column now uses URAC's seven published evaluation areas instead of invented names; full standards noted as paid
- Corrected: CHAI numbering aligned to CHAI's structure (domains 1–3, subdomains 4.1–4.5) instead of a flat eight
- Split the RUAIH column into `ruaih_guidance_2025` (verified against the seven-element Sept 2025 guidance) and `ruaih_certification` (empty until the certification standards are obtained)
- Replaced the row-level `verified` flag with `crosswalk/verification.csv` (one line per cell: status, source, date, note) and added `SOURCES.md`
- Added `docs/sources-to-acquire.md`
- README rewritten to state what the kit can and cannot do at element level

## v0.0.1 — 2026-10-10
- Repo scaffold: README, MIT license, CITATION
- `crosswalk/crosswalk.csv`: eight CHAI elements mapped first-pass to RUAIH, URAC, NIST AI RMF, ISO/IEC 42001, Texas SB 1188/TRAIGA, HIPAA NPRM. All rows `verified = no`.
- Placeholders for readiness-assessment, vendor-assessment, policy-templates, evidence-map
