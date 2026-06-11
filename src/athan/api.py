"""Fetch prayer times from the Aladhan API."""

import requests
from datetime import datetime


ALADHAN_BASE = "https://api.aladhan.com/v1"

PRAYER_NAMES = ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]


def get_prayer_times(city: str, country: str = "US", method: int = 2) -> dict:
    """
    Fetch today's prayer times for a given city.

    Args:
        city: City name (e.g. "San Diego")
        country: Country code (default "US")
        method: Calculation method (default 2 = ISNA)

    Returns:
        dict of prayer name -> time string (HH:MM)
    """
    today = datetime.now().strftime("%d-%m-%Y")
    url = f"{ALADHAN_BASE}/timingsByCity/{today}"
    params = {
        "city": city,
        "country": country,
        "method": method,
    }

    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()

    data = resp.json()
    timings = data["data"]["timings"]

    return {name: timings[name][:5] for name in PRAYER_NAMES}


def parse_time(time_str: str) -> datetime:
    """Convert HH:MM string to today's datetime."""
    now = datetime.now()
    t = datetime.strptime(time_str, "%H:%M")
    return now.replace(hour=t.hour, minute=t.minute, second=0, microsecond=0)


def get_next_prayer(times: dict) -> tuple[str, str, str]:
    """
    Find the next upcoming prayer.

    Returns:
        (prayer_name, time_str, countdown_str)
    """
    now = datetime.now()

    for name in PRAYER_NAMES:
        prayer_dt = parse_time(times[name])
        if prayer_dt > now:
            delta = prayer_dt - now
            hours, remainder = divmod(int(delta.total_seconds()), 3600)
            minutes = remainder // 60
            if hours > 0:
                countdown = f"{hours}h {minutes}m"
            else:
                countdown = f"{minutes}m"
            return name, times[name], countdown

    # all prayers passed, next is Fajr tomorrow
    return "Fajr (tomorrow)", times["Fajr"], "—"
