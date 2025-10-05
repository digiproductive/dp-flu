import os
from rich.console import Console


class CurrentSdkCommand:
    def __call__(self) -> None:
        """
        Display the current Flutter SDK global and local symlink status.
        """
        console = Console()
        home = os.path.expanduser("~")
        global_link = os.path.join(home, "flutter")
        project_link = os.path.join(os.getcwd(), "flutter_sdk")

        console.print("📦 [bold]Current Flutter SDK settings (symlinks):[/bold]\n")

        # Global symlink check
        if os.path.islink(global_link):
            console.print(f"✅ Global: {global_link} → {os.readlink(global_link)}")
        else:
            console.print(
                "[bold red]🔗 You did not set a global SDK (symlink not found at ~/flutter)[/bold red]"
            )
            console.print(
                "🚀 [bold green]Run: `flu use <version> <channel>` to set a global Flutter SDK[/bold green]\n"
            )

        # Local symlink check
        if os.path.islink(project_link):
            console.print(f"✅ Local:  {project_link} → {os.readlink(project_link)}\n")
        elif os.path.exists(project_link):
            console.print(
                f"📦 [bold red]Local SDK exists but is not a symlink: {project_link}[/bold red]"
            )
        else:
            console.print(
                "🔗 [bold red]You did not set a local SDK version for this project (symlink not found).[/bold red]"
            )
            console.print(
                "🚀 [bold green]Run: `flu use <version> <channel> --local` to set a local Flutter SDK[/bold green]"
            )
