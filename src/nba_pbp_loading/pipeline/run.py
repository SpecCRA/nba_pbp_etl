"""Run the pipeline over every game in the stored schedule.

The main run (``__main__``) passes in the game IDs from the stored schedule, already
filtered by season type and date range. This module loops over them, sending each game
through extract -> transform -> load before moving on to the next one, so a run that
stops partway keeps every game finished so far.

For each game:

- Skip it if it is already loaded, unless ``overwrite`` is set. This lets an
  interrupted run be restarted without repeating work.
- Otherwise run ``extract`` (download and save the raw play-by-play), ``transform``
  (clean it into typed rows) and ``load`` (write the rows to storage).
- Log progress as ``n/total``.
- If any step fails, log the error and move on to the next game. Failed games are not
  retried here; they show up as Missing when the run is validated against the schedule.
- Pause briefly before the next request to avoid being throttled by the NBA stats site.
  Retrying a single failed request is handled inside ``extract``.

When the loop ends, a summary of loaded, skipped and failed games is logged and
returned to the caller.
"""
