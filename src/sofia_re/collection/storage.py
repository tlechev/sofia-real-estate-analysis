"""This module contains utility functions for generating timestamps and building filenames for raw data storage."""

from datetime import datetime, timezone

from sofia_re.config import CITY, DEALS, PROPERTY_TYPE, ROOMS


def make_timestamp(now: datetime | None = None) -> str:
    """Return a timestamp string in the format:
    YYYYMMDDTHHMMSSZ e.g., 20231015T143045Z."""

    if now is None:
        now = datetime.now(timezone.utc)
    return now.strftime("%Y%m%dT%H%M%SZ")


def build_raw_filename(deal: str, timestamp: str, rooms: int | None = None, neighbourhood: str | None = None) -> str:
    """Build a filename for a raw API response.

    If rooms or neighbourhood is None, "all" is used in the name.

    Raises:
        ValueError: If deal is not in DEALS or rooms is not in ROOMS.
    """

    if deal not in DEALS:
        raise ValueError(f"Invalid deal type: {deal}. Must be one of {DEALS}.")
    
    if rooms is not None and rooms not in ROOMS:
        raise ValueError(f"Invalid number of rooms: {rooms}. Must be one of {ROOMS}.")

    if neighbourhood is None:
        neighbourhood = "all"

    if rooms is None:
        rooms = "all"

    filename = f"{deal}_{PROPERTY_TYPE}_{CITY}_{neighbourhood}_rooms-{rooms}_{timestamp}.json"
    
    return filename