from habit import Habit
from storage import save_progress


def list_habits(habit_objects, periodicity=None):
    """Return all habits or habits of a specific periodicity."""
    if periodicity is None:
        return list(habit_objects)

    return list(filter(
        lambda habit: habit.periodicity == periodicity,
        habit_objects
    ))


def find_habit(habit_objects, task, periodicity):
    """Find a habit by its name and periodicity."""
    for habit in habit_objects:
        if habit.task == task and habit.periodicity == periodicity:
            return habit

    return None


def add_habit(habit_objects, task, periodicity):
    """Create and save a new habit."""
    if not task.strip():
        print("Please enter a habit name :(")
        return

    if find_habit(habit_objects, task, periodicity):
        print("Habit already exists :(")
    else:
        habit_objects.append(Habit(task, periodicity))
        save_progress(habit_objects)
        print("Habit added! :D")


def delete_habit(habit_objects, task, periodicity):
    """Delete a selected habit and save progress."""
    habit = find_habit(habit_objects, task, periodicity)

    if habit is not None:
        habit_objects.remove(habit)
        save_progress(habit_objects)
        print("got rid of it! :D")
    else:
        print("Habit not found :(")


def check_off_habit(habit_objects, task, periodicity):
    """Record a habit completion and save progress."""
    habit = find_habit(habit_objects, task, periodicity)

    if habit is not None:
        habit.check_off()
        save_progress(habit_objects)
        print("Habit completed! :D")
    else:
        print("Habit not found :(")
