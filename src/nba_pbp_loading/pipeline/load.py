"""Load stage: store the cleaned tables.

Writes the output of the transform stage to the storage layer, which lives under
``data/processed``. Loads are idempotent: reloading a game or season replaces its
existing rows instead of adding duplicates, so any part of the pipeline can be
re-run safely.
"""
