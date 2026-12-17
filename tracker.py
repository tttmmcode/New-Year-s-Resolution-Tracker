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
def clean_log(lines, goals, today):                                 # Takes parameters: lines (list of strings), goals (list of strings), today (string)
    today_dt, checkins, bad = date.fromisoformat(today), [], []     # Initializes today_dt as a date object, checkins as an empty list to store valid check-ins, and bad as an empty list to store line numbers of invalid entries

    for i, raw in enumerate(lines, 1):                              # Loops through each line in the input lines, enumerating them starting from 1 to keep track of line numbers for error reporting
        parts = [p.strip() for p in raw.split(",")]                 # Splits each line by commas and strips whitespace from each part, creating a list of parts for further processing
        if len(parts) != 2 or not all(parts):                       # Checks if the line has exactly two parts and that neither part is empty; if not, it adds the line number to the bad list and continues to the next line
            bad.append(i)                                           # Adds the line number to the bad list
            continue

        a, b = parts[0].lower(), parts[1].lower()                   # Converts both parts to lowercase for case-insensitive comparison
        if a == "undo":                                             # Checks if the first part is "undo", indicating that the user wants to remove a previous check-in for the specified resolution (b)
            idx = next((j for j in range(len(checkins) - 1, -1, -1) if checkins[j][1] == b), None) # Finds the index of the last check-in for the specified resolution (b) in the checkins list, searching backwards; if not found, idx will be None
            if b in goals and idx is not None:                      # If the resolution (b) is in the goals list and a corresponding check-in was found, it removes that check-in from the checkins list
                checkins.pop(idx)                                   # Removes the check-in at the found index from the checkins list
            else:
                bad.append(i)                                       # Adds the line number to the bad list if the resolution (b) is not in the goals list or if no corresponding check-in was found to undo
            continue

        dt = _parse_date(parts[0])                                  # Parses the first part of the line (the date string) into a date object using the _parse_date helper function; if parsing fails, dt will be None
        if b not in goals or dt is None or dt > today_dt:           # Checks if the resolution (b) is not in the goals list, if the date parsing failed (dt is None), or if the parsed date is in the future (greater than today); if any of these conditions are true, it adds the line number to the bad list and continues to the next line
            bad.append(i)                                           # Adds the line number to the bad list
            continue

        checkins.append((dt.isoformat(), b))                        # Appends a tuple containing the parsed date (in ISO format) and the resolution (b) to the checkins list, indicating a valid check-in entry

    return checkins, bad                                            # Returns a tuple containing the list of valid check-ins and the list of line numbers for invalid entries


def _parse_date(s):                                                 # Helper function to parse a date string into a date object. Returns None if the string is not a valid date.
    for sep, order in (("-", (0, 1, 2)), ("/", (2, 0, 1))):         # Loops through two possible date formats: "YYYY-MM-DD" (with "-" separator) and "DD/MM/YYYY" (with "/" separator), along with their corresponding order of year, month, and day indices
        if sep in s:                                                # Checks if the current separator is present in the input string (s); if so, it proceeds to split the string and validate the date format
            p = s.split(sep)                                        
            lens = [len(x) for x in p]                              # Creates a list of lengths for each part of the split date string to validate the expected format (e.g., 4-2-2 for "YYYY-MM-DD" and 1-1-4 for "DD/MM/YYYY")
            ok = (sep == "-" and lens == [4, 2, 2]) or (            # Checks if the date format is valid based on the separator and the lengths of the parts; for "-" separator, it expects lengths [4, 2, 2] (YYYY-MM-DD), and for "/" separator, it expects lengths [1, 1, 4] (D/M/YYYY)
                sep == "/" and len(p) == 3 and lens[2] == 4 and lens[0] in (1, 2) and lens[1] in (1, 2) # Validates that the "/" separator has exactly three parts, with the last part being 4 digits (year) and the first two parts being 1 or 2 digits (day and month)
            )
            if ok:                                                  # If the date format is valid, it attempts to create a date object using the parsed parts in the correct order (year, month, day) based on the specified order for the current separator
                try:
                    return date(int(p[order[0]]), int(p[order[1]]), int(p[order[2]])) # Creates a date object using the parsed year, month, and day values converted to integers; if successful, it returns the date object
                except ValueError:                                                    # Catches any ValueError that may occur during the creation of the date object (e.g., invalid day or month values) and continues to the next iteration of the loop to try the other date format
                    return None                                                       # Returns None if the date object creation fails
    return None                                                                       # Returns None if neither date format is valid, indicating that the input string (s) could not be parsed into a valid date object
                                

# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):                                    # Takes parameters: lines (list of strings), goals (list of strings), today (string)
    checkins, _ = clean_log(lines, goals, today)                    # Cleans the input log lines using the clean_log function, which returns a list of valid check-ins and a list of bad line numbers (the latter is ignored in this case)
    rows = []                                                       # Initializes an empty list to store the report rows for each resolution

    for res, goal in goals.items():                                 # Loops through each resolution and its corresponding goal in the goals dictionary
        days = days_done(checkins, res)                             # Calls the days_done function to calculate the number of unique days with check-ins for the current resolution (res)
        if goal == "daily":                                         # Checks if the goal for the current resolution is "daily"
            longest, current = freeze_streaks(checkins, res, today) # Calls the freeze_streaks function to calculate the longest and current streaks for daily check-ins, considering one freeze per calendar month
            unit = "days"                                           # Sets the unit of measurement for the streaks to "days" since the goal is daily
        else:
            longest, current = weekly_streaks(checkins, res, goal, today) # Calls the weekly_streaks function to calculate the longest and current streaks for weekly check-ins, based on the specified goal (number of check-ins per week)
            unit = "weeks"                                          # Sets the unit of measurement for the streaks to "weeks" since the goal is weekly
        rows.append((res, days, longest, current, unit))            # Appends a tuple containing the resolution, number of unique days, longest streak, current streak, and unit of measurement to the rows list for the report

    rows.sort(key=lambda row: (-row[1], row[0]))                    # Sorts the rows list in descending order based on the number of unique days (row[1]) and, in case of ties, sorts alphabetically by resolution name (row[0]) to ensure a consistent and organized report
    return rows                                                     # Returns the sorted list of report rows, each containing information about a resolution's check-in statistics, including the number of unique days, longest streak, current streak, and unit of measurement


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
