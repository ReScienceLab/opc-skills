---
name: twitter
description: Search and retrieve content from Twitter/X. Get user info, tweets, replies, followers, communities and trends with an explicitly configured provider. Use when user mentions Twitter, X, or tweets.
---

# Twitter/X Skill

Search Twitter/X and read profiles, posts, replies, followers, communities and trends. Available commands depend on the provider.

## Prerequisites

[TwitterAPI.io discontinued its API](https://twitterapi.io/) on December 19, 2026.
The original configuration uses `TWITTERAPI_API_KEY` and can return HTTP 410.
To use compatible read endpoints, select the provider explicitly and set a new
key in your environment. Never reuse the previous provider's key.

```bash
export TWITTER_PROVIDER=blipbird
export BLIPBIRD_API_KEY="your_new_api_key"
```

This sends queries to `https://api.blipbird.com/twitter`. Test keys return
sample data. Live reads can incur charges. See the [endpoint compatibility table](https://blipbird.com/docs/twitterapi-io).
The commands `get_space.py`, `get_user_about.py` and `search_community_tweets.py`
are unavailable with this provider. Use `get_community_tweets.py` for one community.
There is no automatic failover. Unset `TWITTER_PROVIDER` to restore the original routing.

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
