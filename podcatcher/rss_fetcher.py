"""RSS fetching utilities.

This module provides a small, testable function to download RSS feed XML as a
string. Designed as a seed implementation following the project's copilot
instructions: Python 3.11, type hints, Sphinx-style docstrings, and separated
from GUI code.
"""

from __future__ import annotations

from typing import Optional
import requests


def fetch_rss(url: str, timeout: Optional[int] = 10) -> str:
    """Download the RSS feed XML from ``url``.

    :param url: The URL of the RSS feed.
    :param timeout: Request timeout in seconds.
    :returns: The raw XML content as a string.
    :raises requests.RequestException: For network-related errors.
    """
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    return resp.text
