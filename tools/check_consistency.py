#!/usr/bin/env python3
"""Check that the kit's files agree with each other.

    python3 tools/check_consistency.py

Exits 0 when every check passes, 1 otherwise. Standard library only.
It checks identifiers and cross-references. It cannot check whether a
mapping is right; that is what crosswalk/verification.csv records.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def read(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(ok, message):
    if not ok:
        errors.append(message)


def parse_eps(cell):
    out, std = [], None
    for m in re.finditer(r"(RUAIH\.\d\d\.\d\d\.\d\d)|\b(EP\d+)\b", cell):
        if m.group(1):
            std = m.group(1)
        elif std:
            out.append((std, m.group(2)))
    return out


def split(cell):
    return [x.strip() for x in cell.split(";") if x.strip()]


crosswalk = read("crosswalk/crosswalk.csv")
controls = {r["control_id"] for r in read("sources/chai-baseline-controls.csv")}
eps = {(r["standard"], r["ep"]) for r in read("sources/ruaih-certification-standards.csv")}
sources = set(re.findall(r"^\| (S\d+) \|", (ROOT / "SOURCES.md").read_text(encoding="utf-8"), re.M))

# Crosswalk against its sources
check(len(crosswalk) == 40, f"crosswalk has {len(crosswalk)} rows, expected 40")
check({r["chai_control_id"] for r in crosswalk} == controls,
      "crosswalk control IDs differ from sources/chai-baseline-controls.csv")
direct, nearest = {}, {}
for r in crosswalk:
    cell = r["ruaih_certification"]
    target = nearest if "nearest" in cell.lower() else direct
    for key in parse_eps(cell):
        check(key in eps, f"crosswalk {r['chai_control_id']}: {key[0]} {key[1]} is not in the standards file")
        target.setdefault(key, []).append(r["chai_control_id"])

# Readiness questionnaire: one question per EP, control lists match the crosswalk
questions = read("readiness-assessment/questionnaire.csv")
check(len(questions) == len(eps) == 33, f"{len(questions)} questions for {len(eps)} EPs, expected 33 and 33")
check({(q["standard"], q["ep"]) for q in questions} == eps, "questionnaire EPs differ from the standards file")
check(len({q["q_id"] for q in questions}) == len(questions), "questionnaire q_ids are not unique")
for q in questions:
    key = (q["standard"], q["ep"])
    check(split(q["chai_controls"]) == direct.get(key, []),
          f"{q['q_id']}: chai_controls does not match the crosswalk for {key[0]} {key[1]}")
    check(split(q["chai_controls_nearest"]) == nearest.get(key, []),
          f"{q['q_id']}: chai_controls_nearest does not match the crosswalk")
    check(q["question"].strip() and q["evidence_to_show"].strip(), f"{q['q_id']}: empty question or evidence")
    check(q["period_months"] == "" or q["period_months"].isdigit(), f"{q['q_id']}: period_months is not a number")
    check((q["period_months"] == "") == (q["period_basis"] == ""), f"{q['q_id']}: period and basis must both be set or both be empty")
    check(q["period_basis"] in ("", "author") or q["period_basis"] in sources, f"{q['q_id']}: unknown period_basis")
    check(q["source"] in sources, f"{q['q_id']}: unknown source {q['source']}")
template = read("readiness-assessment/responses-template.csv")
check([t["q_id"] for t in template] == [q["q_id"] for q in questions],
      "responses-template.csv q_ids differ from the questionnaire")
example = read("readiness-assessment/example/responses-synthetic.csv")
check({t["q_id"] for t in example} == {q["q_id"] for q in questions},
      "example responses q_ids differ from the questionnaire")

# Evidence map: every artifact in the crosswalk, and nothing else
emap = read("evidence-map/evidence-map.csv")
want = [(r["chai_control_id"], a.strip().lower())
        for r in crosswalk for a in r["evidence_artifact"].split(";") if a.strip()]
have = [(r["chai_control_id"], r["artifact"].strip().lower()) for r in emap]
check(sorted(want) == sorted(have), "evidence-map artifacts differ from the crosswalk's evidence_artifact column")
check(len({r["artifact_id"] for r in emap}) == len(emap), "evidence-map artifact_ids are not unique")
for r in emap:
    for key in parse_eps(r["ruaih_eps_via_control"]):
        check(key in eps, f"{r['artifact_id']}: {key[0]} {key[1]} is not in the standards file")
    check(r["cadence_basis"] == "author" or r["cadence_basis"] in sources, f"{r['artifact_id']}: unknown cadence_basis")
    check(r["suggested_owner_role"].strip() and r["cadence"].strip(), f"{r['artifact_id']}: empty owner or cadence")
    if r["kit_template"]:
        check((ROOT / r["kit_template"]).exists(), f"{r['artifact_id']}: kit_template {r['kit_template']} does not exist")

# Vendor questionnaire: every control, EP and source it cites exists
vendor = read("vendor-assessment/vendor-questionnaire.csv")
check(len({v["q_id"] for v in vendor}) == len(vendor), "vendor q_ids are not unique")
for v in vendor:
    for c in split(v["chai_controls"]):
        check(c in controls, f"{v['q_id']}: unknown CHAI control {c}")
    cited = parse_eps(v["ruaih_eps"])
    check(cited, f"{v['q_id']}: no RUAIH EP cited")
    for key in cited:
        check(key in eps, f"{v['q_id']}: {key[0]} {key[1]} is not in the standards file")
    for s in split(v["basis"]):
        check(s == "author" or s in sources, f"{v['q_id']}: unknown basis {s}")
vtemplate = read("vendor-assessment/vendor-response-template.csv")
check([t["q_id"] for t in vtemplate] == [v["q_id"] for v in vendor],
      "vendor-response-template.csv q_ids differ from the questionnaire")

# Markdown: every S-number, EP, V-number and relative link points at something real
vendor_ids = {v["q_id"] for v in vendor}
names = {f.name for f in ROOT.rglob("*") if f.is_file() and ".git" not in f.parts}
for md in sorted(ROOT.rglob("*.md")):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    rel = md.relative_to(ROOT)
    for s in set(re.findall(r"\bS\d{1,2}\b", text)):
        check(s in sources, f"{rel}: cites {s}, which is not in SOURCES.md")
    for std, ep_list in re.findall(r"(RUAIH\.\d\d\.\d\d\.\d\d) ((?:EP\d+)(?:(?:, |–| and |; )EP\d+)*)", text):
        nums = [int(n) for n in re.findall(r"EP(\d+)", ep_list)]
        if "–" in ep_list and len(nums) == 2:
            nums = list(range(nums[0], nums[1] + 1))
        for n in nums:
            check((std, f"EP{n}") in eps, f"{rel}: {std} EP{n} is not in the standards file")
    if rel.parts[0] in ("vendor-assessment", "policy-templates"):
        for v in set(re.findall(r"\bV\d\d\b", text)):
            check(v in vendor_ids, f"{rel}: refers to {v}, which is not in the vendor questionnaire")
    for target in re.findall(r"`((?:\.\./)?[\w./-]+/[\w./-]*|[\w-]+\.(?:md|csv|py))`", text):
        if "/" in target:
            found = (md.parent / target).exists() or (ROOT / target).exists()
        else:
            found = target in names
        check(found, f"{rel}: refers to `{target}`, which does not exist")

if errors:
    print(f"{len(errors)} problem(s):")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"OK: 40 controls, {len(eps)} EPs, {len(questions)} readiness questions, "
      f"{len(emap)} evidence artifacts, {len(vendor)} vendor questions, {len(sources)} sources.")
