#!/usr/bin/env python3
"""
Twitter/X API credential management.
Reads from environment: XANGUARD_API_KEY (or legacy TWITTERAPI_API_KEY / TWITTERAPI_IO_KEY)
"""
import os


def get_twitter_api_key() -> str | None:
    """Get Xanguard (or legacy TwitterAPI.io-compatible) API key"""
    return (
        os.environ.get("XANGUARD_API_KEY")
        or os.environ.get("TWITTERAPI_API_KEY")
        or os.environ.get("TWITTERAPI_IO_KEY")
    )


def has_twitter_key() -> bool:
    """Check if API key is available"""
    return get_twitter_api_key() is not None
