# ------------------------------------------------------------
# config.py  -  MODULE 1 
# Stores every constant of the project in ONE place, so no other
# file contains "magic numbers".  (Activity 4: organise your data)
# Owner: Anurag (S26CSEU0633)
# ------------------------------------------------------------

# File where all records are saved
FILE_NAME = "daily_habits.csv"

# Column names of the CSV file
HEADERS = ["date", "sleep", "workout", "water", "study"]

# The four habits in a fixed order (used in loops)
HABIT_NAMES = ["sleep", "workout", "water", "study"]

# Units shown next to each habit
UNITS = {
    "sleep": "hrs",
    "workout": "min",
    "water": "L",
    "study": "hrs"
}

# Healthy daily targets used for scoring
TARGETS = {
    "sleep": 7,       # hours
    "workout": 30,    # minutes
    "water": 2.5,     # litres
    "study": 4        # hours
}

# Contribution of each habit to the score (total = 100)
WEIGHTS = {
    "sleep": 30,
    "workout": 25,
    "water": 20,
    "study": 25
}

# Largest value a user may enter for each habit
LIMITS = {
    "sleep": 24,
    "workout": 300,
    "water": 10,
    "study": 24
}

# Question shown to the user for each habit
PROMPTS = {
    "sleep": "Sleep (hours, 0 to 24): ",
    "workout": "Workout (minutes, 0 to 300): ",
    "water": "Water intake (litres, 0 to 10): ",
    "study": "Study time (hours, 0 to 24): "
}

# A day scoring at or above this is a "good day" (used for streaks)
GOOD_SCORE = 70

# Alert thresholds
LOW_SLEEP = 6.0     # sleeping less than this is too little
HIGH_STUDY = 6.0    # studying at least this much is a heavy day
LOW_WATER = 2.0     # drinking less than this is too little
