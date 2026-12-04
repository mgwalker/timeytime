from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def get_week_dates(past=0):
    start_of_week = (
        datetime.now()
        .astimezone(ZoneInfo("America/Chicago"))
        .replace(hour=0, minute=0, second=0, microsecond=0)
    )

    start_of_week -= timedelta(weeks=past)

    """
    Monday = 0
    This code makes the date range for a given time period
    Saturday to Friday. This should be configurable, but it's
    not yet.
    """
    start_of_week -= timedelta(days=start_of_week.weekday() + 2)
    end_of_week = start_of_week + timedelta(days=7)
    return (start_of_week, end_of_week)


def get_tz_entry(entry):
    """
    Mutate the entry to have timezone-aware start and end times
    along with a human-formatted duration.
    """
    entry.start_time = get_entry_start_time(entry)
    entry.end_time = get_entry_end_time(entry)
    entry.duration = get_entry_duration(entry)
    return entry


def get_entry_start_time(entry):
    if entry.start_time and entry.client.timezone:
        return entry.start_time.astimezone(ZoneInfo(entry.client.timezone))
    return entry.start_time


def get_entry_end_time(entry):
    if entry.end_time and entry.client.timezone:
        return entry.end_time.astimezone(ZoneInfo(entry.client.timezone))
    return entry.end_time


def seconds_to_duration(seconds):
    hours = int(seconds / 3600)
    seconds -= hours * 3600
    minutes = int(seconds / 60)

    if hours:
        return f"{hours}h {minutes:02d}m"
    return f"{minutes} minutes"


def get_entry_seconds(entry):
    end = (
        entry.end_time
        if entry.end_time
        else datetime.now(tz=ZoneInfo(entry.client.timezone))
    )
    return (end - entry.start_time).total_seconds()


def get_entry_duration(entry):
    return seconds_to_duration(get_entry_seconds(entry))
