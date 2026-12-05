"""Project settings.

One place for every value that can change between environments: data directory
locations, source URLs (season schedule and game play-by-play), request timeouts and
log level. Values are read from environment variables (prefixed ``NBA_PBP_``) or a
local ``.env`` file, so the pipeline never hard-codes paths or URLs.

What to load (seasons, dates) is not set here; that comes from ``run.toml``
(see ``params``).
"""
