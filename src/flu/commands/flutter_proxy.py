# src/flu/commands/flutter_proxy.py

import os
import subprocess
from rich.console import Console

console = Console()


class FlutterProxyCommand:
    def __call__(self, args: list[str]) -> None:
        """
        Safely routes Flutter CLI commands through Flu's managed Flutter SDK.
        Blocks dangerous commands like 'flutter upgrade'.

        Args:
            args (list[str]): CLI arguments provided after 'flu flutter'.
        """
        if len(args) < 2:
            console.print("[bold red]Usage:[/] flu flutter <flutter-args>")
            return

        flutter_command = args[1]

        if flutter_command == "upgrade":
            console.print("🚫 [bold red]Flutter upgrade is disabled.[/]")
            console.print("🔒 [yellow]Flu is managing your Flutter SDK.[/]")
            console.print(
                "✅ Please use [green]flu upgrade[/green] instead for safer version management."
            )
            return

        flutter_executable = os.path.expanduser("~/flutter/bin/flutter")

        if not os.path.exists(flutter_executable):
            console.print("❌ [bold red]Flutter binary not found.[/bold red]")
            console.print(
                "💡 [bold green]Run:[/] [cyan]flu use <version> <channel>[/cyan] first to set up Flutter."
            )
            return

        full_command = [flutter_executable] + args[1:]
        try:
            subprocess.run(full_command, check=True)
        except subprocess.CalledProcessError as e:
            console.print(f"❌ [red]Flutter command failed:[/] {e}")
