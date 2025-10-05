import subprocess
import os
import sys
from rich.console import Console

from flu.services.state_manager import load_flu_state, save_flu_state
from flu.commands.protection import prompt_user_for_protection
from flu.version import get_latest_flutter_version
from flu.downloader import download_flutter_sdk
from flu.extractor import extract_zip

console = Console()


def safe_input(prompt: str) -> str:
    try:
        if sys.stdin.isatty():
            return input(prompt)
        else:
            console.print(
                f"[dim]⚠️ Non-interactive shell. Skipping prompt: {prompt}[/dim]"
            )
            return "n"
    except EOFError:
        console.print(f"[dim]⚠️ No input available. Skipping prompt: {prompt}[/dim]")
        return "n"


class DoctorCommand:
    def __call__(self) -> None:
        console.print("\n[bold green]🔬 Running Smart Flu Doctor...[/bold green]\n")

        console.print("[dim]→ Checking Flutter version sync[/dim]")
        if not self.check_flutter_version_sync():
            console.print("[dim]→ Auto-installing Flutter[/dim]")
            self.auto_install_flutter()

        console.print()

        console.print("[dim]→ Checking Flu protection alias[/dim]")
        if not self.check_flu_protection():
            choice = (
                safe_input("Would you like to set up protection now? (Y/n): ")
                .strip()
                .lower()
            )
            if choice in ["y", "yes", ""]:
                prompt_user_for_protection()

        console.print("\n[bold green]✅ Smart Flu Doctor finished![/bold green]\n")

    def check_flutter_version_sync(self) -> bool:
        state = load_flu_state()
        if not state:
            console.print(
                "[yellow]⚠️ No Flu-managed Flutter version found. You may not have installed with Flu.[/yellow]"
            )
            return False

        expected_version = state.get("current_version")
        expected_channel = state.get("current_channel")
        actual_version_info = self.get_actual_flutter_version()

        if expected_version and expected_version in actual_version_info:
            console.print(
                f"[green]✅ Flutter version matches: {expected_version} ({expected_channel})[/green]"
            )
            return True
        else:
            console.print(f"[red]❌ Flutter version mismatch detected![/red]")
            console.print(
                f"[dim]Expected: Flutter {expected_version} ({expected_channel})[/dim]"
            )
            console.print(f"[dim]Found: {actual_version_info}[/dim]")
            console.print(
                "[bold yellow]💡 Tip: Run 'flu use <version>' or 'flu repair' to fix.[/bold yellow]"
            )
            return False

    def get_actual_flutter_version(self) -> str:
        try:
            result = subprocess.run(
                ["flutter", "--version"],
                capture_output=True,
                text=True,
                check=True,
                timeout=5,  # prevent long-hangs
            )
            output = result.stdout.strip()
            return output.splitlines()[0] if output else "Unknown"
        except Exception as e:
            return f"Error fetching version: {e}"

    def auto_install_flutter(self, channel: str = "stable") -> None:
        console.print(
            "\n[bold yellow]⚡ Flu detected no Flutter installation.[/bold yellow]"
        )
        choice = (
            safe_input(
                f"Would you like to automatically install the latest {channel} version? (Y/n): "
            )
            .strip()
            .lower()
        )

        if choice in ["n", "no"]:
            console.print("👍 Skipping automatic installation.")
            return

        resolved = get_latest_flutter_version(channel)
        if not resolved:
            console.print(
                f"[bold red]❌ Error: Could not fetch latest {channel} version.[/bold red]"
            )
            return

        console.print(f"📦 Installing Flutter {resolved} ({channel})...")
        zip_path = download_flutter_sdk(resolved, channel)
        if not zip_path:
            console.print(
                f"[bold red]❌ Failed to download Flutter {resolved} ({channel})[/bold red]"
            )
            return

        extract_to = zip_path.replace(".zip", "")
        extract_zip(zip_path, extract_to)
        os.remove(zip_path)
        console.print(f"[dim]🧼 Removed ZIP archive: {zip_path}[/dim]")

        save_flu_state(resolved, channel)
        console.print(
            f"[green]✅ Installed and saved Flutter {resolved} ({channel})![/green]\n"
        )

    def check_flu_protection(self) -> bool:
        home = os.path.expanduser("~")
        configs = [".zshrc", ".bashrc", ".bash_profile"]
        alias_line = 'alias flutter="flu flutter"'

        for config in configs:
            config_path = os.path.join(home, config)
            if os.path.exists(config_path):
                with open(config_path, "r") as f:
                    if alias_line in f.read():
                        console.print(
                            "[green]✅ Flu protection alias detected.[/green]"
                        )
                        return True

        console.print("[yellow]⚠️ No Flutter protection alias found.[/yellow]")
        console.print("💡 [bold]Suggestion:[/] You can protect your setup right now.")
        return False
