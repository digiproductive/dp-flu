# src/flu/commands/cleanup.py

from pathlib import Path
import shutil
from rich.console import Console
from rich.prompt import Confirm


class CleanupCommand:
    def __call__(self, _args: list[str]) -> None:
        """
        Clean up invalid Flutter SDK downloads and stale Flutter DevTools configuration.
        """
        console = Console()
        global_base = Path.home() / "flutter_versions"
        something_cleaned = False

        # Step 1: Cleanup invalid SDK .zip files
        if not global_base.exists():
            console.print("[yellow]📦 No flutter_versions directory found.[/yellow]")
        else:
            zip_files = [f for f in global_base.glob("*.zip") if f.is_file()]
            if zip_files:
                console.print(
                    "📦 ⚠️ [bold yellow]I found these unusable SDK .zip downloads:[/bold yellow]"
                )
                for zip_file in zip_files:
                    console.print(f"    - {zip_file.name}")

                if Confirm.ask(
                    "\n[bold green]Listen to me, and delete these now, okay? They are useless.[/bold green]"
                ):
                    for zip_file in zip_files:
                        try:
                            zip_file.unlink()
                            console.print(f"🗑️ Deleted: {zip_file.name}")
                            something_cleaned = True
                        except Exception as e:
                            console.print(
                                f"[red]Failed to delete {zip_file.name}:[/red] {e}"
                            )
                    console.print("[green]🚀 SDK zip cleanup complete![/green]")
                else:
                    console.print("[dim]❌ Skipped deleting SDK zip files.[/dim]")
            else:
                console.print("[green]👏 No invalid SDK downloads to clean up.[/green]")

        # Step 2: Cleanup leftover Flutter DevTools config
        flutter_devtools_dir = Path.home() / ".flutter-devtools"
        if flutter_devtools_dir.exists():
            if Confirm.ask(
                "\n[bold yellow]Found Flutter DevTools config (~/.flutter-devtools). Delete it too?[/bold yellow]"
            ):
                try:
                    shutil.rmtree(flutter_devtools_dir)
                    console.print("[red]🧹 Deleted:[/] ~/.flutter-devtools")
                    something_cleaned = True
                except Exception as e:
                    console.print(
                        f"[red]Failed to delete ~/.flutter-devtools:[/red] {e}"
                    )
            else:
                console.print("[dim]❌ Skipped deleting Flutter DevTools config.[/dim]")

        # Step 3: Final cleanup summary
        if something_cleaned:
            console.print("\n[bold green]✅ Flu cleanup finished.[/bold green]")
