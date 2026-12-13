import unittest
from grade_calculator import weighted_average
from revision_planner import rank_topics


class GradeTests(unittest.TestCase):
    def test_weighted(self):
        self.assertAlmostEqual(weighted_average([{'grade': 12, 'weight': 1}, {'grade': 18, 'weight': 2}]), 16)

    def test_empty(self):
        with self.assertRaises(ValueError):
            weighted_average([])

    def test_invalid_grade(self):
        with self.assertRaises(ValueError):
            weighted_average([{'grade': 21, 'weight': 1}])

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            weighted_average([{'grade': 10, 'weight': 0}])

    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            weighted_average([{'grade': 'nan', 'weight': 1}])


class PlannerTests(unittest.TestCase):
    def test_priority(self):
        rows = [{'topic': 'A', 'mastery': '1', 'importance': '5', 'days_until_exam': '1'},
                {'topic': 'B', 'mastery': '3', 'importance': '2', 'days_until_exam': '5'}]
        self.assertEqual(rank_topics(rows)[0], ('A', 10.0))

    def test_mastered(self):
        self.assertEqual(rank_topics([{'topic': 'A', 'mastery': '5', 'importance': '5', 'days_until_exam': '0'}]), [('A', 0.0)])

    def test_invalid_mastery(self):
        with self.assertRaises(ValueError):
            rank_topics([{'topic': 'A', 'mastery': '6', 'importance': '5', 'days_until_exam': '0'}])

    def test_empty(self):
        self.assertEqual(rank_topics([]), [])


if __name__ == '__main__':
    unittest.main()
