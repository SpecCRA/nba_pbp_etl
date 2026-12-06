"""Extract stage: get raw play-by-play from the source.

Downloads the play-by-play for each game the main run passes in, which come from the
stored schedule (see ``schedule``), so no game discovery happens here. Each response
is saved unchanged in the raw zone (``data/raw``). Games already downloaded are
skipped unless ``overwrite`` is set, so an interrupted run can resume without
repeating requests. Nothing is cleaned or reshaped here; the raw files are the record
of what the source returned.
"""

from pathlib import Path

import polars as pl
from nba_api.stats.endpoints import PlayByPlayV3, ScheduleLeagueV2

from nba_pbp_loading.config import Settings
from nba_pbp_loading.params import check_game_id, check_season
from nba_pbp_loading.storage import raw_pbp_path, save_raw


def gather_schedule(season: str) -> pl.DataFrame:
    season = check_season(season)
    endpoint = ScheduleLeagueV2(league_id="00", season=season)
    df = endpoint.season_games.get_data_frame()
    return pl.from_pandas(df)


def get_game_pbp(game_id: str, settings: Settings) -> Path:
    check_game_id(game_id)
    save_path = raw_pbp_path(game_id, settings)
    json_output = PlayByPlayV3(game_id=game_id).get_json()
    save_raw(json_output, save_path)
    return Path
