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
def freeze_streaks(checkins, resolution, today):              # Takes parameters: checkins (list of tuples), resolution (string), today (string)
    days = {                                                  # Creates a set of unique dates for the specified resolution
        date.fromisoformat(d)                                 # Converts the checkin_date string to a date object so that it can be sorted and compared
        for d, res in checkins                                # Loops through each tuple in checkins, unpacking it into d (checkin_date) 1st and res (resolution) 2nd
        if res == resolution                                  # Filters the checkins to only include those that match the specified resolution
    }
    if not days:                                              # If there are no days in the set (i.e., no check-ins for the specified resolution), return (0, 0) for longest and current streaks
        return (0, 0)

    today_dt = date.fromisoformat(today)                      # Converts the today string to a date object for comparison with the last day in the streak
    longest = run = 0                                         # Initializes the longest streak and current run to 0
    month = None                                              # Initializes the month variable to None, which will be used to track the current month during iteration
    freeze = False                                            # Initializes the freeze variable to False, which will be used to indicate whether a freeze has occurred in the current month
    active = False                                            # Initializes the active variable to False, which will be used to indicate whether the current streak is active

    cur = min(days)                                           # Sets the current date to the earliest check-in date in the set of days
    while cur < today_dt:                                     # Loops through each day from the earliest check-in date to the day before today
        if (cur.year, cur.month) != month:                    # Checks if the current date is in a new month compared to the previous month
            month = (cur.year, cur.month)                     # Updates the month variable to the current year and month
            freeze = True                                     # Resets the freeze variable to True, allowing for one freeze per month

        if cur in days:                                       # Checks if the current date is in the set of check-in days
            run += 1                                          # Increments the current run count by 1 if the current date is a check-in day
            longest = max(longest, run)                       # Updates the longest streak if the current run exceeds the previous longest streak
            active = True                                     # Sets the active variable to True, indicating that the current streak is active
        elif freeze:                                          # Checks if a freeze is available for the current month
            freeze = False                                    # Uses the freeze for the current month, preventing further freezes until the next month
            active = True                                     # Sets the active variable to True, indicating that the current streak is still active despite the missed day
        else:
            run = 0                                           # Resets the current run to 0 if the current date is not a check-in day and no freeze is available
            active = False                                    # Sets the active variable to False, indicating that the current streak has ended

        cur += timedelta(days=1)                              # Moves to the next day for the next iteration of the loop

    if today_dt in days:                                      # Checks if today is a check-in day
        run += 1                                              # Increments the current run count by 1 if today is a check-in day
        longest = max(longest, run)                           # Updates the longest streak if the current run exceeds the previous longest streak
        return (longest, run)                                 # Returns a tuple containing the longest streak and the current streak counts if today is a check-in day

    return (longest, run if active else 0)                    # Returns a tuple containing the longest streak and the current streak counts, with the current streak set to 0 if it is not active (i.e., if today is not a check-in day and the streak has ended)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):    # Takes parameters: checkins (list of tuples), resolution (string), per_week (int), today (string)
    days = {                                                  # Creates a set of unique dates for the specified resolution
        date.fromisoformat(d)                                 # Converts the checkin_date string to a date object so that it can be sorted and compared
        for d, res in checkins                                # Loops through each tuple in checkins, unpacking it into d (checkin_date) 1st and res (resolution) 2nd
        if res == resolution                                  # Filters the checkins to only include those that match the specified resolution
    } 
    if not days:                                              # If there are no days in the set (i.e., no check-ins for the specified resolution), return (0, 0) for longest and current streaks
        return (0, 0)

    today_dt = date.fromisoformat(today)                            # Converts the today string to a date object for comparison with the last day in the streak
    first_monday = min(days) - timedelta(days=min(days).weekday())  # Calculates the first Monday on or before the earliest check-in date in the set of days
    current_monday = today_dt - timedelta(days=today_dt.weekday())  # Calculates the most recent Monday on or before today, which will be used as the end of the current week for streak calculations

    longest = run = 0                                               # Initializes the longest streak and current run to 0
    week_start = first_monday                                       # Sets the starting point for the weekly streak calculations to the first Monday calculated earlier

    while week_start <= current_monday:                             # Loops through each week from the first Monday to the current Monday
        week_end = week_start + timedelta(days=6)
        count = sum(1 for d in days if week_start <= d <= week_end) # Counts the number of check-in days that fall within the current week (from week_start to week_end)

        if count >= per_week:                                       # Checks if the number of check-ins for the current week meets or exceeds the required per_week goal
            run += 1                                                # Increments the current run count by 1 if the weekly goal is met
            longest = max(longest, run)                             # Updates the longest streak if the current run exceeds the previous longest streak
        elif week_start < current_monday:                           # Checks if the current week is before the current Monday, indicating that the streak has been broken
            run = 0                                                 # Resets the current run to 0 if the weekly goal is not met and the week is before the current week, indicating that the streak has been broken

        week_start += timedelta(days=7)                             # Moves to the next week for the next iteration of the loop

    return (longest, run)                                           # Returns a tuple containing the longest streak and the current streak counts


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
