# evidence-map

Which artifact proves each control, who usually owns it, and how often it has to be refreshed.

Status: **author** proposal (see `../SOURCES.md` for status values). The artifacts come from the `evidence_artifact` column of `../crosswalk/crosswalk.csv`. Owner roles and most cadences are the author's suggestions for a US hospital with no dedicated AI risk staff; change them to match your organization. Not yet tested in a real assessment.

## The file

`evidence-map.csv` has 69 rows, one for each artifact named in the crosswalk, across all 40 CHAI baseline controls.

| Column | Content |
| --- | --- |
| `artifact_id` | E01–E69, stable within a release |
| `chai_control_id` | The CHAI control the artifact supports (S1) |
| `artifact` | The document or record |
| `ruaih_eps_via_control` | The RUAIH certification EPs the crosswalk maps to that control (S3). The mapping is at control level: one artifact may not prove every EP listed, so check it against the EP's text |
| `suggested_owner_role` | The role that usually holds the artifact. A suggestion |
| `cadence` | How often it is produced or reviewed |
| `cadence_basis` | `S3` where the certification manual states the period or leaves it to an organization-defined timeframe; `author` where the cadence is the author's suggestion |
| `kit_template` | A file in this kit that produces a first draft of the artifact, where one exists |

## How to use it

1. Run `../readiness-assessment/` and take its list of open elements.
2. For each open EP, filter this file on `ruaih_eps_via_control` to find the artifacts behind it.
3. Assign each artifact to a named person, not only a role, and record the date it is next due.
4. Where `kit_template` is filled, start from that file.

Artifacts with a `per solution` owner exist once for every AI tool in the inventory. Eleven tools means eleven intended-use statements.

## Limits

- Four certification EPs have no CHAI control and so no row here: policy review by six functions (RUAIH.03.01.01 EP3), alignment with existing policies (RUAIH.03.01.01 EP4), the pilot decision (RUAIH.04.01.01 EP4) and mitigation strategies (RUAIH.05.01.01 EP3). The readiness questionnaire names the evidence for each.
- Owner roles assume a hospital. A vendor or a small practice will collapse several roles into one person.
- A cadence marked `author` is a starting point, not a requirement of any instrument.
