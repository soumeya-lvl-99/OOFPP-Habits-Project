from storage import load_progress, save_progress
from operations import (
    list_habits, find_habit, add_habit,
    delete_habit, check_off_habit
)
from analytics import (
    current_streak, longest_streak,
    get_all_habits, get_habits_by_periodicity,
    get_overall_longest_streak
)


def select_periodicity():
    """Allow the user to select a habit period."""
    print("1. Daily Habits")
    print("2. Weekly Habits")
    print("3. Monthly Habits")
    print("4. Back")

    choice = input("Choose an option: ")

    if choice == "1":
        return "Daily"
    elif choice == "2":
        return "Weekly"
    elif choice == "3":
        return "Monthly"

    return None


def display_habits(habits):
    """Display the selected habits."""
    if not habits:
        print("No habits yet :(")

    for habit in habits:
        print("-", habit.task, "(" + habit.periodicity + ")")


def habits_menu(habit_objects):
    """Display habit management options."""
    periodicity = select_periodicity()

    if periodicity is None:
        return

    while True:
        print("\n=====", periodicity.upper(), "HABITS =====")
        print("1. List Habits")
        print("2. Add Habit")
        print("3. Delete Habit")
        print("4. Back")

        choice = input("Choose an option: ")

        if choice == "1":
            display_habits(list_habits(
                habit_objects, periodicity
            ))

        elif choice == "2":
            task = input("Please Enter Habit: ").strip()
            add_habit(habit_objects, task, periodicity)

        elif choice == "3":
            task = input("get rid of who? :o !! ").strip()
            delete_habit(habit_objects, task, periodicity)

        elif choice == "4":
            break

        else:
            print("Invalid option :(")


def check_off_menu(habit_objects):
    """Allow the user to complete a habit."""
    print("\n===== CHECK OFF HABIT =====")
    periodicity = select_periodicity()

    if periodicity is None:
        return

    display_habits(list_habits(
        habit_objects, periodicity
    ))

    task = input("Enter habit name: ").strip()
    check_off_habit(habit_objects, task, periodicity)


def analytics_menu(habit_objects):
    """Display habit analytics and streaks."""
    while True:
        print("\n===== ANALYTICS =====")
        print("1. List All Habits")
        print("2. Daily Habits")
        print("3. Weekly Habits")
        print("4. Monthly Habits")
        print("5. Current Streak")
        print("6. Longest Streak")
        print("7. Habit with Longest Streak")
        print("8. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            display_habits(get_all_habits(habit_objects))

        elif choice == "2":
            display_habits(get_habits_by_periodicity(
                habit_objects, "Daily"
            ))

        elif choice == "3":
            display_habits(get_habits_by_periodicity(
                habit_objects, "Weekly"
            ))

        elif choice == "4":
            display_habits(get_habits_by_periodicity(
                habit_objects, "Monthly"
            ))

        elif choice in ("5", "6"):
            periodicity = select_periodicity()

            if periodicity is None:
                continue

            display_habits(get_habits_by_periodicity(
                habit_objects, periodicity
            ))

            task = input("Enter habit name: ").strip()
            habit = find_habit(
                habit_objects, task, periodicity
            )

            if habit is None:
                print("Habit not found :(")
            elif choice == "5":
                print("Current streak:", current_streak(habit))
            else:
                print("Longest streak:", longest_streak(habit))

        elif choice == "7":
            best_habit = max(
                habit_objects,
                key=longest_streak,
                default=None
            )

            overall_streak = get_overall_longest_streak(
                habit_objects
            )

            if best_habit is None or overall_streak == 0:
                print("No completed habits yet :(")
            else:
                print("Habit:", best_habit.task)
                print("Periodicity:", best_habit.periodicity)
                print("Longest streak:", overall_streak)

        elif choice == "8":
            break

        else:
            print("Invalid option :(")


def settings(habit_objects):
    """Display application settings."""
    while True:
        print("\n===== SETTINGS =====")
        print("1. About App")
        print("2. Save Progress")
        print("3. Back to Main Menu")

        choice = input("Pick an option: ")

        if choice == "1":
            print("Habit Tracker")
            print("A simple app to manage your habits and track progress.")

        elif choice == "2":
            save_progress(habit_objects)
            print("Progress saved! :D")

        elif choice == "3":
            break

        else:
            print("Invalid option :(")


def main_menu():
    """Run the Habit Tracker application."""
    habit_objects = load_progress()

    while True:
        print("\n===== HABIT TRACKER =====")
        print("1. Habits")
        print("2. Check Off")
        print("3. Analytics")
        print("4. Settings")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            habits_menu(habit_objects)

        elif choice == "2":
            check_off_menu(habit_objects)

        elif choice == "3":
            analytics_menu(habit_objects)

        elif choice == "4":
            settings(habit_objects)

        elif choice == "5":
            save_progress(habit_objects)
            print("Goodbye! :3")
            break

        else:
            print("Invalid option :(")


if __name__ == "__main__":
    main_menu()
