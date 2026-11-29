# ------------------------------------------------------------
# reports.py  -  MODULE 5 
# Turns the saved records into insights the user can understand.
# (Activity 7: explain your results)
# Owner: Vaibhav Goyal S26CSEU0603
# ------------------------------------------------------------

import config
import storage
from models import check_alerts, get_grade


def generate_insights():
    """Show every day's score, the average, and alerts for the latest day."""
    print("\n--- Scores & Insights ---")

    records = storage.read_records()
    if len(records) == 0:
        print("No entries logged yet. Please log an entry first.")
        return

    print("\nDaily Breakdown")
    print("-" * 68)
    print("Date         Sleep  Workout  Water  Study   Score    Grade")
    print("-" * 68)

    total = 0
    for record in records:
        score = record.get_score()
        total = total + score

        print(record.date.ljust(12),
              str(record.get_value("sleep")).ljust(6),
              str(record.get_value("workout")).ljust(8),
              str(record.get_value("water")).ljust(6),
              str(record.get_value("study")).ljust(7),
              (str(score) + "/100").ljust(8), get_grade(score))

    average = total / len(records)
    print("-" * 68)
    print("Days logged   :", len(records))
    print("Average score : " + str(round(average, 1)) + "/100 (" + get_grade(average) + ")")

    # Alerts are checked for the latest record only
    latest = records[-1]
    print("\nInsights for latest entry (" + latest.date + "):")

    alerts = check_alerts(latest)
    if len(alerts) == 0:
        print("Great balance maintained! Keep it up.")
    else:
        for message in alerts:
            print("  *", message)


def weekly_summary():
    """Summarise the last 7 entries: averages, best/worst day, streak, focus area."""
    print("\n--- Weekly Summary (last 7 entries) ---")

    records = storage.read_records()
    if len(records) == 0:
        print("No entries logged yet. Please log an entry first.")
        return

    week = records[-7:]

    # Add up every habit and collect every score
    totals = {"sleep": 0, "workout": 0, "water": 0, "study": 0}
    scores = []
    for record in week:
        for habit in config.HABIT_NAMES:
            totals[habit] = totals[habit] + record.get_value(habit)
        scores.append(record.get_score())

    average_score = sum(scores) / len(scores)
    print("Entries counted : " + str(len(week)))
    print("Average score   : " + str(round(average_score, 1)) + "/100 ("
          + get_grade(average_score) + ")")

    # Average of each habit and how close it is to its target
    print("\nAverage per habit:")
    weakest_habit = ""
    weakest_percent = 101
    for habit in config.HABIT_NAMES:
        average = totals[habit] / len(week)
        percent = min(100, average / config.TARGETS[habit] * 100)

        print("  " + habit.ljust(8) + str(round(average, 1)).ljust(6)
              + config.UNITS[habit].ljust(5) + "target " + str(config.TARGETS[habit]).ljust(5)
              + str(round(percent)) + "% of target")

        if percent < weakest_percent:
            weakest_percent = percent
            weakest_habit = habit

    # Best and worst day of the week
    best = 0
    worst = 0
    for i in range(len(scores)):
        if scores[i] > scores[best]:
            best = i
        if scores[i] < scores[worst]:
            worst = i

    print("\nBest day  : " + week[best].date + " (" + str(scores[best]) + "/100)")
    print("Worst day : " + week[worst].date + " (" + str(scores[worst]) + "/100)")

    # Streak = good days in a row, counting back from the latest entry
    streak = 0
    i = len(records) - 1
    while i >= 0 and records[i].get_score() >= config.GOOD_SCORE:
        streak = streak + 1
        i = i - 1
    print("Current streak : " + str(streak) + " good day(s) in a row (score >= "
          + str(config.GOOD_SCORE) + ")")

    # Tell the student which habit needs the most attention
    if weakest_percent < 100:
        print("\nFocus area: " + weakest_habit.upper() + " - you are averaging only "
              + str(round(weakest_percent)) + "% of its target.")
    else:
        print("\nFocus area: none - you met every target on average. Great work!")


def show_trend_chart():
    """Draw a text bar graph of the last 10 scores and say if the trend is improving."""
    print("\n--- Score Trend Chart (last 10 entries) ---")

    records = storage.read_records()
    if len(records) == 0:
        print("No entries logged yet. Please log an entry first.")
        return

    last_ten = records[-10:]
    print("Each # = 5 points (a full bar = 100)\n")

    scores = []
    for record in last_ten:
        score = record.get_score()
        scores.append(score)

        bar = "#" * int(score // 5)
        print(record.date.ljust(12) + "|" + bar.ljust(20) + "| " + str(score))

    # Mark the goal line (GOOD_SCORE / 5 characters from the left edge)
    print(" " * 12 + "|" + " " * (config.GOOD_SCORE // 5 - 1) + "^ goal ("
          + str(config.GOOD_SCORE) + ")")

    # Trend: compare the average of the first half with the second half
    if len(scores) < 4:
        print("\nTrend: log at least 4 entries to see a trend.")
        return

    half = len(scores) // 2
    first_half = sum(scores[:half]) / half
    second_half = sum(scores[half:]) / (len(scores) - half)
    change = second_half - first_half

    if change > 5:
        print("\nTrend: Improving (up by " + str(round(change, 1)) + " points). Keep going!")
    elif change < -5:
        print("\nTrend: Declining (down by " + str(round(abs(change), 1))
              + " points). Time to rebuild your routine.")
    else:
        print("\nTrend: Steady (change of " + str(round(change, 1)) + " points).")
