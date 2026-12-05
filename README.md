# nba-pbp-loading

Pipeline that extracts NBA play-by-play data, normalizes it, and loads it into DuckDB.

## Usage

1. Edit `run.toml` to choose seasons, season types and an optional date range.
2. Download and store the season schedules (once): `uv run python -m nba_pbp_loading.schedule`
3. Load play-by-play for the scheduled games: `uv run python -m nba_pbp_loading`
4. Review the validation summary in the log and `data/processed/validation_<timestamp>.csv`.
   Exit code 2 means some games are missing or don't match the schedule.


## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                      # create .venv and install deps
cp .env.example .env         # optional: override settings
uv run pre-commit install    # optional: lint on commit
```

## Layout

| Path | Purpose |
| --- | --- |
| `run.toml` | Run parameters: seasons, season types, date range |
| `src/nba_pbp_loading/__main__.py` | Main run: load scheduled games, then validate |
| `src/nba_pbp_loading/params.py` | Run parameters and their rules |
| `src/nba_pbp_loading/schedule.py` | One-time schedule download, storage and reading |
| `src/nba_pbp_loading/validate.py` | Compare loaded data with the schedule |
| `src/nba_pbp_loading/config.py` | Environment settings (paths, URLs) |
| `src/nba_pbp_loading/pipeline/extract.py` | Extract |
| `src/nba_pbp_loading/pipeline/transform.py` | Transform |
| `src/nba_pbp_loading/pipeline/load.py` | Load |
| `src/nba_pbp_loading/pipeline/run.py` | Loop over scheduled games through extract → transform → load |
| `data/` | Raw/processed data (git-ignored) |

## Development

```bash
uv run pytest
uv run ruff check . && uv run ruff format .
uv run mypy
```
