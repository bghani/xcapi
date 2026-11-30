"""
xcapi: A command-line and programmatic downloader for the Xeno-canto API.

This package provides tools to search, download, and organize animal sounds
from the Xeno-canto database (https://xeno-canto.org).
"""

__version__ = "0.6.0"  # also bump in pyproject.toml on each release
__author__ = "xcapi contributors"
__license__ = "MIT"

from xcapi.query import QueryBuilder
from xcapi.client import XenoCantoClient
from xcapi.downloader import Downloader

__all__ = ["QueryBuilder", "XenoCantoClient", "Downloader"]
