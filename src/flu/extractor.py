import os
import time
import zipfile
from rich.console import Console
from rich.rule import Rule
from flu.services.permissions_helper import fix_flutter_sdk_permissions

console = Console()


def extract_zip(zip_path: str, extract_to: str) -> None:
    """
    Extract a ZIP archive to a target directory, fix extracted permissions, and report extraction details.

    Args:
        zip_path (str): Path to the ZIP archive file.
        extract_to (str): Directory where contents will be extracted.

    Returns:
        None
    """
    try:
        # Step 1: Record start time
        start = time.time()

        # Step 2: Open the ZIP file
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            # Step 3: Extract all contents to target directory
            zip_ref.extractall(extract_to)

        # Step 4: Fix permissions inside the extracted directory
        fix_flutter_sdk_permissions(extract_to)

        # Step 5: Calculate extraction duration and archive size
        duration = round(time.time() - start, 2)
        size_mb = round(os.path.getsize(zip_path) / 1024 / 1024, 2)

        # Step 6: Print extraction details
        console.print(f"[green]🗃️ Extracted[/green] to: [dim]{extract_to}[/dim]")
        console.print(
            f"[cyan]📦 Archive size:[/] {size_mb} MB   [cyan]⏱️ Time:[/] {duration} sec"
        )
        console.print(Rule(style="dim"))

        # Step 7: Optional terminal sound
        print("\a")

    except Exception as e:
        # Step 8: Handle extraction errors
        console.print(f"[bold red]❌ Failed to extract ZIP:[/bold red] {e}")
