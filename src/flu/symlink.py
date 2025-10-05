import os
import platform
import subprocess
from rich.console import Console

console = Console()


def create_symlink(version: str, channel: str) -> None:
    """
    Create a symlink pointing to the selected Flutter SDK version.

    This function sets the global Flutter binary by creating a symbolic link
    from `~/flutter` to the desired SDK path in `~/flutter_versions`.

    Args:
        version (str): The Flutter version (e.g., "3.24.5").
        channel (str): The Flutter release channel (e.g., "stable", "beta", "dev").

    Returns:
        None
    """
    # Step 1: Define paths
    home = os.path.expanduser("~")
    symlink_path = os.path.join(home, "flutter")
    flutter_sdk_path = os.path.join(
        home, f"flutter_versions/flutter_{version}_{channel}/flutter"
    )

    # Step 2: Remove existing symlink, if present
    if os.path.lexists(symlink_path):
        os.unlink(symlink_path)

    # Step 3: Create platform-specific symlink
    system = platform.system()
    try:
        if system == "Windows":
            subprocess.run(
                ["cmd", "/c", f'mklink /D "{symlink_path}" "{flutter_sdk_path}"'],
                shell=True,
                check=True,
            )
        elif system in ["Darwin", "Linux"]:
            os.symlink(flutter_sdk_path, symlink_path)
        else:
            console.print(
                "[bold red]❌ Unsupported platform for symlinking.[/bold red]"
            )
            return
    except Exception as e:
        console.print(f"[bold red]❌ Failed to create symlink:[/bold red] {e}")
        return

    # Step 4: Print success messages
    console.print(
        f"[green]✅ Flutter is now set to version {version} ({channel})[/green]"
    )
    console.print(
        f"[cyan]🔗 Symlink created: '{symlink_path}' → '{flutter_sdk_path}'[/cyan]"
    )
