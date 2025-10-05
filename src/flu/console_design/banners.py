import os
import pyfiglet
from rich.console import Console

console = Console()

def show_flu_welcome_once() -> None:
    """
    Display a welcome banner when Flu is installed for the first time.

    Creates a flag file (~/.flu/first_run.txt) to ensure the welcome screen
    only appears once after installation.

    Raises:
        None
    """
    # Step 1: Define the path to the first-run flag
    flag_path = os.path.expanduser("~/.flu/first_run.txt")

    # Step 2: If the flag exists, skip showing the welcome
    if os.path.exists(flag_path):
        return

    # Step 3: Create the ~/.flu directory if needed
    os.makedirs(os.path.dirname(flag_path), exist_ok=True)

    # Step 4: Create the first_run.txt flag file
    with open(flag_path, "w") as f:
        f.write("welcome_shown")

    # Step 5: Render the Flu ASCII banner