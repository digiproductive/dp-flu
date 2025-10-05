import os

from flu.command_prints.install_prints import InstallCommandPrints
from flu.downloader import download_flutter_sdk
from flu.extractor import extract_zip
from flu.version import get_latest_flutter_version
from flu.services.state_manager import save_flu_state
from flu.commands.protection import prompt_user_for_protection


class InstallCommand:
    """
    Handles the 'flu install' command.
    Downloads and sets up a Flutter SDK version based on user input.
    """

    def __init__(self) -> None:
        self.printer = InstallCommandPrints()

    def __call__(self, args: list[str]) -> None:
        """
        Execute the installation command.

        Args:
            args (list[str]): List of arguments provided after 'flu install'.
        """
        # Step 1: Validate argument length
        if len(args) != 2:
            self.printer.usage_error()
            return

        version, channel = args

        # Step 2: If the version is 'latest', resolve it
        if version == "latest":
            resolved: str | None = get_latest_flutter_version(channel)
            if not resolved:
                self.printer.fetch_latest_error(channel)
                return

            # Step 3: Ask the user for confirmation before downloading
            self.printer.download_confirmation(resolved, channel)
            confirmation = input().strip().lower()
            if confirmation != "y":
                self.printer.skip_download_message()
                return

            version = resolved

        # Step 4: Download the Flutter SDK
        zip_path: str | None = download_flutter_sdk(version, channel)
        if not zip_path:
            self.printer.download_failed(version, channel)
            return

        # Step 5: Extract the downloaded archive
        extract_to = zip_path.replace(".zip", "")
        extract_zip(zip_path, extract_to)

        # Step 6: Clean up the ZIP file
        os.remove(zip_path)
        self.printer.cleanup_zip(zip_path)

        # Step 7: Save the installed version state
        save_flu_state(version, channel)

        # Step 8: Offer protection setup (flutter CLI interception)
        prompt_user_for_protection()

        # Step 9: Confirm installation
        self.printer.finished_install(version, channel)
