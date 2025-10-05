import os
from rich.console import Console

from flu.symlink import create_symlink
from flu.services.path_helper import ensure_flutter_in_path
from flu.services.permissions_helper import fix_flutter_sdk_permissions

console = Console()


class UseCommand:
    """
    Command to switch to a specific Flutter SDK version (global or local).

    This creates a symlink to the selected SDK version and ensures binary permissions.
    """

    def __call__(self, args: list[str]) -> None:
        """
        Execute the 'flu use' command.

        Args:
            args (list[str]): CLI arguments.
                              Expected format: <version|latest> <channel> [--local]
        """
        if len(args) < 2:
            console.print(
                "[bold red]Usage:[/] flu use <version|latest> <channel> [--local]"
            )
            return

        version, channel, *rest = args
        home = os.path.expanduser("~")
        sdk_path = os.path.join(
            home, f"flutter_versions/flutter_{version}_{channel}/flutter"
        )

        if not os.path.exists(sdk_path):
            console.print(f"[bold red]❌ Flutter SDK not found at:[/] {sdk_path}")
            return

        if "--local" in rest:
            project_symlink = os.path.join(os.getcwd(), "flutter_sdk")
            if os.path.islink(project_symlink) or os.path.exists(project_symlink):
                os.unlink(project_symlink)

            os.symlink(sdk_path, project_symlink)
            console.print(f"[green]✅ Linked local flutter_sdk → {sdk_path}[/green]")
            console.print("[dim]💡 Run: ./flutter_sdk/bin/flutter --version[/dim]")
        else:
            create_symlink(version, channel)
            ensure_flutter_in_path()
            fix_flutter_sdk_permissions(sdk_path, quiet=True)
            console.print(
                "[green]🔒 Fixed all SDK binary permissions (including Dart runtime)![/green]"
            )

        ensure_flutter_in_path()
