# Artificial Intelligence Policy (template)

Draft template. Text in [square brackets] is a placeholder. The line under each heading names what the section supports and is for your working copy; delete those lines before publishing. Have counsel review before approval.

| | |
| --- | --- |
| Policy owner | [name and title] |
| Accountable executive for AI | [name and title] |
| Approved by | [governing body or executive leaders], [date] |
| Effective | [date] |
| Next review due | [date, no more than 12 months after approval] |
| Version | [x.y] |

## 1. Purpose

*Supports: RUAIH.03.01.01 EP1; CHAI 1.1.*

[Organization] uses artificial intelligence to support patient care and operations. This policy sets the rules for choosing, deploying, using and retiring AI so that it is safe for patients, fair across the groups we serve, lawful, and answerable to a named person.

## 2. What counts as AI, and what this policy covers

*Supports: RUAIH.03.01.01 EP1; CHAI 1.2.*

For this policy, AI means [the organization's definition: for example, software that produces predictions, recommendations, content or decisions from data using machine learning or similar techniques].

The policy applies to every AI tool used in or on behalf of [organization], including:

- tools we build;
- tools we buy;
- AI functions embedded in platforms we already license, such as the electronic health record;
- AI features a vendor switches on by default or adds in an update;
- AI tools used by staff that the organization did not purchase.

A tool needs governance under this policy when [criteria, in proportion to risk: for example, it influences a clinical decision, touches protected health information, communicates with patients, or affects access to care or payment]. Tools below that line are recorded in the inventory and need no further review unless their use changes.

## 3. Principles

*Supports: RUAIH.03.01.01 EP1; CHAI 4.1.2.*

[Organization] holds every governed AI tool to these principles. Each one has a test in the procedures under this policy.

1. **Safe.** The tool does not go live until its errors, and who bears the cost of each kind of error, are understood and accepted by a named person.
2. **Fair.** Performance is checked by patient group where data allows. Missing group data is recorded as an open risk; it is never read as evidence of equal outcomes.
3. **Overseen.** Where a human is meant to review the tool's output, that person has a named role, a workload that allows real review, and the authority to overrule it.
4. **Transparent.** Patients are told when AI is used in their care, as section 11 requires.
5. **Private and secure.** Patient data used by AI is protected as the law and our security standards require.
6. **Accountable.** Every governed tool has a system owner. Decisions to deploy are signed by people, never by the tool or its vendor.

## 4. Governance

*Supports: RUAIH.01.01.01 EP1–EP3; CHAI 2.1, 2.2.*

- The accountable executive for AI is [title]. They answer to [governing body] for this policy.
- The AI governance committee is chaired by [title] and includes [clinical, nursing, IT, cybersecurity, privacy, legal, ethics, quality and patient safety, operations]. Its charter is [reference].
- The committee owns the intake, procurement, implementation and lifecycle procedures under this policy.
- The accountable executive secures the resources governed AI needs, in proportion to risk: data, tooling, documentation, validation and monitoring capacity, compute, and training.
- The committee reports to [governing body] at least once a year on governed use cases, their outcomes, risks and adverse events.

## 5. Permitted and prohibited uses

*Supports: RUAIH.03.01.01 EP2; CHAI 1.2.*

Permitted: use of a governed AI tool for the intended use recorded in the inventory, by the roles trained for it.

Prohibited:

- using a governed tool outside its recorded intended use, population or setting;
- entering protected health information into any AI tool that is not approved for it;
- letting an AI tool make a final clinical decision where this policy or the law requires a practitioner's judgment;
- [organization-specific prohibitions];
- any use prohibited by state or federal law. [For Texas, have counsel list the prohibited uses under Business & Commerce Code chapter 552.]

## 6. Intake and risk categorization

*Supports: RUAIH.04.01.01 EP1, EP2, EP4, EP5; RUAIH.06.01.01 EP1; CHAI 2.3, 3.6, 4.2.1, 4.2.2.*

- No AI tool is deployed, and no embedded AI feature is switched on, without an intake record ([intake form reference]).
- At intake the organization obtains from the developer or vendor the tool's validation evidence, intended use, bias evaluation and known risks ([vendor assessment reference]).
- Every tool is assigned a risk category before deployment, across patient safety, financial, legal and operational domains. The category sets how much validation, monitoring and training the tool needs, and whether it needs a pilot first.
- Categories are recorded, retained for [period], and reviewed [at least annually and on any material change].
- Every governed tool is entered in the AI inventory with its owner, intended use, risk category, version and review status.

## 7. Validation before deployment

*Supports: RUAIH.04.01.01 EP3; RUAIH.05.01.01 EP1, EP3; CHAI 3.7, 4.1.3, 4.2.3.*

- Validation is proportionate to the tool's risk, intended use and how much control the organization has over it.
- A vendor's evidence is reviewed and then checked locally. A vendor's claim alone is not validation.
- Higher-risk tools receive a documented risk assessment [and an impact assessment, reference] before go-live.
- Every identified risk and bias has a mitigation with an owner, a measure and a trigger value.

## 8. Monitoring

*Supports: RUAIH.05.01.01 EP2; RUAIH.06.01.01 EP2; CHAI 4.1.4, 4.1.5, 4.3.4.*

- Each governed tool has a monitoring plan covering safety, performance and bias, in proportion to its risk.
- Bias is monitored on a timeframe of [organization-defined timeframe by risk category].
- A tool is reassessed on a new model version, a new population, a new purpose, a breach of a monitored measure, or a pattern of incidents or complaints.

## 9. Data protection and security

*Supports: RUAIH.02.01.01 EP1–EP4; RUAIH.04.01.01 EP6, EP7; CHAI 3.1, 3.2, 3.4, 4.3.2, 4.3.3.*

- Patient data used in AI is protected under the HIPAA Privacy, Security and Breach Notification Rules and applicable state law. This policy does not replace [privacy policy] or [security policy]; where they conflict, [rule for resolving the conflict].
- AI security controls are benchmarked against [recognized framework].
- A business associate agreement is in place before a vendor's AI tool receives protected health information. A data use agreement or equivalent covers other data.
- AI tools are included in security assessments and vulnerability scans every [organization-defined timeframe], and receive AI-specific security evaluation in proportion to risk.

## 10. Safety events

*Supports: RUAIH.07.01.01 EP1–EP4; CHAI 2.4, 4.5.4, 4.5.6.*

- Safety events involving AI, including near misses, degraded performance after an update and biased outputs, are reported through [safety reporting system].
- Staff who report in good faith are protected from retaliation ([non-retaliation policy reference]).
- Events are investigated, and outcomes are communicated to leaders, staff and patients as appropriate.

## 11. Telling patients

*Supports: RUAIH.09.01.01 EP1, EP2; CHAI 4.5.2, 4.5.3.*

- Patients are told when AI is used in their care and how their data is used, following [disclosure procedure reference].
- Consent is required when [conditions]. Opt-out is [available for / not available for] [tools], and requests are handled under [opt-out procedure].
- The Notice of Privacy Practices describes the use and disclosure of protected health information by AI-enabled systems.

## 12. Training

*Supports: RUAIH.08.01.01 EP1, EP2; CHAI 3.9, 3.10, 4.5.1.*

- Staff receive training suited to their role: this policy, AI literacy, and tool-specific training for those who use a tool directly.
- Training is completed before first use, and again at least every two years or when a tool changes significantly. Completion is recorded.

## 13. Review and approval of this policy

*Supports: RUAIH.03.01.01 EP3–EP6; CHAI 1.1, 1.3.*

- The policy owner named above is responsible for changes to this policy.
- Before approval the policy is reviewed by legal, ethics, IT, cybersecurity, operational and clinical leaders, and checked for conflict with existing cybersecurity, privacy and data governance policies. Both records are kept.
- The policy is approved by [governing body or executive leaders], published at [location], and reviewed at least annually.

### Review record

| Function | Reviewer | Date | Comments resolved |
| --- | --- | --- | --- |
| Legal | | | |
| Ethics | | | |
| IT | | | |
| Cybersecurity | | | |
| Operations | | | |
| Clinical | | | |

### Alignment check

| Existing policy | Conflict found? | Resolution |
| --- | --- | --- |
| [Cybersecurity policy] | | |
| [Privacy policy] | | |
| [Data governance policy] | | |

### Approval

| Approved by | Capacity | Date | Signature |
| --- | --- | --- | --- |
| | | | |
