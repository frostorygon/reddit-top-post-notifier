"""CLI entry point for Reddit Top Post Notifier."""

import argparse
import time
import sys
from pathlib import Path

from . import __version__
from .config import load_config
from .reddit import get_top_posts, load_seen_posts, save_seen_posts
from .notifier import notify_posts


def main() -> int:
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        prog="reddit-top-post-notifier",
        description="Monitor subreddits and get notified when posts hit your karma threshold.",
    )
    parser.add_argument(
        "--config", "-c",
        type=str,
        default="config.json",
        help="Path to config file (default: config.json)",
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Run a single check and exit (no continuous monitoring)",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    
    args = parser.parse_args()
    
    # Load configuration
    try:
        config = load_config(args.config)
    except (FileNotFoundError, ValueError) as e:
        print(f"[ERROR] {e}")
        return 1
    
    if args.verbose:
        print(f"[INFO] Loaded config: {args.config}")
        print(f"[INFO] Monitoring: {', '.join(config['subreddits'])}")
        print(f"[INFO] Karma threshold: {config['karma_threshold']}")
        print(f"[INFO] Check interval: {config['check_interval_seconds']}s")
    
    # Load seen posts
    seen_posts = load_seen_posts()
    if args.verbose:
        print(f"[INFO] Loaded {len(seen_posts)} previously seen posts")
    
    def check_once() -> int:
        """Run a single check for top posts."""
        posts = get_top_posts(
            subreddits=config["subreddits"],
            karma_threshold=config["karma_threshold"],
            seen_posts=seen_posts,
            verbose=args.verbose,
        )
        
        if posts:
            print(f"[INFO] Found {len(posts)} new top post(s)!")
            notify_posts(posts, verbose=args.verbose)
            
            # Mark posts as seen
            for post in posts:
                seen_posts.add(post["id"])
            save_seen_posts(seen_posts)
        elif args.verbose:
            print("[INFO] No new posts above threshold")
        
        return 0
    
    # Run mode
    if args.once:
        return check_once()
    
    # Continuous monitoring
    print(f"[INFO] Starting continuous monitoring (Ctrl+C to stop)...")
    try:
        while True:
            check_once()
            if args.verbose:
                print(f"[INFO] Sleeping for {config['check_interval_seconds']}s...")
            time.sleep(config["check_interval_seconds"])
    except KeyboardInterrupt:
        print("\n[INFO] Stopped by user")
        return 0


if __name__ == "__main__":
    sys.exit(main())
