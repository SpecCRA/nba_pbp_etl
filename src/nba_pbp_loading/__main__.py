"""Main run: load play-by-play for every scheduled game, then validate.

Usage::

    uv run python -m nba_pbp_loading [path/to/run.toml]   # defaults to run.toml

Steps:

1. Load and validate run parameters from the config file (see ``params``).
2. Read the stored schedule for the chosen seasons, filtered by season type and date
   range (see ``schedule``). If a season's schedule hasn't been stored, stop and say
   to run ``python -m nba_pbp_loading.schedule`` first. Schedules are never
   downloaded here.
3. Run extract -> transform -> load for each scheduled game (see ``pipeline``).
4. Compare the loaded data with the schedule and log every mismatch (see ``validate``).

Exit codes:
    0  run completed with no mismatches
    1  config file missing or invalid, or schedule not stored
    2  run finished but validation found mismatches
"""
