"""Parse cron expressions into structured components."""

from dataclasses import dataclass
from typing import List, Optional, Tuple
import re


@dataclass
class CronField:
    """A single cron field."""
    raw: str
    values: List[int]
    name: str
    
    def __repr__(self):
        return f"CronField({self.name}={self.raw})"


@dataclass
class CronSchedule:
    """Parsed cron schedule with next occurrence calculation."""
    minute: CronField
    hour: CronField
    day_of_month: CronField
    month: CronField
    day_of_week: CronField
    command: str = ""
    
    @property
    def fields(self):
        return [self.minute, self.hour, self.day_of_month, self.month, self.day_of_week]


class CronParser:
    """Parse cron expressions into CronSchedule objects."""
    
    MONTH_NAMES = {
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
        'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12,
    }
    DAY_NAMES = {
        'sun': 0, 'mon': 1, 'tue': 2, 'wed': 3, 'thu': 4, 'fri': 5, 'sat': 6,
    }
    
    FIELD_CONFIG = [
        ('minute', 0, 59),
        ('hour', 0, 23),
        ('day_of_month', 1, 31),
        ('month', 1, 12),
        ('day_of_week', 0, 6),
    ]
    
    def parse(self, expression: str) -> CronSchedule:
        """Parse a cron expression string."""
        parts = expression.strip().split()
        if len(parts) < 5:
            raise ValueError(f"Invalid cron expression: expected at least 5 fields, got {len(parts)}")
        
        command = " ".join(parts[5:]) if len(parts) > 5 else ""
        
        fields = []
        for i, (name, min_val, max_val) in enumerate(self.FIELD_CONFIG):
            field = CronField(
                raw=parts[i],
                values=self._parse_field(parts[i], min_val, max_val, name),
                name=name,
            )
            fields.append(field)
        
        return CronSchedule(
            minute=fields[0], hour=fields[1], day_of_month=fields[2],
            month=fields[3], day_of_week=fields[4], command=command,
        )
    
    def _parse_field(self, field_str: str, min_val: int, max_val: int, field_name: str) -> List[int]:
        """Parse a single cron field into a list of valid values."""
        values = set()
        
        for part in field_str.split(','):
            if part == '*':
                values.update(range(min_val, max_val + 1))
            elif '/' in part:
                base, step_str = part.split('/', 1)
                step = int(step_str)
                if base == '*':
                    start = min_val
                elif '-' in base:
                    start = int(base.split('-')[0])
                else:
                    start = int(base)
                values.update(range(start, max_val + 1, step))
            elif '-' in part:
                start_str, end_str = part.split('-', 1)
                start = self._resolve_name(start_str, field_name)
                end = self._resolve_name(end_str, field_name)
                values.update(range(start, end + 1))
            else:
                values.add(self._resolve_name(part, field_name))
        
        return sorted(v for v in values if min_val <= v <= max_val)
    
    def _resolve_name(self, value: str, field_name: str) -> int:
        """Resolve named values (month/day names) to integers."""
        lower = value.lower()
        if field_name == 'month' and lower in self.MONTH_NAMES:
            return self.MONTH_NAMES[lower]
        if field_name == 'day_of_week' and lower in self.DAY_NAMES:
            return self.DAY_NAMES[lower]
        if '#' in value:
            return int(value.replace('#', ''))
        return int(value)
