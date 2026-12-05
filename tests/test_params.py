"""Tests for run parameters (``params``).

A valid ``run.toml`` parses with the expected defaults. Each rule fails with a clear
message: bad season format, empty ``seasons``, ``start_date`` after ``end_date``, and a
date outside the chosen seasons.
"""
