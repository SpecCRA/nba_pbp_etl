"""Run parameters read from ``run.toml``.

Defines what a run covers and checks the values before any work starts:

- ``seasons`` (required): at least one season formatted ``YYYY-YY`` where the second
  year follows the first (e.g. ``2023-24``). Duplicates are removed and the list is sorted.
- ``season_types``: any of ``"Regular Season"``, ``"Playoffs"``. Defaults to both.
- ``start_date`` / ``end_date`` (optional): narrow the games in the chosen seasons.
  ``start_date`` must not be after ``end_date``, and each date must fall within one of
  the chosen seasons (Oct 1 of the start year to Jun 30 of the next year).
- ``overwrite``: re-download schedules and games that are already stored. Default false.

Invalid values stop the run with a message naming the bad field. These parameters are
kept separate from ``config.Settings``, which holds environment values (paths, URLs,
timeouts) that don't change between runs.
"""

import re
import tomllib
from pathlib import Path
from typing import Annotated

from pydantic import AfterValidator, BaseModel, Field

_SEASON_RE = re.compile(r"\d{4}-\d{2}")
_GAME_ID_RE = re.compile(r"\d{10}")


def check_season(season: str) -> str:  # step 1
    if not _SEASON_RE.fullmatch(season):
        raise ValueError(f'season value must look like "DDDD-DD" (e.g. "2023-24"), got {season!r}')

    start, end = int(season[:4]), int(season[5:])
    if end != (start + 1) % 100:
        raise ValueError(
            f'season {season!r}: second year must follow the first year (e.g. "2023-24")'
        )
    return season


def check_game_id(game_id: str) -> str:
    if not _GAME_ID_RE.fullmatch(game_id):
        raise ValueError(f"game_id must be 10 digits, got {game_id!r}")
    return game_id


Season = Annotated[str, AfterValidator(check_season)]


class RunParams(BaseModel):  # step 2
    seasons: Annotated[list[Season], Field(min_length=1)]


def load_params(path: Path) -> RunParams:  # step 3
    ...
