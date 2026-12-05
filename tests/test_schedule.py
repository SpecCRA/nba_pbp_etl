"""Tests for season schedules (``schedule``).

Cleaning a sample schedule response produces one row per final game with the expected
columns. Games that aren't final are left out. Reading the stored schedule filters by
season type and date range, and fails with a message naming the season when a
schedule hasn't been stored.
"""
