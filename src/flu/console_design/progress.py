import os
import requests
import time
from rich.console import Console
from rich.progress import (
    Progress,
    BarColumn,
    DownloadColumn,
    TransferSpeedColumn,
    TimeRemainingColumn,
)
from rich.rule import Rule

console = Console()

def download_with_progress(url: str, dest_path: str, label: str) -> bool:
    """
    Download a file from a URL with a visual progress bar.

    Args:
        url (str): The URL to download the file from.
        dest_path (str): The local path where the downloaded file will be saved.
        label (str): A label to display on the progress bar.

    Returns:
        bool: True if the download succeeded, False if an error occurred.
    """
    try:
        # Step 1: Initiate the download request
        response = requests.get(url, stream=True)
        if response.status_code != 200:
            console.print(f"[bold red]❌ HTTP {response.status_code}[/bold red]")
            return False

        total = int(response.headers.get("content-length", 0))
        start_time = time.time()

        # Step 2: Set up the Rich progress bar
        with Progress(
            "[progress.description]{task.description}",
            BarColumn(),
            DownloadColumn(),
            TransferSpeedColumn(),
            TimeRemainingColumn(),
            console=console,
        ) as progress:
            task = progress.add_task(f" ⬇️\n📦 {label}", total=total)

            # Step 3: Stream download and update progress
            with open(dest_path, "wb") as f:
                for chunk in response.iter_content(chunk_size=1024):
                    if chunk:
                        f.write(chunk)
                        progress.update(task, advance=len(chunk))

        # Step 4: Print final stats
        duration = time.time() - start_time
        size_mb = round(total / 1024 / 1024, 2)
        console.print(f"\n[green]✅ Downloaded[/green] :sparkles: [dim]{os.path.basename(dest_path)}[/dim]")
        console.print(f"\n[cyan]📦 Size:[/] {size_mb} MB [cyan]⏱️ Time:[/] {round(duration, 2)} sec")
        console.print(Rule(style="dim"))
        print("\a")  # Optional terminal beep

        return True

    except Exception as e:
        # Step 5: Handle any errors gracefully
        console.print(f"[bold red]❌ Download error:[/bold red] {e}")
        return False