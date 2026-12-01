from datetime import datetime, timedelta


def get_period_date(completion_time, periodicity):
    """Identify the period of a habit completion."""
    date = completion_time.date()

    if periodicity == "Weekly":
        return date - timedelta(days=date.weekday())
    elif periodicity == "Monthly":
        return date.year * 12 + date.month

    return date


def get_dates(habit):
    """Return sorted and unique completion periods."""
    dates = []

    for date_text in habit.get_completion_history():
        completion_time = datetime.fromisoformat(date_text)
        dates.append(get_period_date(
            completion_time, habit.periodicity
        ))

    return sorted(set(dates))


def previous_period(date, periodicity):
    """Return the previous habit period."""
    if periodicity == "Monthly":
        return date - 1
    elif periodicity == "Weekly":
        return date - timedelta(days=7)

    return date - timedelta(days=1)


def current_streak(habit):
    """Calculate the current consecutive streak."""
    dates = get_dates(habit)

    if not dates:
        return 0

    today = get_period_date(datetime.now(), habit.periodicity)
    yesterday = previous_period(today, habit.periodicity)

    if dates[-1] != today and dates[-1] != yesterday:
        return 0

    streak = 0
    expected_date = dates[-1]

    for date in reversed(dates):
        if date == expected_date:
            streak += 1
            expected_date = previous_period(
                expected_date, habit.periodicity
            )
        else:
            break

    return streak


def longest_streak(habit):
    """Calculate the longest consecutive streak."""
    dates = get_dates(habit)
    longest = 0
    streak = 0
    previous_date = None

    for date in dates:
        if previous_date is None:
            streak = 1
        elif previous_period(date, habit.periodicity) == previous_date:
            streak += 1
        else:
            streak = 1

        if streak > longest:
            longest = streak

        previous_date = date

    return longest




def get_all_habits(habit_objects):
    """Return all currently tracked habits."""
    return list(habit_objects)


def get_habits_by_periodicity(habit_objects, periodicity):
    """Return habits with the selected periodicity."""
    return list(filter(
        lambda habit: habit.periodicity == periodicity,
        habit_objects
    ))


def get_overall_longest_streak(habit_objects):
    """Return the longest streak across all habits."""
    return max(map(longest_streak, habit_objects), default=0)

