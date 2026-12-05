"""Transform stage: turn raw JSON into clean tables.

Reads files from the raw zone and flattens the nested play-by-play events into rows
(one row per event). It renames fields to consistent column names, casts each column
to its proper type, converts blank values to nulls and adds identifying columns such as
game ID and season. This stage only works on local files and never calls the source.
"""
