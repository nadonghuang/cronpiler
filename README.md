# cronpiler ⏰

Parse cron expressions and generate human-readable descriptions + text-based visualizations.

## Features

- **Cron Parsing** — Full support for standard cron expressions (5-field + optional command)
- **Humanization** — Convert cron to natural language descriptions
- **Visualization** — Text-based timeline of active hours
- **Named Values** — Support for month names (JAN-DEC) and day names (SUN-SAT)
- **Zero Dependencies** — Pure Python

## Installation

```bash
pip install git+https://github.com/nadonghuang/cronpiler.git
```

## Quick Start

```python
from cronpiler import humanize, visualize

# Human-readable
print(humanize("0 9 * * 1-5"))
# "At 9th hour, 0 minutes past the hour on Monday, Tuesday, Wednesday, Thursday, Friday"

print(humanize("*/15 * * * *"))
# "Every minute"

print(humanize("0 0 1 * * /usr/bin/backup"))
# "At 0th hour, 0 minutes past the hour on 1 day of month → `/usr/bin/backup`"

# Visualize
print(visualize("0 9,12,18 * * 1-5"))
```

## License

MIT © nadonghuang
