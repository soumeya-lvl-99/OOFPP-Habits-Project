from datetime import datetime


class Habit:
    """Represents a habit and its completion history."""

    def __init__(self, task, periodicity):
        """Initialize a new habit."""
        self.task = task
        self.periodicity = periodicity
        self.created_at = datetime.now().isoformat()
        self.completion_dates = []

    def check_off(self):
        """Record the completion of a habit."""
        self.completion_dates.append(datetime.now().isoformat())

    def get_completion_history(self):
        """Return all recorded completion dates."""
        return self.completion_dates
