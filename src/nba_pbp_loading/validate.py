"""Completeness check: compare loaded play-by-play with the stored schedule.

Runs at the end of the main run, or on its own without reloading anything::

    uv run python -m nba_pbp_loading.validate [path/to/run.toml]

Mismatches checked for each game in the filtered schedule:

- Missing: scheduled, but no play-by-play was loaded.
- Unexpected: play-by-play was loaded, but the game isn't in the filtered schedule.
- Empty or short: no events, or fewer than a set minimum.
- Score: the final score from the last event doesn't match the schedule.
- Periods: the last period is below 4.

Each mismatch is logged as a WARNING, and an INFO summary is logged per season
(expected, loaded and the count of each mismatch type). All mismatches are also
written to ``data/processed/validation_<timestamp>.csv`` (game_id, season, check,
expected, actual) for later review. Any mismatch makes the main run exit with code 2.
"""
