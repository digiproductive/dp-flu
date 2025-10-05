import json
import os
from typing import Optional

# Constant path to the Flu state file
STATE_FILE = os.path.expanduser("~/.flu/state.json")

def save_flu_state(version: str, channel: str) -> None:
    """
    Save the current Flutter version and channel information to the Flu state file.

    This file is used to track which Flutter SDK is currently installed
    and expected by Flu for version synchronization.

    Args:
        version (str): The Flutter version (e.g., "3.29.3").
        channel (str): The Flutter channel (e.g., "stable", "beta").
    """
    # Step 1: Build the state data dictionary
    state = {
        "current_version": version,
        "current_channel": channel,
    }

    # Step 2: Ensure the parent directory exists
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)

    # Step 3: Save state to JSON file
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def load_flu_state() -> Optional[dict]:
    """
    Load the Flutter version and channel information from the Flu state file.

    Returns:
        Optional[dict]: A dictionary with keys 'current_version' and 'current_channel',
                        or None if the state file does not exist.
    """
    # Step 1: Check if the state file exists
    if not os.path.exists(STATE_FILE):
        return None

    # Step 2: Load the JSON state file
    with open(STATE_FILE, "r") as f:
        return json.load(f)