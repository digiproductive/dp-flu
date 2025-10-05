from rich.console import Console
from rich.markdown import Markdown
from pathlib import Path

console = Console()


class HelpCommand:
    def __call__(self) -> None:
        """
        Display the Flu CLI help menu.

        Loads and prints the formatted Markdown help file for easy viewing in the terminal.

        """
        # Step 1: Build the path to the embedded help file
        help_path = Path(__file__).resolve().parent.parent / "docs" / "cli_help.md"

        # Step 2: Check if help file actually exists
        if not help_path.exists():
            console.print(
                f"[bold red]❌ Error:[/] Help file not found at [dim]{help_path}[/dim]"
            )
            return

        # Step 3: Read the Markdown content
        help_content = help_path.read_text(encoding="utf-8")

        # Step 4: Render the help as rich Markdown
        console.print(Markdown(help_content))
