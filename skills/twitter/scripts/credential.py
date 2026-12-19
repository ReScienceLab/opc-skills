#!/usr/bin/env python3
"""Pair each Twitter API host with its own credential."""
import os

PROVIDERS = {
    "twitterapi.io": ("https://api.twitterapi.io/twitter", "TWITTERAPI_API_KEY"),
    "blipbird": ("https://api.blipbird.com/twitter", "BLIPBIRD_API_KEY"),
}


def twitter_provider() -> str:
    provider = os.environ.get("TWITTER_PROVIDER", "twitterapi.io")
    if provider not in PROVIDERS:
        raise SystemExit("error: TWITTER_PROVIDER must be twitterapi.io or blipbird")
    return provider


def get_twitter_api_key() -> str | None:
    """Read only the selected provider's key."""
    return os.environ.get(PROVIDERS[twitter_provider()][1])


def has_twitter_key() -> bool:
    """Check if API key is available."""
    return bool(get_twitter_api_key())
