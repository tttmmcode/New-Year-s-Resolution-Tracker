from data import GOALS, RAW_LOG, TODAY
from tracker import report


def _unit_word(count, unit):
    return unit[:-1] if count == 1 else unit


def print_streak_highlights(lines, goals, today):
    rows = report(lines, goals, today)
    if not rows:
        print("No resolutions to highlight yet.")
        return

    active_rows = [row for row in rows if row[3] > 0]
    if active_rows:
        best_current = max(active_rows, key=lambda row: row[3])
        res, _, _, current, unit = best_current
        print(f"Top active streak: {res} ({current} {_unit_word(current, unit)}).")
    else:
        print("No active streaks right now—today is a fresh start.")

    best_overall = max(rows, key=lambda row: row[2])
    res, _, longest, _, unit = best_overall
    if longest > 0:
        print(f"Personal best streak: {res} ({longest} {_unit_word(longest, unit)}).")


def print_friendly_report(lines, goals, today):
    rows = report(lines, goals, today)
    for res, days, longest, current, unit in rows:
        day_label = _unit_word(days, "days")
        longest_label = _unit_word(longest, unit)
        current_label = _unit_word(current, unit)
        print(
            f"{res}: {days} {day_label} done, "
            f"longest streak {longest} {longest_label}, "
            f"current streak {current} {current_label}."
        )
    print()
    print_streak_highlights(lines, goals, today)


if __name__ == "__main__":
    print_friendly_report(RAW_LOG, GOALS, TODAY)