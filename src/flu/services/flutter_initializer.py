import subprocess
import os
from rich.console import Console

console = Console()


def warm_up_flutter_sdk(sdk_path: str, show_output: bool = False) -> bool:
    """
    Runs 'flutter --version' to trigger Flutter's internal setup (like building snapshot, downloading Dart).
    Shows a spinner and returns True on success, False on failure.

    Args:
        sdk_path (str): Path to the Flutter SDK root (e.g., ~/flutter_versions/flutter_3.24.5_stable/flutter).
        show_output (bool): Whether to show the actual stdout/stderr output of the Flutter command.

    Returns:
        bool: True if Flutter setup succeeded, False otherwise.
    """
    flutter_bin = os.path.join(sdk_path, "bin", "flutter")
    if not os.path.exists(flutter_bin):
        console.print(f"[bold red]❌ flutter binary not found at {flutter_bin}[/bold red]")
        return False

    stdout = None if show_output else subprocess.DEVNULL
    stderr = None if show_output else subprocess.DEVNULL

    with console.status("🔄 Initializing Flutter SDK...", spinner="dots"):
        try:
            subprocess.run(
                [flutter_bin, "--version"],
                stdout=stdout,
                stderr=stderr,
                check=True,
            )
            console.print("[green]✅ Flutter SDK initialized successfully![/green]")
            return True
        except subprocess.CalledProcessError:
            console.print("[bold red]❌ Flutter initialization failed[/bold red]")
            return False