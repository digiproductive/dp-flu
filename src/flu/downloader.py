import os
import time
import asyncio
import httpx
from rich.console import Console
from rich.progress import (
    Progress,
    BarColumn,
    DownloadColumn,
    TransferSpeedColumn,
    TimeRemainingColumn,
)
from rich.rule import Rule
import platform

console = Console()


def _get_download_url(version: str, channel: str) -> str:
    """This function constructs the URL for Flutter SDK version based on the
    operating system and architecture. It supports macOS (both Intel and ARM),
    Linux, and Windows. The URL is formatted to point to the official Flutter storage bucket.
    The function raises a RuntimeError if the operating system is not supported.

    Args:
        version (str): Flutter version (e.g., "3.29.3").
        channel (str): Flutter channel (e.g., "stable", "beta").

    Returns:
        str: Full download URL.
    """
    system: str = platform.system()
    machine: str = platform.machine()

    if system == "Darwin":
        platform_tag = "macos"
        platform_zip_tag = platform_tag if machine == "x86_64" else "macos_arm64"
        macos_sdk_download_link: str = (
            f"https://storage.googleapis.com/flutter_infra_release/releases/{channel}/{platform_tag}/flutter_{platform_zip_tag}_{version}-{channel}.zip"
        )
        return macos_sdk_download_link

    elif system == "Linux":
        platform_tag = "linux"
        linux_sdk_download_link = f"https://storage.googleapis.com/flutter_infra_release/releases/{channel}/{platform_tag}/flutter_{platform_tag}_{version}-{channel}.zip"
        return linux_sdk_download_link

    elif system == "Windows":
        platform_tag = "windows"
        windows_sdk_download_link = f"https://storage.googleapis.com/flutter_infra_release/releases/{channel}/{platform_tag}/flutter_{platform_tag}_{version}-{channel}.zip"
        return windows_sdk_download_link
    else:
        raise RuntimeError(f"Unsupported OS: {system}")


async def _async_download_with_progress(url: str, dest_path: str, label: str) -> bool:
    """
    Download a file asynchronously with a rich progress bar.

    Args:
        url (str): URL to download.
        dest_path (str): Local file path to save.
        label (str): Label to show in the progress bar.

    Returns:
        bool: True if download succeeds, False otherwise.
    """
    try:
        async with httpx.AsyncClient(http2=True, timeout=30.0) as client:
            async with client.stream("GET", url) as response:

                if response.status_code != 200:
                    console.print(
                        f"[bold red]❌ HTTP {response.status_code} while downloading {url}[/bold red]"
                    )
                    return False

                total = int(response.headers.get("content-length", 0))
                start_time = time.time()

                os.makedirs(os.path.dirname(dest_path), exist_ok=True)

                with Progress(
                    "[progress.description]{task.description}",
                    BarColumn(),
                    DownloadColumn(),
                    TransferSpeedColumn(),
                    TimeRemainingColumn(),
                    console=console,
                ) as progress:
                    task = progress.add_task(f"⬇️\n📦 {label}", total=total)

                    with open(dest_path, "wb") as f:
                        async for chunk in response.aiter_bytes(
                            chunk_size=256 * 1024
                        ):  # 256 KB
                            if chunk:
                                f.write(chunk)
                                progress.update(task, advance=len(chunk))

                duration = time.time() - start_time
                size_mb = round(total / 1024 / 1024, 2)

                console.print(
                    f"\n[green]✅ Downloaded[/green] :sparkles: [dim]{os.path.basename(dest_path)}[/dim]"
                )
                console.print(
                    f"[cyan]📦 Size:[/] {size_mb} MB  [cyan]⏱️ Time:[/] {round(duration, 2)} sec"
                )
                console.print(Rule(style="dim"))
                print("\a")  # Terminal beep (optional)

                return True

    except Exception as e:
        console.print(f"[bold red]❌ Download error:[/bold red] {e}")
        return False


def download_flutter_sdk(version: str, channel: str) -> str | None:
    """
    Download the Flutter SDK for a specific version and channel.

    Args:
        version (str): Flutter version (e.g., "3.29.3").
        channel (str): Flutter channel (e.g., "stable", "beta").

    Returns:
        str | None: Path to downloaded file, or None on failure.
    """

    # Step 1: Prepare URL and download destination
    url: str = _get_download_url(version, channel)
    filename: str = f"{extract_filename_from_url(url)}.zip"
    download_path: str = os.path.expanduser(f"~/flutter_versions/{filename}")

    # Step 2: Start async download
    label: str = f" Flutter SDK {version} ({channel}) : {filename}"
    success: bool = asyncio.run(
        _async_download_with_progress(url, download_path, label)
    )

    # Step 3: Return result
    if success:
        return download_path
    return None


def extract_filename_from_url(url: str) -> str:
    """
    Extract the filename from a URL by returning everything after the last '/'.

    Args:
        url (str): The URL string to extract the filename from.

    Returns:
        str: The filename (e.g., 'flutter_macos_3.29.3-stable.zip')
    """
    return url.rsplit("/", 1)[-1]
