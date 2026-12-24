"""Tests for score.py. Run from this folder: python3 -m unittest -v"""
import unittest
from datetime import date

import score

AS_OF = date(2026, 12, 24)


def q(period=""):
    return {"q_id": "Q01", "standard": "RUAIH.01.01.01", "standard_topic": "t", "ep": "EP1",
            "question": "?", "evidence_to_show": "e", "period_months": period, "chai_controls": ""}


def r(answer="", evidence="", when="", note=""):
    return {"q_id": "Q01", "answer": answer, "evidence_ref": evidence,
            "evidence_date": when, "note": note}


class Judge(unittest.TestCase):
    def status(self, question, response):
        return score.judge(question, response, AS_OF)[0]

    def test_blank_is_a_gap(self):
        self.assertEqual(self.status(q(), r()), "not answered")
        self.assertEqual(self.status(q(), {}), "not answered")

    def test_no_and_partial(self):
        self.assertEqual(self.status(q(), r("no")), "not met")
        self.assertEqual(self.status(q(), r("partial", "doc")), "partial")

    def test_yes_needs_evidence(self):
        self.assertEqual(self.status(q(), r("yes")), "partial")
        self.assertEqual(self.status(q(), r("YES ", "Charter v2")), "met")

    def test_na_needs_a_reason(self):
        self.assertEqual(self.status(q(), r("na")), "not answered")
        self.assertEqual(self.status(q(), r("na", note="no non-HIPAA data in any AI tool")), "n/a")

    def test_period_needs_a_date(self):
        self.assertEqual(self.status(q("12"), r("yes", "Minutes")), "partial")
        self.assertEqual(self.status(q("12"), r("yes", "Minutes", "last spring")), "partial")

    def test_period_boundaries(self):
        self.assertEqual(self.status(q("12"), r("yes", "Minutes", "2025-12-24")), "met")
        self.assertEqual(self.status(q("12"), r("yes", "Minutes", "2025-12-23")), "partial")
        self.assertEqual(self.status(q("24"), r("yes", "Records", "2025-01-10")), "met")
        self.assertEqual(self.status(q("24"), r("yes", "Records", "2024-12-23")), "partial")

    def test_future_evidence_is_not_met(self):
        self.assertEqual(self.status(q("12"), r("yes", "Minutes", "2027-01-05")), "partial")

    def test_no_period_ignores_the_date(self):
        self.assertEqual(self.status(q(), r("yes", "BAA", "2019-03-01")), "met")

    def test_unknown_answer_is_an_error(self):
        with self.assertRaises(score.InputError):
            score.judge(q(), r("maybe"), AS_OF)


class MonthsBefore(unittest.TestCase):
    def test_clamps_to_month_end(self):
        self.assertEqual(score.months_before(date(2026, 3, 31), 1), date(2026, 2, 28))
        self.assertEqual(score.months_before(date(2024, 3, 31), 1), date(2024, 2, 29))
        self.assertEqual(score.months_before(date(2026, 1, 15), 12), date(2025, 1, 15))
        self.assertEqual(score.months_before(date(2026, 1, 15), 24), date(2024, 1, 15))


class Score(unittest.TestCase):
    def test_unknown_and_duplicate_ids(self):
        with self.assertRaises(score.InputError):
            score.score([q()], [{"q_id": "Q99", "answer": "yes"}], AS_OF)
        with self.assertRaises(score.InputError):
            score.score([q()], [r("yes", "a"), r("no")], AS_OF)

    def test_missing_row_counts_as_not_answered(self):
        results = score.score([q()], [], AS_OF)
        self.assertEqual(results[0]["status"], "not answered")

    def test_real_questionnaire_has_33_unique_questions(self):
        questions = score.read_csv(score.HERE / "questionnaire.csv")
        self.assertEqual(len(questions), 33)
        self.assertEqual(len({x["q_id"] for x in questions}), 33)
        self.assertEqual(len({(x["standard"], x["ep"]) for x in questions}), 33)
        self.assertEqual(len({x["standard"] for x in questions}), 9)

    def test_report_has_no_percentages(self):
        questions = score.read_csv(score.HERE / "questionnaire.csv")
        text = score.report(score.score(questions, [], AS_OF), "Test", AS_OF)
        self.assertNotIn("%", text)
        self.assertIn("| **All** | | **33** | **0** | **0** | **0** | **33** | **0** |", text)


if __name__ == "__main__":
    unittest.main()
