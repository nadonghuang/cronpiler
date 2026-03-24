"""Visualize cron schedules as text-based timeline."""

from .parser import CronParser


def visualize(expression: str, hours: int = 24) -> str:
    """Generate a text-based timeline visualization of a cron schedule."""
    schedule = CronParser().parse(expression)
    
    lines = []
    lines.append(f"Schedule: {expression}")
    lines.append(f"Human:   {schedule.minute.raw} minute(s) | {schedule.hour.raw} hour(s)")
    lines.append("")
    
    # Hour timeline
    lines.append("Hour Timeline (00:00 - 23:00):")
    lines.append("  " + "".join(f"{h:02d}" for h in range(hours)))
    lines.append("  " + "─" * hours * 2)
    
    # Show active hours
    active = set()
    for h in schedule.hour.values:
        if 0 <= h < hours:
            active.add(h)
    
    marker = ""
    for h in range(hours):
        marker += "● " if h in active else "· "
    
    lines.append("  " + marker.rstrip())
    lines.append("")
    
    # Show next N occurrences (simplified)
    lines.append("Summary:")
    lines.append(f"  Active hours:    {len(active)} / {hours}")
    lines.append(f"  Active minutes:  {len(schedule.minute.values)}")
    lines.append(f"  Active days:     {len(schedule.day_of_month.values)}")
    lines.append(f"  Active months:   {len(schedule.month.values)}")
    lines.append(f"  Active weekdays: {len(schedule.day_of_week.values)}")
    
    return "\n".join(lines)
