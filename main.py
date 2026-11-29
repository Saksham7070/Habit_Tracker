# ------------------------------------------------------------
# main.py  -  MODULE 1   -  the menu that joins all modules
# Run the project with:  python main.py
# Owner: Anurag (S26CSEU0633)
# ------------------------------------------------------------

import storage
import data_input
import reports


def main():
    storage.init_file()

    while True:
        print("\n===== Fitness & Habit Tracker =====")
        print("1. Log Daily Entry")
        print("2. View Scores & Insights")
        print("3. Weekly Summary")
        print("4. Score Trend Chart")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            data_input.log_entry()
        elif choice == "2":
            reports.generate_insights()
        elif choice == "3":
            reports.weekly_summary()
        elif choice == "4":
            reports.show_trend_chart()
        elif choice == "5":
            print("Goodbye! Stay healthy.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# This line makes main() run only when this file is started directly
if __name__ == "__main__":
    main()
