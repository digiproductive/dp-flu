import os
import pyfiglet
from rich.console import Console

console = Console()


def maybe_show_welcome(argv: list[str]) -> None:
    """
    Display a welcome message when Flu CLI is first installed and run.

    Args:
        argv (list[str]): List of command-line arguments passed to the program.

    Returns:
        None
    """
    # Step 1: Define path to first-run flag
    flag_path = os.path.expanduser("~/.flu/first_run.txt")

    # Step 2: Exit if welcome already shown
    if os.path.exists(flag_path):
        return

    # Step 3: Only show if user runs exactly "flu" (no extra arguments)
    if len(argv) != 1:
        return

    # Step 4: Generate and print ASCII welcome banner
    ascii_title = pyfiglet.figlet_format("Flu", font="standard")
    console.print(
        "\n[bold cyan]I'm your simple no-cap commandline tool for managing multiple Flutter SDKs. Just call me:[/bold cyan]"
    )
    console.print(f"[bold cyan]{ascii_title}[/bold cyan]")

    # Step 5: Create .flu directory if needed
    os.makedirs(os.path.dirname(flag_path), exist_ok=True)

    # Step 6: Write welcome shown flag
    with open(flag_path, "w") as f:
        f.write("welcome_shown")
