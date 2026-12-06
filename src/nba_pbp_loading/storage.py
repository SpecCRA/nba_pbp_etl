"""Raw-zone file locations and safe writing.

The one place that decides where raw files live (``raw_pbp_path``) and how
they are written (``save_raw``). Used by extract, transform, run and schedule.
"""

from pathlib import Path

from nba_pbp_loading.config import Settings


def raw_pbp_path(game_id: str, settings: Settings) -> Path:
    return settings.raw_dir / f"pbp_{game_id}.json"


def save_raw(text: str, path: Path) -> None:
    """
    Log a status message
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)
