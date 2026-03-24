"""Convert cron expressions to human-readable descriptions."""

from typing import Optional
from .parser import CronParser, CronSchedule

parser = CronParser()


def humanize(expression: str, lang: str = "en") -> str:
    """Convert a cron expression to a human-readable string."""
    schedule = parser.parse(expression)
    
    parts = []
    
    # Minute
    if schedule.minute.raw == '*' and schedule.hour.raw == '*':
        parts.append("Every minute")
    elif schedule.minute.raw == '0' and schedule.hour.raw == '*':
        parts.append("Every hour, on the hour")
    elif schedule.minute.raw == '0' and schedule.hour.raw == '*/1':
        parts.append("Every hour, on the hour")
    else:
        minute_str = _format_values(schedule.minute.values, "minute")
        hour_str = _format_values(schedule.hour.values, "hour")
        parts.append(f"At {hour_str}, {minute_str}")
    
    # Day of month
    if schedule.day_of_month.raw not in ('*', ''):
        dom_str = _format_values(schedule.day_of_month.values, "day of month")
        parts.append(f"on {dom_str}")
    
    # Month
    if schedule.month.raw not in ('*', ''):
        month_names = ['', 'January', 'February', 'March', 'April', 'May', 'June',
                       'July', 'August', 'September', 'October', 'November', 'December']
        months = [month_names[m] for m in schedule.month.values if 1 <= m <= 12]
        parts.append(f"in {', '.join(months)}")
    
    # Day of week
    if schedule.day_of_week.raw not in ('*', ''):
        day_names = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        days = [day_names[d] for d in schedule.day_of_week.values if 0 <= d <= 6]
        parts.append(f"on {', '.join(days)}")
    
    # Command
    if schedule.command:
        parts.append(f"→ `{schedule.command}`")
    
    return " ".join(parts) if parts else expression


def _format_values(values: list, unit: str) -> str:
    """Format a list of values into a human-readable string."""
    if len(values) == 1:
        return f"{_ordinal(values[0])} {unit}" if unit != "minute" else f"{values[0]} {unit} past the hour"
    if len(values) <= 5:
        return f"{unit}s {', '.join(str(v) for v in values)}"
    return f"every {unit}"


def _ordinal(n: int) -> str:
    """Convert integer to ordinal string."""
    if 11 <= n <= 13:
        return f"{n}th"
    suffixes = {1: 'st', 2: 'nd', 3: 'rd'}
    return f"{n}{suffixes.get(n % 10, 'th')}"
