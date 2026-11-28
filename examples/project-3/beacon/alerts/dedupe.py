"""Suppression of repeats: at most one alert per (rule, device) within a cooldown."""
from __future__ import annotations


class Deduper:
    """Remember when each (rule, device) last alerted and refuse repeats inside ``cooldown_s``."""

    def __init__(self, cooldown_s: float) -> None:
        self.cooldown_s = cooldown_s
        self._last: dict[tuple[str, str], float] = {}
        self.suppressed = 0

    def allow(self, rule: str, device_id: str, now: float) -> bool:
        """Return True and start a new cooldown if the pair may alert at ``now``; otherwise count a suppression."""
        key = (rule, device_id)
        last = self._last.get(key)
        if last is not None and now - last < self.cooldown_s:
            self.suppressed += 1
            return False
        self._last[key] = now
        return True
