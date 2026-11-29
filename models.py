# ------------------------------------------------------------
# models.py  -  MODULE 4 (moderate)
# The DailyRecord class, the scoring engine and the alert rules.
# (Activity 6: objects and classes)
# Owner: Member 4
# ------------------------------------------------------------

import config


def calculate_daily_score(sleep, workout, water, study):
    """Return a weighted score out of 100.

    Each habit is divided by its target and capped at 1.0,
    so doing more than the target does not give extra marks.
    """
    sleep_part = min(1.0, sleep / config.TARGETS["sleep"]) * config.WEIGHTS["sleep"]
    workout_part = min(1.0, workout / config.TARGETS["workout"]) * config.WEIGHTS["workout"]
    water_part = min(1.0, water / config.TARGETS["water"]) * config.WEIGHTS["water"]
    study_part = min(1.0, study / config.TARGETS["study"]) * config.WEIGHTS["study"]

    score = sleep_part + workout_part + water_part + study_part
    return round(score, 1)


def get_grade(score):
    """Convert a score into a simple word grade."""
    if score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Fair"
    else:
        return "Needs Work"


class DailyRecord:
    """One day of habit data.

    Details (attributes): date, sleep, workout, water, study
    Actions (methods)   : get_value(), get_score(), get_grade(), to_list()
    """

    def __init__(self, date, sleep, workout, water, study):
        self.date = date
        self.values = {
            "sleep": sleep,
            "workout": workout,
            "water": water,
            "study": study
        }

    def get_value(self, habit):
        """Return the value of one habit, e.g. record.get_value("sleep")."""
        return self.values[habit]

    def get_score(self):
        """Return this day's score out of 100."""
        return calculate_daily_score(self.values["sleep"], self.values["workout"],
                                     self.values["water"], self.values["study"])

    def get_grade(self):
        """Return this day's word grade."""
        return get_grade(self.get_score())

    def to_list(self):
        """Return the record as a list, ready to be written to the CSV file."""
        return [self.date, self.values["sleep"], self.values["workout"],
                self.values["water"], self.values["study"]]


def check_alerts(record):
    """Check one DailyRecord and return a list of warning messages."""
    alerts = []

    sleep = record.get_value("sleep")
    workout = record.get_value("workout")
    water = record.get_value("water")
    study = record.get_value("study")

    # Cross-variable rule: lots of study + very little sleep
    if sleep < config.LOW_SLEEP and study >= config.HIGH_STUDY:
        alerts.append("High Burnout Risk Alert: you studied a lot but slept too little. "
                      "Try to sleep at least 7 hours and take short study breaks.")

    if workout == 0:
        alerts.append("Inactive Day Warning: no workout today. "
                      "Even a 15-20 minute walk helps.")

    if water < config.LOW_WATER:
        alerts.append("Hydration Warning: you drank less than 2 litres. "
                      "Keep a water bottle near your study table.")

    return alerts
