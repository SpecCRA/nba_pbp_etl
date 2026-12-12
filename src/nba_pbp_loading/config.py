"""Project settings.

One place for every value that can change between environments: data directory
locations, source URLs (season schedule and game play-by-play), request timeouts and
log level. Values are read from environment variables (prefixed ``NBA_PBP_``) or a
local ``.env`` file, so the pipeline never hard-codes paths or URLs.

What to load (seasons, dates) is not set here; that comes from ``run.toml``
(see ``params``).
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="NBA_PBP_", env_file=".env", extra="ignore")

    data_dir: Path = Path("data")

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"
