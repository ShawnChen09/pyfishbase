"""Batch-resolve fish names against FishBase and attach species, ecology and diet data."""

from .main import query_fishbase

__all__ = ["query_fishbase"]
