# Fitness & Habit Tracker with Insights

A text-based Python program that helps students log their daily habits (sleep, workout, water intake and study time), scores each day out of 100, and gives simple health alerts and weekly insights.

**Course:** Computational Thinking and Programming (2026CSAE100), Lecture group G26
**Faculty:** Dr. Hardeo Kumar Thakur
**Team name:** [Your team name]

---

## Problem

Students often study late, skip exercise and forget to drink water without noticing the pattern. Most habit apps only count days, so they cannot show how habits affect each other. This project records four daily habits and turns them into a single score and clear advice.

## Users

College students who want a quick way to check whether their daily routine is balanced. Logging a day takes less than a minute, and no internet connection or extra software is needed.

## Features

| No. | Feature | What it does | Made by |
| --- | --- | --- | --- |
| F1 | Log Daily Entry and input checking | Asks for the date and four habits, rejects wrong input (letters, empty, negative, out of range, impossible or repeated dates) and asks again, saves the day and shows its score | Vedant Yadav |
| F2 | Save and Load Records | Creates the CSV file, adds each day, reads all days back and skips damaged rows instead of crashing | Saksham Kumar Singh |
| F3 | Scoring and Alerts | Gives a weighted score out of 100 with a grade and flags burnout risk, inactivity and low water | Divam Gulati |
| F4 | Insights, Weekly Summary and Trend Chart | Shows every day with its score, the average, the last 7 days summary (best/worst day, streak, focus area) and a bar chart with a trend message | Vaibhav Goyal |
| F5 | Main menu and settings | Shows the menu, sends each choice to the right feature, and keeps all targets, weights and limits in one place | Anurag |

## How the score works

Each habit is divided by its daily target and capped at 1.0, so doing more than the target gives no extra marks. The result is multiplied by the habit's weight and the four parts are added.

| Habit | Daily target | Weight |
| --- | --- | --- |
| Sleep | 7 hours | 30 |
| Workout | 30 minutes | 25 |
| Water | 2.5 litres | 20 |
| Study | 4 hours | 25 |

`score = min(1, sleep/7)*30 + min(1, workout/30)*25 + min(1, water/2.5)*20 + min(1, study/4)*25`

| Score | Grade |
| --- | --- |
| 85 and above | Excellent |
| 70 to 84.9 | Good |
| 50 to 69.9 | Fair |
| Below 50 | Needs Work |

## Health alerts

The program looks at several habits together, not one at a time:

- **High Burnout Risk Alert:** sleep below 6 hours and study of 6 hours or more on the same day
- **Inactive Day Warning:** no workout
- **Hydration Warning:** water below 2 litres

If none of these apply, the program shows "Great balance maintained!".

## Project structure

| File | Purpose | Owner |
| --- | --- | --- |
| `config.py` | All constants: targets, weights, limits, prompts, alert thresholds | Anurag |
| `main.py` | The menu that starts the program and joins all modules | Anurag |
| `storage.py` | Creates, saves and reads the CSV file; checks for duplicate dates | Saksham Kumar Singh |
| `data_input.py` | Input checking, date validation and the Log Daily Entry flow | Vedant Yadav |
| `models.py` | The `DailyRecord` class, the scoring engine and the alert rules | Divam Gulati |
| `reports.py` | Scores & Insights, Weekly Summary and Score Trend Chart | Vaibhav Goyal |
| `run_tests.py` | Automatic tests for the whole project | Vaibhav Goyal |

Files import each other in one direction only: `main` uses `data_input`, `reports` and `storage`; those use `models` and `config`; `models` uses `config`.

## Requirements

- Python 3
- No extra libraries. Only the built-in `csv` and `os` modules are used.

## How to run

1. Download the project (Code → Download ZIP) and unzip it.
2. Open a terminal in the project folder.
3. Start the program:

```
python main.py
```

4. Run the automatic tests (uses a temporary file, so your data is safe):

```
python run_tests.py
```

## Example

```
===== Fitness & Habit Tracker =====
1. Log Daily Entry
2. View Scores & Insights
3. Weekly Summary
4. Score Trend Chart
5. Exit
Enter your choice (1-5): 1

--- Log Daily Entry ---
Enter date (DD-MM-YYYY): 01-11-2026
Sleep (hours, 0 to 24): 7.5
Workout (minutes, 0 to 300): 35
Water intake (litres, 0 to 10): 2.5
Study time (hours, 0 to 24): 4
Entry saved successfully!
Score for 01-11-2026: 100.0/100 (Excellent)
```

## Data file

Records are saved automatically in `daily_habits.csv`, which is created the first time the program runs:

```
date,sleep,workout,water,study
01-11-2026,7.5,35.0,2.5,4.0
02-11-2026,4.5,0.0,1.2,7.0
```

## Testing

`run_tests.py` checks scoring, grades, alerts, date validation, number input, file saving and the full log-entry flow. Wrong-input cases covered include letters, empty input, negative numbers, values above the maximum, impossible dates such as 31-02-2026, and repeated dates.

## Team

Batch 18, Section 9, Bennett University

| Name | Roll No. | GitHub username | Module |
| --- | --- | --- | --- |
| Divam Gulati (Team Leader) | S26CSEU0631 | DivamGulati | models.py |
| Saksham Kumar Singh | S26CSEU0611 | Saksham7070 | storage.py |
| Vedant Yadav | S26CSEU0614 | Amstro18 | data_input.py |
| Anurag | S26CSEU0633 | Anurag782 | config.py, main.py |
| Vaibhav Goyal | S26CSEU0603 | vabzzzz | reports.py |
