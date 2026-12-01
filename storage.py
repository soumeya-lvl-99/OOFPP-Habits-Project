import json
from habit import Habit


def save_progress(habit_objects):
    """Save habits and completion history to a JSON file."""
    data = []

    for habit in habit_objects:
        data.append({
            "task": habit.task,
            "periodicity": habit.periodicity,
            "created_at": habit.created_at,
            "completion_dates": habit.completion_dates
        })

    with open("habit_tracker_data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_progress():
    """Load previously saved habits from the JSON file."""
    habit_objects = []

    try:
        with open("habit_tracker_data.json", "r") as file:
            data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return habit_objects

    for item in data:
        habit = Habit(item["task"], item["periodicity"])
        habit.created_at = item["created_at"]
        habit.completion_dates = item["completion_dates"]

        habit_objects.append(habit)

    return habit_objects
