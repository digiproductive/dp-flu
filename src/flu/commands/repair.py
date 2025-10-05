import os
from rich.console import Console
from flu.services.state_manager import load_flu_state
from flu.downloader import download_flutter_sdk
from flu.extractor import extract_zip

console = Console()


class RepairCommand:
    def __call__(self, _args: list[str] = None) -> None:
        """
        Handle the 'flu repair' command.

        Re-downloads and reinstalls the Flutter SDK version that Flu is managing.
        """
        # Step 1: Announce repair process
        console.print("\n[bold green]🛠️ Running Flu Repair...[/bold green]\n")

        # Step 2: Load the saved Flutter state
        state = load_flu_state()
        if not state:
            console.print("[red]❌ No saved Flu-managed Flutter version found.[/red]")
            console.print(
                "💡 Run 'flu install <version> <channel>' first to install a managed version."
            )
            return

        # Step 3: Extract expected version and channel from state
        expected_version = state.get("current_version")
        expected_channel = state.get("current_channel")

        if not expected_version or not expected_channel:
            console.print("[red]❌ Incomplete state data. Cannot perform repair.[/red]")
            return

        console.print(
            f"📦 Reinstalling Flutter {expected_version} ({expected_channel})..."
        )

        # Step 4: Download the Flutter SDK ZIP
        zip_path = download_flutter_sdk(expected_version, expected_channel)
        if not zip_path:
            console.print(
                f"[bold red]❌ Failed to download Flutter {expected_version} ({expected_channel})[/bold red]"
            )
            return

        # Step 5: Extract the downloaded ZIP
        extract_to = zip_path.replace(".zip", "")
        extract_zip(zip_path, extract_to)

        # Step 6: Clean up the ZIP file
        os.remove(zip_path)
        console.print(f"[dim]🧼 Removed ZIP archive: {zip_path}[/dim]")

        # Step 7: Success message
        console.print(
            f"\n[bold green]✅ Flutter {expected_version} repaired successfully![/bold green]\n"
        )
