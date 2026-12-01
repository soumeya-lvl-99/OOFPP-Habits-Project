import unittest
import tempfile
import os

from habit import Habit
from analytics import current_streak, longest_streak
from operations import list_habits, find_habit
from storage import save_progress, load_progress


class TestHabits(unittest.TestCase):
    """Test the main functions of the Habit Tracker."""

    def setUp(self):
        """Prepare example habits for testing."""
        self.daily = Habit("Drink water", "Daily")
        self.weekly = Habit("Deep clean house", "Weekly")
        self.monthly = Habit("Bake a cake", "Monthly")

        self.habits = [
            self.daily,
            self.weekly,
            self.monthly
        ]

    def test_create_habit(self):
        self.assertEqual(self.daily.task, "Drink water")
        self.assertEqual(self.daily.periodicity, "Daily")
        self.assertEqual(self.daily.completion_dates, [])

    def test_check_off(self):
        self.daily.check_off()
        self.assertEqual(len(self.daily.completion_dates), 1)

    def test_list_all_habits(self):
        self.assertEqual(len(list_habits(self.habits)), 3)

    def test_filter_habits(self):
        result = list_habits(self.habits, "Weekly")
        self.assertEqual(result, [self.weekly])

    def test_find_habit(self):
        result = find_habit(
            self.habits, "Drink water", "Daily"
        )
        self.assertEqual(result, self.daily)

    def test_current_streak(self):
        self.daily.check_off()
        self.assertEqual(current_streak(self.daily), 1)

    def test_daily_longest_streak(self):
        self.daily.completion_dates = [
            "2026-11-02T18:00:00",
            "2026-11-03T18:00:00",
            "2026-11-04T18:00:00"
        ]
        self.assertEqual(longest_streak(self.daily), 3)

    def test_broken_streak(self):
        self.daily.completion_dates = [
            "2026-11-02T18:00:00",
            "2026-11-03T18:00:00",
            "2026-11-05T18:00:00"
        ]
        self.assertEqual(longest_streak(self.daily), 2)

    def test_weekly_streak(self):
        self.weekly.completion_dates = [
            "2026-11-07T18:00:00",
            "2026-11-14T18:00:00",
            "2026-11-21T18:00:00"
        ]
        self.assertEqual(longest_streak(self.weekly), 3)

    def test_monthly_streak(self):
        self.monthly.completion_dates = [
            "2026-09-15T18:00:00",
            "2026-10-15T18:00:00",
            "2026-11-15T18:00:00"
        ]
        self.assertEqual(longest_streak(self.monthly), 3)

    def test_empty_streak(self):
        self.assertEqual(longest_streak(self.daily), 0)

    def test_save_and_load(self):
        original_directory = os.getcwd()

        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                self.daily.check_off()
                save_progress(self.habits)
                loaded = load_progress()

                self.assertEqual(len(loaded), 3)
                self.assertEqual(loaded[0].task, self.daily.task)
                self.assertEqual(
                    loaded[0].completion_dates,
                    self.daily.completion_dates
                )
            finally:
                os.chdir(original_directory)


if __name__ == "__main__":
    unittest.main()
