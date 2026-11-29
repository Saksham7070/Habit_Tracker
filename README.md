# Habit_Tracker
This is a repository created to store our final python collaborative project
# Fitness & Habit Tracker  (Team Project, 2026CSAE100)

Text-based Python app: log daily sleep / workout / water / study, get a score
out of 100, health alerts, a weekly summary and a trend chart.
Only Python and its built-in `csv` and `os` libraries are used.

## Run
    python main.py          # start the program
    python run_tests.py     # run all automatic tests (uses a temporary file)

## Modules (easiest -> moderate), one per team member
| # | Owner    | File(s)             | Level              | Activity |
|---|----------|---------------------|--------------------|----------|
| 1 | Member 1 | config.py, main.py  | Easiest            | Act 3    |
| 2 | Member 2 | storage.py          | Easy               | Act 4    |
| 3 | Member 3 | data_input.py       | Easy to moderate   | Act 5    |
| 4 | Member 4 | models.py           | Moderate           | Act 6    |
| 5 | Member 5 | reports.py          | Moderate           | Act 7    |

Imports:  main -> data_input, reports, storage
          data_input / reports -> storage, models, config
          storage -> models, config        models -> config

## GitHub steps for every member (use YOUR OWN account)
    git clone <team-repo-link>
    git pull                                   # always pull first
    git add storage.py                         # only your own file(s)
    git commit -m "Add read_records with corrupt-row handling"
    git push
Commit in small steps with clear messages. Do not commit for someone else.
