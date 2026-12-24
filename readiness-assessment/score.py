#!/usr/bin/env python3
"""Score a RUAIH readiness self-assessment.

Reads questionnaire.csv (one question per certification element of
performance) and a responses CSV, and writes a Markdown gap report.

    python3 score.py responses.csv --org "Hospital name" --out report.md

Standard library only. Rules, in the order they are applied:

  blank answer            -> not answered (counted as a gap)
  no                      -> not met
  partial                 -> partial
  na without a note       -> not answered
  na with a note          -> n/a, listed for the reviewer to challenge
  yes without evidence    -> partial (claimed, not evidenced)
  yes, question has a period, evidence date missing or unreadable
                          -> partial
  yes, evidence older than the period
                          -> partial (evidence is stale)
  yes otherwise           -> met

The report gives counts, never a percentage: a count of answers is not a
prediction of a certification decision.
"""
import argparse
import csv
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANSWERS = {"yes", "partial", "no", "na", ""}
STATUSES = ["met", "partial", "not met", "not answered", "n/a"]


class InputError(Exception):
    pass


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def months_before(d, months):
    """The date `months` calendar months before `d`, clamped to month length."""
    y, m = divmod(d.year * 12 + d.month - 1 - months, 12)
    m += 1
    leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    last = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return date(y, m, min(d.day, last))


def parse_date(text):
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        return None


def judge(question, response, as_of):
    """Return (status, reason) for one question."""
    answer = (response.get("answer") or "").strip().lower()
    evidence = (response.get("evidence_ref") or "").strip()
    note = (response.get("note") or "").strip()
    if answer not in ANSWERS:
        raise InputError(
            f"{question['q_id']}: answer '{answer}' is not one of yes, partial, no, na or blank"
        )
    if answer == "":
        return "not answered", "no answer given"
    if answer == "no":
        return "not met", note or "answered no"
    if answer == "partial":
        return "partial", note or "answered partial"
    if answer == "na":
        if not note:
            return "not answered", "n/a claimed without a reason"
        return "n/a", note
    if not evidence:
        return "partial", "answered yes, but no evidence is referenced"
    period = (question.get("period_months") or "").strip()
    if period:
        raw = (response.get("evidence_date") or "").strip()
        when = parse_date(raw)
        if when is None:
            return "partial", (
                f"answered yes, but the evidence has no readable date "
                f"(YYYY-MM-DD) and this element has a {period}-month period"
            )
        if when > as_of:
            return "partial", f"evidence is dated {when}, after the assessment date"
        if when < months_before(as_of, int(period)):
            return "partial", f"evidence dated {when} is older than {period} months"
    return "met", evidence


def score(questions, responses, as_of):
    by_id = {}
    known = {q["q_id"] for q in questions}
    for r in responses:
        qid = (r.get("q_id") or "").strip()
        if not qid:
            continue
        if qid not in known:
            raise InputError(f"responses contain an unknown q_id: {qid}")
        if qid in by_id:
            raise InputError(f"responses contain {qid} more than once")
        by_id[qid] = r
    results = []
    for q in questions:
        status, reason = judge(q, by_id.get(q["q_id"], {}), as_of)
        results.append({"question": q, "status": status, "reason": reason})
    return results


def report(results, org, as_of):
    standards = []
    for r in results:
        std = r["question"]["standard"]
        if std not in [s["standard"] for s in standards]:
            standards.append({
                "standard": std,
                "topic": r["question"]["standard_topic"],
                "counts": {s: 0 for s in STATUSES},
                "total": 0,
            })
        entry = next(s for s in standards if s["standard"] == std)
        entry["counts"][r["status"]] += 1
        entry["total"] += 1

    totals = {s: sum(e["counts"][s] for e in standards) for s in STATUSES}
    closed = [e for e in standards if e["counts"]["met"] + e["counts"]["n/a"] == e["total"]]
    gaps = [r for r in results if r["status"] in ("partial", "not met", "not answered")]
    na = [r for r in results if r["status"] == "n/a"]

    out = []
    out.append(f"# RUAIH readiness self-assessment: {org}")
    out.append("")
    out.append(f"Assessed as of {as_of}. {len(results)} elements of performance across "
               f"{len(standards)} standards.")
    out.append("")
    out.append("This is a self-assessment against the author's paraphrase of the certification "
               "manual's final draft (2026-05-29). It shows where evidence is missing. It does not "
               "predict a certification decision, and it is not endorsed by Joint Commission or CHAI.")
    out.append("")
    out.append("## Summary")
    out.append("")
    out.append("| Standard | Topic | EPs | Met | Partial | Not met | Not answered | N/A |")
    out.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for e in standards:
        c = e["counts"]
        out.append(f"| {e['standard']} | {e['topic']} | {e['total']} | {c['met']} | {c['partial']} "
                   f"| {c['not met']} | {c['not answered']} | {c['n/a']} |")
    out.append(f"| **All** | | **{len(results)}** | **{totals['met']}** | **{totals['partial']}** "
               f"| **{totals['not met']}** | **{totals['not answered']}** | **{totals['n/a']}** |")
    out.append("")
    out.append(f"Standards with every element met or justified as n/a: {len(closed)} of {len(standards)}.")
    out.append("")

    out.append("## Where to start")
    out.append("")
    if not gaps:
        out.append("No open elements. Have someone outside the team sample the evidence before relying on this.")
    else:
        open_by_std = [(e["total"] - e["counts"]["met"] - e["counts"]["n/a"], e) for e in standards]
        worst = max(n for n, _ in open_by_std)
        first = [e for n, e in open_by_std if n == worst]
        names = "; ".join(f"{e['standard']} ({e['topic']})" for e in first)
        out.append(f"Most open elements ({worst}): {names}. An unanswered element counts as open: "
                   "a missing answer is a gap, never a pass.")
    out.append("")

    out.append("## Open elements")
    out.append("")
    if not gaps:
        out.append("None.")
    for r in gaps:
        q = r["question"]
        out.append(f"### {q['standard']} {q['ep']} ({q['q_id']}): {r['status']}")
        out.append("")
        out.append(f"- Question: {q['question']}")
        out.append(f"- Why it is open: {r['reason']}")
        out.append(f"- Evidence to show: {q['evidence_to_show']}")
        controls = q.get("chai_controls") or "none (this element has no CHAI baseline control)"
        out.append(f"- CHAI controls in the crosswalk: {controls}")
        out.append("")

    if na:
        out.append("## Marked n/a")
        out.append("")
        out.append("A reviewer may not accept these. Each needs its reason on file.")
        out.append("")
        for r in na:
            q = r["question"]
            out.append(f"- {q['standard']} {q['ep']} ({q['q_id']}): {r['reason']}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description="Score a RUAIH readiness self-assessment.")
    p.add_argument("responses", help="CSV filled in from responses-template.csv")
    p.add_argument("--questionnaire", default=str(HERE / "questionnaire.csv"))
    p.add_argument("--org", default="[organization]")
    p.add_argument("--as-of", default=None, help="assessment date, YYYY-MM-DD (default: today)")
    p.add_argument("--out", default=None, help="write the report here instead of printing it")
    args = p.parse_args(argv)

    as_of = date.today()
    if args.as_of:
        as_of = parse_date(args.as_of)
        if as_of is None:
            print(f"error: --as-of '{args.as_of}' is not a date in YYYY-MM-DD form", file=sys.stderr)
            return 2
    try:
        results = score(read_csv(args.questionnaire), read_csv(args.responses), as_of)
    except (InputError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    text = report(results, args.org, as_of)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
