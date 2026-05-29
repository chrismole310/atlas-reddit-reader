#!/usr/bin/env python3
"""atlas-reddit-reader — standalone READ-ONLY Reddit public-post reader.

Uses the official Reddit API via PRAW in read-only (application-only) mode.
Reads ONLY public post metadata (title, permalink, score, comments, created).
Performs NO writes: no posting, commenting, voting, messaging, or profile crawling.
Credentials come from environment variables and are never stored in this repo.
"""
import os
import sys
import argparse

try:
    import praw
except ImportError:
    sys.exit("Install dependencies first:  pip install -r requirements.txt")


def make_client() -> "praw.Reddit":
    cid = os.environ.get("REDDIT_CLIENT_ID")
    secret = os.environ.get("REDDIT_CLIENT_SECRET")
    if not cid or not secret:
        sys.exit("Set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET environment variables.")
    # read_only=True => application-only auth; the client cannot perform any write action.
    reddit = praw.Reddit(
        client_id=cid,
        client_secret=secret,
        user_agent="atlas-reddit-reader/0.1 (read-only public-trend research)",
        check_for_async=False,
    )
    reddit.read_only = True
    return reddit


def read_subreddit(reddit, name: str, limit: int = 10):
    """Yield public post metadata only. No comments, no user data."""
    for post in reddit.subreddit(name.removeprefix("r/")).top(time_filter="day", limit=limit):
        yield {
            "subreddit": name,
            "id": post.id,
            "title": post.title,
            "score": post.score,
            "num_comments": post.num_comments,
            "created_utc": int(post.created_utc),
            "permalink": f"https://reddit.com{post.permalink}",
        }


def main() -> int:
    ap = argparse.ArgumentParser(description="Read-only Reddit public-post reader.")
    ap.add_argument("subreddits", nargs="+", help="e.g. r/news r/technology")
    ap.add_argument("--limit", type=int, default=10)
    args = ap.parse_args()

    reddit = make_client()
    assert reddit.read_only, "client must be read-only"
    for sub in args.subreddits:
        print(f"\n=== {sub} (top/day) ===")
        for p in read_subreddit(reddit, sub, args.limit):
            print(f"[{p['score']:>5}↑ {p['num_comments']:>4}c] {p['title'][:90]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
