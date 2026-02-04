"""Desktop notification handler using plyer for cross-platform support."""

import webbrowser
from plyer import notification


def send_notification(
    title: str,
    message: str,
    subreddit: str,
    karma: int,
    url: str,
    timeout: int = 10,
) -> None:
    """
    Send a desktop toast notification for a Reddit post.
    
    Args:
        title: Post title
        message: Notification body text
        subreddit: Subreddit name (for context)
        karma: Post score
        url: URL to open when notification is clicked
        timeout: Notification display time in seconds
    """
    notification.notify(
        title=f"🔥 r/{subreddit} ({karma:,} upvotes)",
        message=title[:200],  # Truncate long titles
        app_name="Reddit Top Post Notifier",
        timeout=timeout,
    )


def notify_posts(posts: list[dict], verbose: bool = False) -> None:
    """
    Send notifications for a list of qualifying posts.
    
    Args:
        posts: List of post dictionaries from reddit.get_top_posts()
        verbose: Print debug information
    """
    for post in posts:
        if verbose:
            print(f"[NOTIFY] {post['title'][:60]}...")
        
        send_notification(
            title=post["title"],
            message=f"r/{post['subreddit']}",
            subreddit=post["subreddit"],
            karma=post["score"],
            url=post["permalink"],
        )
