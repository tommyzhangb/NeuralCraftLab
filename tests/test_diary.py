"""Quick sanity check for diary helpers."""
from datetime import datetime

from nightlyspark.diary import Entry, Mood


def test_entry_summary() -> None:
    mood = Mood(label="steady", intensity=7)
    entry = Entry(
        timestamp=datetime(2022, 5, 14, 22, 0),
        mood=mood,
        highlights=["Read for 30 minutes"],
        lowlights=["Skipped coding sprint"],
        spark_line="Drafted a simpler tracker idea",
    )
    summary = entry.summarize()
    assert "Mood" in summary
    assert "Highlights" in summary
