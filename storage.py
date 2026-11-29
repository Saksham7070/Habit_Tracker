# ------------------------------------------------------------
# storage.py  -  MODULE 2 
# Saves records to the CSV file and reads them back as objects.
# (Activity 4: files, lists and objects)
# Owner: Saksham KUmar Singh(S26CSEU0611)
# ------------------------------------------------------------

import csv
import os
import config
from models import DailyRecord


def init_file():
    """Create the CSV file with headers if it does not exist."""
    if not os.path.exists(config.FILE_NAME):
        file = open(config.FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerow(config.HEADERS)
        file.close()


def save_record(record):
    """Add one DailyRecord at the end of the CSV file."""
    file = open(config.FILE_NAME, "a", newline="")
    writer = csv.writer(file)
    writer.writerow(record.to_list())
    file.close()


def read_records():
    """Read the CSV file and return a list of DailyRecord objects.

    Rows that cannot be read (missing value, text instead of a number)
    are skipped, and the user is warned instead of the program crashing.
    """
    records = []

    if not os.path.exists(config.FILE_NAME):
        return records

    skipped = 0
    file = open(config.FILE_NAME, "r")
    reader = csv.DictReader(file)
    for row in reader:
        try:
            record = DailyRecord(row["date"],
                                 float(row["sleep"]),
                                 float(row["workout"]),
                                 float(row["water"]),
                                 float(row["study"]))
            records.append(record)
        except (ValueError, KeyError, TypeError):
            skipped = skipped + 1
    file.close()

    if skipped > 0:
        print("Warning: " + str(skipped) + " unreadable row(s) were skipped.")

    return records


def date_exists(date):
    """Return True if a record for this date is already saved."""
    for record in read_records():
        if record.date == date:
            return True
    return False
