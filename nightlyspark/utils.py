"""Utility helpers for NightlySpark."""
from datetime import datetime


def pretty_timestamp(dt: datetime) -> str:
    return dt.strftime("%b %d %Y, %H:%M")


def wrap_text(lines, width=72):
    trimmed = []
    for line in lines:
        trimmed.append(line[:width])
    return trimmed
