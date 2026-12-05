"""Pipeline stages, run for each game in the stored schedule.

Each stage handles one game and reads the previous stage's output:

1. ``extract``: download the game's raw play-by-play JSON into ``data/raw``.
2. ``transform``: clean the raw JSON into typed tables.
3. ``load``: write the cleaned tables to the storage layer.

``run`` loops over the scheduled games and sends each one through the three stages,
with progress logging, skipping of games already loaded and per-game error handling.

The stages are kept separate so each can be re-run on its own. For example, the
transform can be fixed and re-run from the saved raw files without downloading again.
"""
