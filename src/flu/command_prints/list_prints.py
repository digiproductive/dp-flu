from rich.console import Console


class ListCommandPrints:
    """
    Handles all printing for the ListCommand.
    """

    def __init__(self) -> None:
        """Initialize ListCommandPrints with Rich Console."""
        self.console = Console()

    def no_versions_found(self) -> None:
        """Print message when no Flutter versions directory exists."""
        self.console.print("📦 [yellow]No Flutter versions found.[/yellow]")

    def print_installed_sdks(self, sdks: list[str]) -> None:
        """Print all found installed Flutter SDKs."""
        self.console.print("📦 [bold green]Installed Flutter SDKs:[/bold green]")
        for sdk in sorted(sdks):
            self.console.print(f" - {sdk}")

    def suggest_install(self) -> None:
        """Suggest user to install Flutter SDKs if none found."""
        self.console.print(
            "🚀 [bold green]Run:[/bold green] [cyan]flu install <version> <channel>[/cyan] "
            "[bold green]or[/bold green] [cyan]flu install latest stable[/cyan] "
            "[bold green]to install an SDK.[/bold green]"
        )

    def warn_partial_zips(self, partials: list[str]) -> None:
        """Warn user about incomplete Flutter downloads."""
        self.console.print(
            "\n⚠️ [bold yellow]Incomplete or partial downloads detected:[/bold yellow]"
        )
        self.console.print(
            "[yellow]These files likely resulted from interrupted or failed downloads.[/yellow]"
        )
        for zip_file in sorted(partials):
            self.console.print(f"    - {zip_file}")
        self.console.print(
            "\n🚀 [bold green]Run:[/] [cyan]flu cleanup[/cyan] to safely delete them! 🗑️"
        )
