import os
import shutil
from rich.console import Console

console = Console()


class RemoveCommand:
    """
    Command to uninstall a specific Flutter SDK version from the system.
    """

    def __call__(self, args: list[str]) -> None:
        """
        Execute the 'flu remove' command.

        Args:
            args (list[str]): Expected format: <version> <channel> [--yes]
        """
        if len(args) < 2:
            console.print("[bold red]Usage:[/] flu remove <version> <channel> [--yes]")
            return

        version, channel, *rest = args
        force = "--yes" in rest

        home = os.path.expanduser("~")
        sdk_path = os.path.join(home, f"flutter_versions/flutter_{version}_{channel}")

        if not os.path.isdir(sdk_path):
            console.print(f"[red]❌ Flutter {version} ({channel}) not found.[/red]")
            return

        if (
            force
            or input(
                f"⚠️ Are you sure you want to remove Flutter {version} ({channel})? [y/N]: "
            )
            .strip()
            .lower()
            == "y"
        ):
            try:
                shutil.rmtree(sdk_path)
                console.print(f"[green]🗑️ Removed Flutter {version} ({channel})[/green]")
            except Exception as e:
                console.print(
                    f"[red]❌ Failed to remove Flutter {version} ({channel}):[/] {e}"
                )
        else:
            console.print("[dim]❌ Cancelled.[/dim]")
