from flu.console_design.console_text_color import ConsoleTextColor

from rich.console import Console


class InstallCommandPrints:
    """
    Centralized print templates for the 'flu install' command.
    Uses ConsoleTextColor for consistent styling.
    """

    def __init__(self) -> None:
        self.colors = ConsoleTextColor()
        self.console = Console()

    def usage_error(self) -> None:
        """Prints usage instruction for the install command."""
        self.console.print(
            self.colors.red("Usage: flu install <version|latest> <channel>")
        )

    def fetch_latest_error(self, channel: str) -> None:
        """Prints an error if the latest version could not be fetched."""
        self.console.print(
            self.colors.red(f"❌ Error: Could not fetch latest {channel} version.")
        )

    def download_confirmation(self, version: str, channel: str) -> None:
        """Asks user to confirm downloading the latest version."""
        self.console.print(
            self.colors.yellow(
                f"📦 Latest {channel} version found: {version}. Download it? [y/n]: "
            ),
            end="",
        )

    def skip_download_message(self) -> None:
        """Informs the user that download was skipped."""
        self.console.print(
            self.colors.grey(
                "😏 Okay, you're not interested in downloading this version."
            )
        )

    def download_failed(self, version: str, channel: str) -> None:
        """Prints an error if the download failed."""
        self.console.print(
            self.colors.red(f"❌ Failed to download Flutter {version} ({channel}).")
        )

    def cleanup_zip(self, zip_path: str) -> None:
        """Informs the user that the ZIP archive was cleaned up."""
        self.console.print(self.colors.grey(f"🧼 Cleaned up ZIP archive: {zip_path}"))

    def finished_install(self, version: str, channel: str) -> None:
        """Confirms a successful installation."""
        self.console.print(
            self.colors.green(
                f"✅ Flutter {version} ({channel}) installed successfully!"
            )
        )
