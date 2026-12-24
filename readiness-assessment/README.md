# readiness-assessment

A self-assessment against the Joint Commission / CHAI RUAIH certification standards: 33 questions, one for each element of performance (EP) in the certification manual, and a scorer that turns the answers into a gap report.

Status: **draft**. The questions are the author's paraphrase of the manual's final draft dated May 29, 2026 (S3 in `../SOURCES.md`). Read each EP in the manual itself before relying on a question; the manual's wording governs. This has not yet been used in a real assessment. It is not endorsed by Joint Commission or CHAI, and a clean report here does not predict a certification decision.

## Files

| File | What it is |
| --- | --- |
| `questionnaire.csv` | 33 questions, each with its standard and EP, the evidence that answers it, and the CHAI controls the crosswalk maps to it |
| `responses-template.csv` | The file to fill in: one row per question |
| `score.py` | Reads the two files and writes a Markdown gap report. Python 3.8 or later, standard library only |
| `test_score.py` | Tests for the scoring rules |
| `example/` | A filled-in file for an invented hospital and the report it produces. Synthetic data; it describes no real organization |

## How to run it

1. Copy `responses-template.csv` and fill it in. One person per standard is faster than one person for everything: send each owner their rows.
2. For each question set `answer` to `yes`, `partial`, `no` or `na`. Put the document that proves it in `evidence_ref`, and its date in `evidence_date` as `YYYY-MM-DD`.
3. Run the scorer:

   ```
   python3 score.py my-responses.csv --org "Hospital name" --out report.md
   ```

4. Take the open elements in the report to `../evidence-map/` to see which artifact closes each one, who usually owns it and how often it is refreshed.

## Scoring rules

The scorer is strict on purpose. A reviewer asks to see the document, so a "yes" with nothing behind it is not a yes.

| What was entered | Counted as |
| --- | --- |
| Nothing | Not answered. A missing answer is a gap, never a pass |
| `no` | Not met |
| `partial` | Partial |
| `na` with no reason in `note` | Not answered |
| `na` with a reason | N/A, listed separately so a reviewer can challenge it |
| `yes` with no `evidence_ref` | Partial: claimed, not evidenced |
| `yes` on a question with a period, with no readable `evidence_date` | Partial |
| `yes` with evidence older than the period | Partial: the evidence is stale |
| `yes` otherwise | Met |

The report gives counts per standard and lists every open element with the reason it is open. It gives no percentage and no overall grade. Thirty of 33 is not "91% ready": an organization can fail on one standard.

## Periods

Nine questions carry a `period_months` value, and the scorer checks the evidence date against it. `period_basis` says where the number comes from:

- `S3`: the manual states the period. The governing body is informed at least annually (RUAIH.01.01.01 EP3), policies are reviewed at least annually (RUAIH.03.01.01 EP6), and training recurs at least every two years (RUAIH.08.01.01 EP2).
- `author`: the manual leaves the timeframe to the organization or states none, and 12 months is the author's default. Replace it with your own defined timeframe by editing the column.

Questions with no period accept evidence of any age, because the artifact stands until it changes (an executed agreement, an approval record).

## Limits

- Four EPs have no CHAI baseline control behind them (RUAIH.03.01.01 EP3 and EP4, RUAIH.04.01.01 EP4, RUAIH.05.01.01 EP3). Their `chai_controls` cell is empty. See `../crosswalk/README.md`.
- `chai_controls_nearest` lists the three CHAI controls that have no EP of their own and are mapped to the nearest one.
- One question per EP is coarse. Several EPs bundle more than one requirement; answer `partial` when only part is in place and say which part in `note`.
- The certification participation requirements and the review process guide in the manual are not covered here.
