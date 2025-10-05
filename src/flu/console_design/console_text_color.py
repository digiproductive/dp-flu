from rich.console import Console

class ConsoleTextColor:
    """
    Helper class for standardized colored console outputs in Flu.

    Usage:
        text_color = ConsoleTextColor()
        console.print(text_color.green("Success!"))
    """

    def __init__(self):
        """Initialize the console instance."""
        self.console = Console()

    def green(self, text: str) -> str:
        """Return text colored green."""
        return f"[green]{text}[/green]"

    def yellow(self, text: str) -> str:
        """Return text colored yellow."""
        return f"[yellow]{text}[/yellow]"

    def red(self, text: str) -> str:
        """Return text colored red."""
        return f"[red]{text}[/red]"

    def grey(self, text: str) -> str:
        """Return text colored dim grey."""
        return f"[dim]{text}[/dim]"