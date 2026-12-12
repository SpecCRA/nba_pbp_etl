"""Logging setup.

Configures one consistent log format and level for the whole project. The CLI calls
this once at startup, and each module then logs through ``logging.getLogger(__name__)``.
"""

import logging
