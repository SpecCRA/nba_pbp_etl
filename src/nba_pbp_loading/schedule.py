"""Season schedules: one-time download, storage and reading.

Usage (run once, before the main run)::

    uv run python -m nba_pbp_loading.schedule [path/to/run.toml]

For each season in the run parameters:

1. Download the season's schedule and save the response unchanged to
   ``data/raw/schedules/<season>.json``. Seasons already saved are skipped unless
   ``overwrite`` is set.
2. Clean it into one row per game (game_id, season, season_type, game_date,
   home_team, away_team, home_score, away_score, status) and store it under
   ``data/processed/schedule/season=<season>/``.
3. Leave out games that aren't final (postponed or not yet played) and log how many
   were left out per season, so validation doesn't report them as missing.

Also provides reading of the stored schedule, filtered by the run's season types and
date range. The main run uses it to decide which games to load, and validation uses it
as the list of expected games. Reading fails with a message naming the season if a
schedule hasn't been stored.
"""
