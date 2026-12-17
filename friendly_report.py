from data import GOALS, RAW_LOG, TODAY
from tracker import report


def print_friendly_report(lines, goals, today):
    for res, days, longest, current, unit in report(lines, goals, today):
        day_label = "day" if days == 1 else "days"
        longest_label = unit[:-1] if longest == 1 else unit
        current_label = unit[:-1] if current == 1 else unit
        print(
            f"{res}: {days} {day_label} done, "
            f"longest streak {longest} {longest_label}, "
            f"current streak {current} {current_label}."
        )


if __name__ == "__main__":
    print_friendly_report(RAW_LOG, GOALS, TODAY)