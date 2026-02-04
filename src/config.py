"""Configuration loader and validator."""

import json
from pathlib import Path
from typing import Any


DEFAULT_CONFIG = {
    "subreddits": ["Python", "programming"],
    "karma_threshold": 500,
    "check_interval_seconds": 300,
}


def load_config(config_path: str | Path) -> dict[str, Any]:
    """
    Load configuration from a JSON file.
    
    Args:
        config_path: Path to the config.json file
        
    Returns:
        Configuration dictionary with validated values
        
    Raises:
        FileNotFoundError: If config file doesn't exist
        ValueError: If config is invalid
    """
    config_path = Path(config_path)
    
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    
    with open(config_path, "r") as f:
        config = json.load(f)
    
    # Validate and apply defaults
    validated = {**DEFAULT_CONFIG, **config}
    
    # Type validation
    if not isinstance(validated["subreddits"], list):
        raise ValueError("'subreddits' must be a list")
    
    if not validated["subreddits"]:
        raise ValueError("'subreddits' cannot be empty")
    
    if not isinstance(validated["karma_threshold"], int) or validated["karma_threshold"] < 0:
        raise ValueError("'karma_threshold' must be a non-negative integer")
    
    if not isinstance(validated["check_interval_seconds"], int) or validated["check_interval_seconds"] < 30:
        raise ValueError("'check_interval_seconds' must be at least 30")
    
    return validated
