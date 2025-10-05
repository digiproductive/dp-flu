from pathlib import Path
from flu.command_prints.list_prints import ListCommandPrints


class ListCommand:
    """
    Handles the 'flu list' command.

    Lists installed Flutter SDKs and detects incomplete downloads.
    """

    def __init__(self) -> None:
        self.printer = ListCommandPrints()

    def __call__(self, args: list[str]) -> None:
        base_path = Path.home() / "flutter_versions"

        # Step 2: Check if base directory exists
        if not base_path.exists():
            self.printer.no_versions_found()
            return

        # Step 3: Initialize lists to categorize entries
        valid_sdks = []
        partial_zips = []

        # Step 4: Scan all entries inside flutter_versions
        for entry in base_path.iterdir():
            flutter_subdir = entry / "flutter"
            if entry.is_dir() and flutter_subdir.exists() and flutter_subdir.is_dir():
                valid_sdks.append(entry.name)
            elif entry.is_file() and entry.suffix == ".zip":
                partial_zips.append(entry.name)

        # Step 5: Print found valid SDKs
        if valid_sdks:
            self.printer.print_installed_sdks(valid_sdks)
        else:
            self.printer.suggest_install()

        # Step 6: Print incomplete ZIPs (if any)
        if partial_zips:
            self.printer.warn_partial_zips(partial_zips)
