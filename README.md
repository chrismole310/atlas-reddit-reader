# atlas-reddit-reader

A **standalone, read-only** research tool that uses the official Reddit API (via [PRAW](https://praw.readthedocs.io/)) in application-only / read-only mode to retrieve **public post metadata** from a rotating set of large public subreddits, for **local aggregate trend analysis**.

## What it does on Reddit
- Authenticates as a registered **script** app in **read-only** mode.
- Issues a **low volume** of `GET` requests (well within rate limits) to fetch *top/hot public listings*.
- Reads only **public post metadata**: title, permalink, score, comment count, creation time.

## What it explicitly does NOT do
- ❌ No posting, commenting, voting, messaging, following, or any write/modify action.
- ❌ No collection of usernames, personal data, private messages, or non-public content.
- ❌ No large-scale crawling of user profiles or full comment threads.
- ❌ No republishing, redistribution, or public display of Reddit content — data is used **only locally** to analyze aggregate topic/sentiment trends that inform original creative work and product research.

## Why not Devvit
Devvit apps run *inside* the Reddit platform to add features for subreddits/users. This is an **external, standalone** tool that reads public post metadata into an off-platform analytics pipeline — a use case Devvit isn't designed for.

## Responsible use
- Read-only; respects all Reddit API Terms and rate limits (PRAW handles rate limiting automatically).
- Minimal volume (at most a few hundred posts/day); results are cached to avoid redundant requests.
- Credentials are supplied via environment variables and are **never** committed to this repo.

## Usage
```bash
pip install -r requirements.txt
export REDDIT_CLIENT_ID=...        # from reddit.com/prefs/apps (script app)
export REDDIT_CLIENT_SECRET=...
python reddit_reader.py r/news r/technology --limit 10
```
