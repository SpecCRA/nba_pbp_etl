"""Tests for the completeness check (``validate``).

Given an expected schedule and loaded data with one missing game, one unexpected game,
one empty game, one score mismatch and one game with too few periods, each mismatch is
reported exactly once and written to the CSV. A complete set reports no mismatches.
"""
