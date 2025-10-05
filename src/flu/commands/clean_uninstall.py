import os
import shutil
from pathlib import Path
from rich.console import Console
from rich.prompt import Confirm


class CleanInstallCommand:
    def __call__(self, args: list[str]) -> None:
        """
        Handle a full clean uninstall of all Flutter SDKs and Flu config.
        """
        console = Console()

        # Step 1: Confirm with user before proceeding
        confirmed = Confirm.ask(
            "🤔 Are you sure you want a clean install? This will remove all Flutter SDK versions."
        )
        if not confirmed:
            console.print("[dim]Uninstall cancelled.[/dim]")
            return

        # Step 2: Define important paths to remove
        home = os.path.expanduser("~")
        paths = {
            "flutter_versions": Path(home) / "flutter_versions",
            "config": Path(home) / ".flu",
            "global_symlink": Path(home) / "flutter",
            "local_symlink": Path(os.getcwd()) / "flutter_sdk",
        }

        # Step 3: Iterate and remove each path safely
        for key, path in paths.items():
            if path.exists() or path.is_symlink():
                try:
                    if path.is_symlink() or path.is_file():
                        path.unlink()
                        console.print(f"[red]❌ Removed symlink/file:[/] {path}")
                    else:
                        shutil.rmtree(path)
                        console.print(f"[red]🧼 Deleted directory:[/] {path}")
                except Exception as e:
                    console.print(
                        f"[bold red]⚠️ Failed to remove {path}: {e}[/bold red]"
                    )
            else:
                console.print(f"[dim]No {key} found to delete.[/dim]")

        # Step 4: Clean up PATH export from shell config
        shell_configs = [".zshrc", ".bashrc", ".bash_profile"]
        export_line = 'export PATH="$HOME/flutter/bin:$PATH"'

        for config_name in shell_configs:
            config_path = Path(home) / config_name
            if config_path.exists():
                try:
                    lines = config_path.read_text().splitlines()
                    filtered = [
                        line
                        for line in lines
                        if export_line not in line and "# Added by Flu" not in line
                    ]
                    config_path.write_text("\n".join(filtered) + "\n")
                    console.print(f"[red]❌ Removed PATH export from:[/] {config_path}")
                except Exception as e:
                    console.print(
                        f"[bold red]⚠️ Failed to update {config_path}: {e}[/bold red]"
                    )

        # Step 5: Final success message
        console.print(
            "[bold green]🧽 All cleaned up. You can now run:[/] [cyan]flu install latest stable[/cyan]"
        )
