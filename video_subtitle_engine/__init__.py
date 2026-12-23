"""
Module 2: Video and subtitle engine
fetches , normalizes and segments timestamped youtube captions.
"""

from .caption_fetcher import YouTubeCaptionFetcher

__all__ = ["YouTubeCaptionFetcher"]