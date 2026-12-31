---
name: groundsocial
description: Search and read public social data from 80+ platforms (Reddit, X, TikTok, Instagram, YouTube, LinkedIn, Bluesky, Hacker News, Threads, Product Hunt, App Store and more) through the Groundsocial API. Posts, comments, profiles, transcripts and search results as JSON. Use when the user wants social listening, market research, lead finding, competitor monitoring, or data from a social platform that the reddit or twitter skills don't cover.
---

# Groundsocial Skill

One API key and one credit balance for public posts, comments, profiles, transcripts and search across 80+ platforms. Responses keep each platform's own JSON shape (Reddit Things and Listings, X API v2 objects, YouTube Data API resources).

One script, standard library only: `scripts/gs.py`. It reads the live catalogue at `https://api.groundsocial.dev/v1/platforms`, so new endpoints work without updating the skill.

## Prerequisites

```bash
export GROUNDSOCIAL_API_KEY="your_api_key"
```

Get a key at https://groundsocial.dev/app/sign-in (100 free credits, no card). Listing platforms and endpoints is free and needs no key.

**Quick Check**:
```bash
cd <skill_directory>
python3 scripts/gs.py platforms
python3 scripts/gs.py call hackernews.search.stories q="mcp server" hitsPerPage=3 --fields hits.title,hits.points
```

## Commands

All commands run from the skill directory.

### Find what you can call (free)
```bash
python3 scripts/gs.py platforms                    # id, status, endpoint count
python3 scripts/gs.py endpoints reddit             # endpoint ids, credit cost, inputs
python3 scripts/gs.py endpoints tiktok --grep search
```

### Call an endpoint
```bash
python3 scripts/gs.py call <endpoint_id> key=value [key=value ...] [--fields a.b,c.d]
```

Path inputs (`{name}`, `{id}`, `{username}`) and query inputs are both passed as `key=value`. `--fields` prints only the dotted paths you list and maps over lists, which keeps output small for the agent's context. Credits charged and remaining go to stderr.

## Usage Examples

### Reddit: what people ask for in a niche
```bash
python3 scripts/gs.py call reddit.search.posts q="looking for a tool" subreddit=SaaS sort=new limit=10 \
  --fields data.children.data.title,data.children.data.permalink
python3 scripts/gs.py call reddit.subreddit.posts name=python sort=top t=week limit=10 \
  --fields data.children.data.title,data.children.data.score
python3 scripts/gs.py call reddit.post.get id=1ys07bv          # post with its full comment tree
```

### X: profiles and recent posts
```bash
python3 scripts/gs.py call x.user.get username=jack --fields data.public_metrics
python3 scripts/gs.py call x.user.tweets username=jack --fields data.text,data.public_metrics.like_count
python3 scripts/gs.py call x.tweet.thread id=<tweet_id>
```

### TikTok and YouTube: content research
```bash
python3 scripts/gs.py call tiktok.search.videos q="notion templates" --fields itemList.desc,itemList.stats.playCount
python3 scripts/gs.py call tiktok.video.comments id=<video_id>
python3 scripts/gs.py call youtube.video.transcript id=dQw4w9WgXcQ --fields text
python3 scripts/gs.py call youtube.video.comments id=<video_id>
```

### Hacker News and Bluesky
```bash
python3 scripts/gs.py call hackernews.search.stories q="indie hacker" hitsPerPage=10 --fields hits.title,hits.url,hits.points
python3 scripts/gs.py call bluesky.search.posts q="side project" limit=10
```

## Workflow: demand research for a product idea

1. `reddit.search.posts` and `reddit.search.comments` for the pain in plain words ("how do I", "is there a tool", "alternative to").
2. `hackernews.search.stories` for the same terms to see what builders already shipped.
3. `tiktok.search.videos` or `youtube.video.comments` to see how consumers talk about it.
4. Summarise recurring complaints with links, so the user can read the originals.

## Costs

Most reads cost 1 credit. Some cost more (Reddit post search 2, X search 10, batch calls 5); `endpoints <platform>` prints the cost of each. Failed calls are not charged. Credits are prepaid and never expire: see https://groundsocial.dev/pricing.

## API Info

- **Base URL**: https://api.groundsocial.dev (`/v1/<platform>/...`)
- **Auth**: `Authorization: Bearer $GROUNDSOCIAL_API_KEY`
- **Catalogue**: https://api.groundsocial.dev/v1/platforms (free, no key)
- **OpenAPI**: https://groundsocial.dev/openapi.json
- **MCP server**: https://api.groundsocial.dev/mcp (same endpoints as MCP tools)
- **Docs**: https://groundsocial.dev/docs

## Troubleshooting

**401**: `GROUNDSOCIAL_API_KEY` is missing or wrong.

**402**: out of credits. Top up at https://groundsocial.dev/pricing, do not create a new account.

**503 upstream_unavailable**: the platform was busy. Retry after a few seconds; it was not charged.

**Unknown endpoint**: run `python3 scripts/gs.py endpoints <platform>` and copy the id.

## Notes

- Public data only. Respect each platform's terms and people's privacy.
- Platforms marked `beta` in `platforms` work but may change shape.
