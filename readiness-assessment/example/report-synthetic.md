# RUAIH readiness self-assessment: Example Community Hospital (synthetic data)

Assessed as of 2026-12-24. 33 elements of performance across 9 standards.

This is a self-assessment against the author's paraphrase of the certification manual's final draft (2026-05-29). It shows where evidence is missing. It does not predict a certification decision, and it is not endorsed by Joint Commission or CHAI.

## Summary

| Standard | Topic | EPs | Met | Partial | Not met | Not answered | N/A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RUAIH.01.01.01 | Governance structure for health AI | 3 | 1 | 2 | 0 | 0 | 0 |
| RUAIH.02.01.01 | Protection of data used in AI | 4 | 2 | 1 | 0 | 0 | 1 |
| RUAIH.03.01.01 | Organization-wide health AI policies | 6 | 3 | 1 | 1 | 1 | 0 |
| RUAIH.04.01.01 | Resources to develop, deploy and manage AI securely | 7 | 2 | 3 | 2 | 0 | 0 |
| RUAIH.05.01.01 | Process to identify and address risks and biases | 3 | 0 | 1 | 1 | 1 | 0 |
| RUAIH.06.01.01 | Monitoring and evaluation of safe and effective performance | 2 | 1 | 1 | 0 | 0 | 0 |
| RUAIH.07.01.01 | Internal and external reporting of AI safety-related events | 4 | 3 | 1 | 0 | 0 | 0 |
| RUAIH.08.01.01 | Staff education and training | 2 | 0 | 2 | 0 | 0 | 0 |
| RUAIH.09.01.01 | Transparency and patient information | 2 | 0 | 2 | 0 | 0 | 0 |
| **All** | | **33** | **12** | **14** | **4** | **2** | **1** |

Standards with every element met or justified as n/a: 0 of 9.

## Where to start

Most open elements (5): RUAIH.04.01.01 (Resources to develop, deploy and manage AI securely). An unanswered element counts as open: a missing answer is a gap, never a pass.

## Open elements

### RUAIH.01.01.01 EP2 (Q02): partial

- Question: Has leadership resourced health AI in proportion to risk: data, tooling, documentation, validation and monitoring capacity, compute, and training?
- Why it is open: No monitoring tooling funded yet
- Evidence to show: Resource plan or budget tied to the risk tiers in the AI inventory; validation environment description; staffing assignments
- CHAI controls in the crosswalk: 3.7; 3.8

### RUAIH.01.01.01 EP3 (Q03): partial

- Question: Has the governing body been informed within the last 12 months of the governed use cases, their outcomes, risks and adverse events?
- Why it is open: evidence dated 2025-10-14 is older than 12 months
- Evidence to show: Governing-body report or minutes dated within the last 12 months
- CHAI controls in the crosswalk: 2.4; 4.1.5

### RUAIH.02.01.01 EP2 (Q05): partial

- Question: Is the security infrastructure for AI tailored to the tools in use and benchmarked against a recognized framework (for example NIST CSF, HITRUST, SOC 2 or CISA's AI guidance)?
- Why it is open: AI tools not yet in scope of the assessment
- Evidence to show: Security architecture document covering the AI tools; mapping or assessment against the chosen framework. Certification to the framework is not required
- CHAI controls in the crosswalk: 3.1

### RUAIH.03.01.01 EP1 (Q08): partial

- Question: Do the policies define the organization's responsible-AI principles and the criteria for which tools need governance, including vendor and platform-embedded AI and features switched on by default, in proportion to risk?
- Why it is open: Embedded EHR features not inventoried
- Evidence to show: AI policy sections on principles and scope; governance criteria; record showing embedded and default-on features were inventoried
- CHAI controls in the crosswalk: 1.2; 4.1.2

### RUAIH.03.01.01 EP3 (Q10): not met

- Question: Were the policies reviewed by legal, ethics, IT, cybersecurity, operational and clinical leaders?
- Why it is open: Ethics and cybersecurity did not review
- Evidence to show: Review record naming the reviewer for each of the six functions, with dates
- CHAI controls in the crosswalk: none (this element has no CHAI baseline control)

### RUAIH.03.01.01 EP4 (Q11): not answered

- Question: Do the AI policies align with, and not conflict with, the existing cybersecurity, privacy and data governance policies?
- Why it is open: no answer given
- Evidence to show: Alignment check or cross-reference table; record of any conflicts found and how they were resolved
- CHAI controls in the crosswalk: none (this element has no CHAI baseline control)

### RUAIH.04.01.01 EP1 (Q14): partial

- Question: Is every AI tool risk-categorized before deployment across patient safety, financial, legal and operational domains, and does the category set the scope of validation and monitoring?
- Why it is open: 5 tools deployed before the procedure existed
- Evidence to show: Risk categorization record for each tool in the inventory; procedure showing how the category sets validation and monitoring scope
- CHAI controls in the crosswalk: 4.2.1

### RUAIH.04.01.01 EP2 (Q15): partial

- Question: Are risk categorizations recorded, retained, reviewed and updated?
- Why it is open: answered yes, but the evidence has no readable date (YYYY-MM-DD) and this element has a 12-month period
- Evidence to show: Categorization procedure; retention record; last review date for each tool
- CHAI controls in the crosswalk: 4.2.2; 4.2.4

### RUAIH.04.01.01 EP3 (Q16): partial

- Question: Is pre-deployment validation and testing proportionate to risk, intended use and degree of control, and does it include baseline responsible-AI tests, review of the vendor's evidence and local verification?
- Why it is open: No local verification done
- Evidence to show: Validation report per tool; baseline test suite; the vendor evidence reviewed; local verification results
- CHAI controls in the crosswalk: 3.7; 4.1.3; 4.2.3

### RUAIH.04.01.01 EP4 (Q17): not met

- Question: Do risk categorization and testing decide which tools need a pilot before broader deployment?
- Why it is open: No pilot criteria defined
- Evidence to show: Pilot decision recorded for each tool, with the reason
- CHAI controls in the crosswalk: none (this element has no CHAI baseline control)

### RUAIH.04.01.01 EP7 (Q20): not met

- Question: Are AI-specific cybersecurity evaluations done on a risk basis (penetration testing, adversarial robustness, API security, encryption, model theft protection), with compensating controls or vendor evidence where direct testing is not feasible?
- Why it is open: No AI-specific testing or vendor evidence on file
- Evidence to show: AI security test plan; results; compensating-control or vendor-evidence record for each tool not tested directly
- CHAI controls in the crosswalk: 3.1; 3.4

### RUAIH.05.01.01 EP1 (Q21): partial

- Question: Is there a process to determine the risks, biases and limitations of governed tools and their data, and does it obtain known risks and limitations from vendors?
- Why it is open: answered partial
- Evidence to show: Risk assessment report for each higher-risk tool; vendor limitation disclosures; impact assessment where one is used
- CHAI controls in the crosswalk: 4.2.3; 4.4.1

### RUAIH.05.01.01 EP2 (Q22): not met

- Question: Is bias identified and monitored on a risk basis and on timeframes the organization sets: representative training data, bias assessment during development, requirements for ongoing detection, and regular monitoring and audit?
- Why it is open: No results by patient group
- Evidence to show: Data quality and bias evaluation reports with a named owner; monitoring schedule; latest results by patient group
- CHAI controls in the crosswalk: 4.3.4

### RUAIH.05.01.01 EP3 (Q23): not answered

- Question: Is a mitigation strategy defined for each identified risk and bias?
- Why it is open: no answer given
- Evidence to show: Risk register giving a mitigation, owner, measure and trigger value for each identified risk
- CHAI controls in the crosswalk: none (this element has no CHAI baseline control)

### RUAIH.06.01.01 EP2 (Q25): partial

- Question: Are safety, performance and responsible use monitored across each tool's lifecycle, in proportion to risk and context?
- Why it is open: evidence dated 2025-08-01 is older than 12 months
- Evidence to show: Monitoring plan per tool; performance reports; anomaly alert records; review sign-offs
- CHAI controls in the crosswalk: 4.1.4; 4.1.5

### RUAIH.07.01.01 EP4 (Q29): partial

- Question: Are investigation outcomes communicated to leaders, staff and patients as appropriate?
- Why it is open: No process for telling patients
- Evidence to show: Communication records; legal review record for incident communications
- CHAI controls in the crosswalk: 2.4; 4.5.4; 4.5.5

### RUAIH.08.01.01 EP1 (Q30): partial

- Question: Is training role-based: policies, AI literacy and change management for staff, and tool-specific training for the people who use each tool directly?
- Why it is open: No tool-specific training
- Evidence to show: Competency framework; training content by role and by tool; the training decision made for each tool
- CHAI controls in the crosswalk: 2.1; 3.9; 3.10; 4.5.1

### RUAIH.08.01.01 EP2 (Q31): partial

- Question: Is training given initially and then at least every two years or on significant change, and is it documented?
- Why it is open: answered yes, but the evidence has no readable date (YYYY-MM-DD) and this element has a 24-month period
- Evidence to show: Completion records with dates inside the last 24 months; record of retraining after a significant change
- CHAI controls in the crosswalk: 3.10; 4.5.1

### RUAIH.09.01.01 EP1 (Q32): partial

- Question: Do the policies support telling patients when AI is used in their care and how their data is used, say when consent is required and whether opt-out exists, and set a process for handling opt-outs?
- Why it is open: No opt-out procedure
- Evidence to show: Patient transparency policy; disclosure script; consent form where one is used; disclosure log; opt-out procedure
- CHAI controls in the crosswalk: 4.1.6; 4.5.3

### RUAIH.09.01.01 EP2 (Q33): partial

- Question: Has the Notice of Privacy Practices been updated to describe the use or disclosure of PHI by AI-enabled systems?
- Why it is open: answered yes, but no evidence is referenced
- Evidence to show: Current Notice of Privacy Practices with the AI language; revision date
- CHAI controls in the crosswalk: 4.5.2

## Marked n/a

A reviewer may not accept these. Each needs its reason on file.

- RUAIH.02.01.01 EP4 (Q07): No AI tool uses data outside HIPAA; confirmed against the inventory 2026-11-02
