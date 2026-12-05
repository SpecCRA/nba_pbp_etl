"""Extract stage: get raw play-by-play from the source.

Downloads the play-by-play for each game the main run passes in, which come from the
stored schedule (see ``schedule``), so no game discovery happens here. Each response
is saved unchanged in the raw zone (``data/raw``). Games already downloaded are
skipped unless ``overwrite`` is set, so an interrupted run can resume without
repeating requests. Nothing is cleaned or reshaped here; the raw files are the record
of what the source returned.
"""

import polars as pl
from nba_api.stats.endpoints import PlayByPlayV3, ScheduleLeagueV2
from pandas import DataFrame

from nba_pbp_loading.params import check_season


def gather_schedule(season: str) -> pl.DataFrame:
    season = check_season(season)
    endpoint = ScheduleLeagueV2(league_id="00", season=season)
    return pl.from_pandas(endpoint.season_games.get_data_frame()[0])


def get_pbp(game_id: str, league_id: str = "00"):
    # TODO Validate game ID
    endpoint = PlayByPlayV3(game_id=game_id)
    return pl.from_pandas(endpoint.get_data_frames()[0])
