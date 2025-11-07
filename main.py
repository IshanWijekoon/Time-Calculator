def add_time(start, duration, day=None):
    # Split start time
    time, period = start.split()
    hours, minutes = map(int, time.split(':'))
    period = period.upper()

    # Convert start to 24-hour format
    if period == 'PM':
        hours += 12
    if hours == 12 and period == 'AM':
        hours = 0

    # Split duration
    add_hours, add_minutes = map(int, duration.split(':'))
    minutes += add_minutes
    hours += add_hours + minutes // 60
    minutes = minutes % 60

    # Count days later
    days_later = hours // 24
    hours = hours % 24

    # Convert back to 12-hour format
    period = 'AM' if hours < 12 else 'PM'
    hours = hours % 12
    if hours == 0:
        hours = 12

    # Handle day of the week
    if day:
        week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        day_index = week.index(day.capitalize())
        new_day = week[(day_index + days_later) % 7]
        day_str = f", {new_day}"
    else:
        day_str = ""

    # Handle next day info
    if days_later == 1:
        later = " (next day)"
    elif days_later > 1:
        later = f" ({days_later} days later)"
    else:
        later = ""

    new_time = f"{hours}:{minutes:02d} {period}{day_str}{later}"
    return new_time
