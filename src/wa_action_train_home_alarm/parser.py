"""Time reply parser for the `train_home_alarm` action."""

from __future__ import annotations

import re
from datetime import time

_CLOCK_24H_PATTERN = re.compile(r"(\d{1,2}):(\d{2})")
_COMPACT_24H_PATTERN = re.compile(r"(\d{2})(\d{2})")
_CLOCK_12H_PATTERN = re.compile(r"(\d{1,2})(?::(\d{2}))?\s*(am|pm)", re.IGNORECASE)


def parse_alarm_time(text: str) -> time | None:
  """Parse a user-replied time string (`17:30`, `1730`, `5:30pm`, `5 pm`), or None if invalid."""
  stripped = text.strip()
  if not stripped:
    return None

  match_12h = _CLOCK_12H_PATTERN.fullmatch(stripped)
  if match_12h is not None:
    hour = int(match_12h.group(1))
    minute = int(match_12h.group(2)) if match_12h.group(2) is not None else 0
    meridiem = match_12h.group(3).lower()
    if hour < 1 or hour > 12 or minute > 59:
      return None
    if meridiem == "am":
      hour = 0 if hour == 12 else hour
    else:
      hour = 12 if hour == 12 else hour + 12
    return time(hour, minute)

  match_24h = _CLOCK_24H_PATTERN.fullmatch(stripped)
  if match_24h is not None:
    hour, minute = int(match_24h.group(1)), int(match_24h.group(2))
    if hour > 23 or minute > 59:
      return None
    return time(hour, minute)

  match_compact = _COMPACT_24H_PATTERN.fullmatch(stripped)
  if match_compact is not None:
    hour, minute = int(match_compact.group(1)), int(match_compact.group(2))
    if hour > 23 or minute > 59:
      return None
    return time(hour, minute)

  return None
