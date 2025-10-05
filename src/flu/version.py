import requests
from rich.console import Console

console = Console()


def get_latest_flutter_version(channel: str) -> str | None:
    """
    Fetch the latest Flutter SDK version for a given release channel.

    Args:
        channel (str): The Flutter release channel ("stable", "beta", "dev").

    Returns:
        str | None: Latest Flutter version string (e.g., "3.29.3") if found, else None.
    """
    # Step 1: Normalize the channel name to lowercase
    channel = channel.lower()

    # Step 2: Set the Flutter releases index URL
    url = "https://storage.googleapis.com/flutter_infra_release/releases/releases_macos.json"

    try:
        # Step 3: Fetch release data from Flutter server
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        # Step 4: Parse JSON response
        data = response.json()

        # Step 5: Get the hash for the current release of the given channel
        current_hash = data.get("current_release", {}).get(channel)
        if not current_hash:
            console.print(
                f"🙅 [bold red]No current release found for channel {channel}[/bold red]."
            )
            return None

        # Step 6: Search the releases list for the matching version by hash
        releases = data.get("releases", [])
        for release in releases:
            if release.get("hash") == current_hash:
                return release.get("version")

        # Step 7: If no matching hash was found
        console.print(
            f"❌ [bold red]Could not find matching release for hash {current_hash}.[/bold red]"
        )
        return None

    except Exception as e:
        # Step 8: Handle network or parsing errors
        console.print(
            f"❌ [bold red]Error fetching latest Flutter version:[/bold red] {e}"
        )
        return None
