"""NBA play-by-play loading pipeline.

Loads play-by-play data for whole NBA seasons, cleans it into tables and checks that
nothing is missing. Both entry points read their parameters from ``run.toml``.

1. ``python -m nba_pbp_loading.schedule``: run once first. Downloads each chosen
   season's schedule and stores it (see ``schedule``).
2. ``python -m nba_pbp_loading``: the main run. Reads the stored schedule to decide
   which games to load, then runs extract -> transform -> load for each one
   (see ``pipeline``).
3. Validation, at the end of the main run: compares the loaded data with the stored
   schedule and logs every mismatch (see ``validate``).
"""
