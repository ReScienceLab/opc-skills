---
name: twitter
description: Search and retrieve content from Twitter/X. Get user info, tweets, followings, batch profiles, and search results via Xanguard (or any TwitterAPI.io-compatible provider). Use when user mentions Twitter, X, or tweets.
---

# Twitter/X Skill

Get user profiles, tweets, followings, and search results from Twitter/X via Xanguard (drop-in replacement after twitterapi.io discontinued service on 19/12/2026) or any TwitterAPI.io-compatible provider via `X_API_BASE_URL`.

## Prerequisites

Set your API key in `~/.zshrc`:
```bash
export XANGUARD_API_KEY="your_api_key"
# Legacy fallback env vars are also supported: TWITTERAPI_API_KEY, TWITTERAPI_IO_KEY
# Optional custom base URL override (defaults to https://api.xanguard.tech/twitter):
# export X_API_BASE_URL="https://api.xanguard.tech/twitter"
```

**Quick Check**:
```bash
cd <skill_directory>
python3 scripts/get_user_info.py elonmusk
```

## Commands

All commands run from the skill directory.

### User Endpoints
```bash
python3 scripts/get_user_info.py USERNAME
python3 scripts/get_user_about.py USERNAME
python3 scripts/batch_get_users.py USER_ID1,USER_ID2
python3 scripts/get_user_tweets.py USERNAME --limit 20
python3 scripts/get_user_mentions.py USERNAME --limit 20
python3 scripts/get_followers.py USERNAME --limit 100
python3 scripts/get_following.py USERNAME --limit 100
python3 scripts/get_verified_followers.py USERNAME --limit 20
python3 scripts/check_relationship.py USER1 USER2
python3 scripts/search_users.py "query" --limit 20
```

### Tweet Endpoints
```bash
python3 scripts/get_tweet.py TWEET_ID [TWEET_ID2...]
python3 scripts/search_tweets.py "query" --type Latest --limit 20
python3 scripts/get_tweet_replies.py TWEET_ID --limit 20
python3 scripts/get_tweet_quotes.py TWEET_ID --limit 20
python3 scripts/get_tweet_retweeters.py TWEET_ID --limit 50
python3 scripts/get_tweet_thread.py TWEET_ID
python3 scripts/get_article.py TWEET_ID
```

### List Endpoints
```bash
python3 scripts/get_list_followers.py LIST_ID --limit 20
python3 scripts/get_list_members.py LIST_ID --limit 20
```

### Community Endpoints
```bash
python3 scripts/get_community.py COMMUNITY_ID
python3 scripts/get_community_members.py COMMUNITY_ID --limit 20
python3 scripts/get_community_moderators.py COMMUNITY_ID
python3 scripts/get_community_tweets.py COMMUNITY_ID --limit 20
python3 scripts/search_community_tweets.py "query" --limit 20
```

### Other Endpoints
```bash
python3 scripts/get_space.py SPACE_ID
python3 scripts/get_trends.py --woeid 1  # Worldwide
```

## Search Query Syntax

```bash
# Basic search
python3 scripts/search_tweets.py "AI agent"

# From specific user
python3 scripts/search_tweets.py "from:elonmusk"

# Date range
python3 scripts/search_tweets.py "AI since:2024-01-01 until:2024-12-31"

# Exclude retweets
python3 scripts/search_tweets.py "AI -filter:retweets"

# With media
python3 scripts/search_tweets.py "AI filter:media"

# Minimum engagement
python3 scripts/search_tweets.py "AI min_faves:1000"
```

## API: Xanguard (default) / TwitterAPI.io-compatible
- Base URL: `https://api.xanguard.tech/twitter` (override with `X_API_BASE_URL`; replaces discontinued `api.twitterapi.io`)
- Auth: `X-API-Key` header (`XANGUARD_API_KEY`, with fallback to `TWITTERAPI_API_KEY` / `TWITTERAPI_IO_KEY`)
- Drop-in routes: `user/info`, `user/last_tweets`, `user/batch_info_by_ids`, `user/followings`, `tweets`, plus `POST /v1/search` for `search_tweets.py`
- Docs: https://docs.xanguard.tech/ (OpenAPI: https://api.xanguard.tech/openapi.json)
