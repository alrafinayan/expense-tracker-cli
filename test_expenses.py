import unittest
from expenses import add_expense, monthly_summary

class TestExpenses(unittest.TestCase):
    def test_monthly_summary(self):
        expenses = []
        add_expense(expenses, 500, "Food", on="2026-12-01")
        add_expense(expenses, 300, "food", on="2026-12-20")
        add_expense(expenses, 1000, "Rent", on="2026-12-05")
        add_expense(expenses, 999, "Food", on="2026-11-30")
        self.assertEqual(monthly_summary(expenses, "2026-12"), {"rent": 1000, "food": 800})
    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            add_expense([], -50, "food")

if __name__ == "__main__":
    unittest.main()
