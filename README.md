# Reddit Top Post Notifier 🔔

A Python CLI tool that monitors your favorite subreddits and sends desktop notifications when posts hit a karma threshold.

## Features

- 📡 **Multi-subreddit monitoring** — Track multiple subreddits at once
- 🎯 **Karma threshold alerts** — Get notified when posts exceed your set threshold
- 🔔 **Desktop notifications** — Native Windows toast notifications
- ⏱️ **Configurable intervals** — Set how often to check for new posts
- 🧠 **Persistent tracking** — Avoid duplicate notifications for the same post

## Installation

```bash
# Clone the repository
git clone https://github.com/frostorygon/reddit-top-post-notifier.git
cd reddit-top-post-notifier

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Edit `config.json` to customize your settings:

```json
{
  "subreddits": ["Python", "programming", "LocalLLaMA"],
  "karma_threshold": 500,
  "check_interval_seconds": 300
}
```

| Setting | Description |
|---------|-------------|
| `subreddits` | List of subreddit names to monitor |
| `karma_threshold` | Minimum upvotes to trigger a notification |
| `check_interval_seconds` | How often to check for new posts (default: 5 min) |

## Usage

```bash
# Run continuously (checks every interval)
python -m src.cli

# Single check (no loop)
python -m src.cli --once

# Verbose output
python -m src.cli --verbose

# Custom config file
python -m src.cli --config myconfig.json
```

## How It Works

1. Fetches hot posts from each configured subreddit via Reddit's public JSON API
2. Filters posts that exceed your karma threshold
3. Sends a Windows toast notification for each new qualifying post
4. Tracks seen posts to prevent duplicate notifications

## Requirements

- Python 3.8+
- Windows 10/11 (for toast notifications)

## License

MIT
