# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):                          # Takes parameters: checkins (list of tuples), resolution (string)
    unique_days = {                                           # Uses a set to automatically remove duplicates
        checkin_date                                          # Only checkin_date is stored in the set
        for checkin_date, res in checkins                     # Loops through each tuple in checkins, unpacking it into checkin_date 1st and res 2nd   
        if res == resolution                                  # Filters the checkins to only include those that match the specified resolution
    }
    return len(unique_days)                                   # Counts the number of unique days in the set and returns that count


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):               # Takes parameters: checkins (list of tuples), resolution (string), today (string)
    days = sorted({                                           # Creates a sorted set of unique dates for the specified resolution
        date.fromisoformat(checkin_date)                      # Converts the checkin_date string to a date object so that it can be sorted and compared
        for checkin_date, res in checkins                     # Loops through each tuple in checkins, unpacking it into checkin_date 1st and res 2nd
        if res == resolution                                  # Only includes checkin_date if the resolution matches the specified resolution
    })                                                        
    if not days:                                              # If there are no days in the set (i.e., no check-ins for the specified resolution), return (0, 0) for longest and current streaks
        return (0, 0)
    longest = 1                                               # Initializes the longest streak to 1, since at least one day is present
    run = 1                                                   # Initializes the current run to 1, since at least one day is present
    for i in range(1, len(days)):                             # Loops through the sorted list of days starting from the second day (index 1) to compare each day with the previous day
        if days[i] - days[i - 1] == timedelta(days=1):        # Checks if the current day is exactly one day after the previous day, indicating a consecutive streak
            run += 1                                          # Increments the current run count by 1 if the days are consecutive
            if run > longest:                                 # Updates the longest streak if the current run exceeds the previous longest streak
                longest = run                                 # Longest streak is updated to the current run value
        else:
            run = 1                                           # Resets the current run to 1 if the days are not consecutive, indicating a break in the streak
    today_date = date.fromisoformat(today)                    # Converts the today string to a date object for comparison with the last day in the streak
    yesterday_date = today_date - timedelta(days=1)           # Calculates yesterday's date by subtracting one day from today's date

    if days[-1] == today_date or days[-1] == yesterday_date:  # Checks if the last day in the streak is either today or yesterday, indicating that the streak is still ongoing
        current = run                                         # If the last day is today or yesterday, the current streak is equal to the run count
    else:
        current = 0                                           # If the last day is not today or yesterday, the current streak is reset to 0, indicating that the streak has ended
    return (longest, current)                                 # Returns a tuple containing the longest streak and the current streak counts


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    return None


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
