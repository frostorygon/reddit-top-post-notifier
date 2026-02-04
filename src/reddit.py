"""Reddit post fetching and filtering logic."""

import json
import os
import requests
from pathlib import Path
from typing import Optional


SEEN_POSTS_FILE = Path(__file__).parent.parent / "seen_posts.json"
USER_AGENT = "RedditTopPostNotifier/1.0 (Python)"


def load_seen_posts() -> set[str]:
    """Load previously seen post IDs from disk."""
    if SEEN_POSTS_FILE.exists():
        try:
            with open(SEEN_POSTS_FILE, "r") as f:
                return set(json.load(f))
        except (json.JSONDecodeError, IOError):
            return set()
    return set()


def save_seen_posts(seen: set[str]) -> None:
    """Persist seen post IDs to disk."""
    with open(SEEN_POSTS_FILE, "w") as f:
        json.dump(list(seen), f)


def fetch_hot_posts(subreddit: str, limit: int = 25) -> list[dict]:
    """
    Fetch hot posts from a subreddit using Reddit's public JSON API.
    
    Args:
        subreddit: Name of the subreddit (without r/)
        limit: Maximum number of posts to fetch
        
    Returns:
        List of post dictionaries with keys: id, title, score, url, permalink
    """
    url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit={limit}"
    headers = {"User-Agent": USER_AGENT}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch r/{subreddit}: {e}")
        return []
    except json.JSONDecodeError:
        print(f"[ERROR] Invalid JSON response from r/{subreddit}")
        return []
    
    posts = []
    for child in data.get("data", {}).get("children", []):
        post_data = child.get("data", {})
        posts.append({
            "id": post_data.get("id", ""),
            "title": post_data.get("title", ""),
            "score": post_data.get("score", 0),
            "url": post_data.get("url", ""),
            "permalink": f"https://reddit.com{post_data.get('permalink', '')}",
            "subreddit": subreddit,
        })
    
    return posts


def get_top_posts(
    subreddits: list[str],
    karma_threshold: int,
    seen_posts: Optional[set[str]] = None,
    verbose: bool = False,
) -> list[dict]:
    """
    Fetch posts from multiple subreddits and filter by karma threshold.
    
    Args:
        subreddits: List of subreddit names to check
        karma_threshold: Minimum score to include a post
        seen_posts: Set of already-seen post IDs to exclude
        verbose: Print debug information
        
    Returns:
        List of new posts that exceed the karma threshold
    """
    if seen_posts is None:
        seen_posts = set()
    
    qualifying_posts = []
    
    for subreddit in subreddits:
        if verbose:
            print(f"[INFO] Checking r/{subreddit}...")
        
        posts = fetch_hot_posts(subreddit)
        
        for post in posts:
            if post["id"] in seen_posts:
                continue
            
            if post["score"] >= karma_threshold:
                qualifying_posts.append(post)
                if verbose:
                    print(f"  ✓ Found: {post['title'][:50]}... ({post['score']} upvotes)")
    
    return qualifying_posts
