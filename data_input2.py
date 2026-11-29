# ------------------------------------------------------------
# data_input.py  -  MODULE 3 (easy to moderate)
# Asks the user for data and checks that it is valid.
# (Activity 5: decisions with if / elif / else)
# Owner: Member 3
# ------------------------------------------------------------

import config
import storage
from models import DailyRecord, get_grade


def get_positive_float(prompt, max_value):
    """Keep asking until the user enters a number between 0 and max_value."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or value > max_value:
                print("Value must be between 0.0 and " + str(float(max_value)) + ".")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def is_leap_year(year):
    """A year is a leap year if divisible by 4, except century years not divisible by 400."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def is_valid_date(text):
    """Return True only for a real calendar date written as DD-MM-YYYY."""
    parts = text.split("-")
    if len(parts) != 3:
        return False

    day_text = parts[0]
    month_text = parts[1]
    year_text = parts[2]

    # Each part must be digits of the right length (so "1-1-26" is rejected)
    if not (day_text.isdigit() and month_text.isdigit() and year_text.isdigit()):
        return False
    if len(day_text) != 2 or len(month_text) != 2 or len(year_text) != 4:
        return False

    day = int(day_text)
    month = int(month_text)
    year = int(year_text)

    if year < 2000 or month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and is_leap_year(year):
        limit = 29
    else:
        limit = days_in_month[month - 1]

    return 1 <= day <= limit


def get_valid_date():
    """Keep asking until the user enters a new, real date."""
    while True:
        date = input("Enter date (DD-MM-YYYY): ").strip()

        if date == "":
            print("Date cannot be empty.")
        elif not is_valid_date(date):
            print("Invalid date. Use DD-MM-YYYY, for example 28-11-2026.")
        elif storage.date_exists(date):
            print("An entry for this date already exists.")
        else:
            return date


def log_entry():
    """Ask for one day of habits, save it, and show the score."""
    print("\n--- Log Daily Entry ---")

    date = get_valid_date()

    # Ask the four habit questions using the data stored in config.py
    values = {}
    for habit in config.HABIT_NAMES:
        values[habit] = get_positive_float(config.PROMPTS[habit], config.LIMITS[habit])

    record = DailyRecord(date, values["sleep"], values["workout"],
                         values["water"], values["study"])
    storage.save_record(record)

    score = record.get_score()
    print("Entry saved successfully!")
    print("Score for " + date + ": " + str(score) + "/100 (" + get_grade(score) + ")")
