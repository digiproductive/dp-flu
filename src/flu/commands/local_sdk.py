import os
from flu.project import read_flutter_version_file
from flu.downloader import download_flutter_sdk
from flu.extractor import extract_zip


class LocalSdkCommand:
    def __call__(self, _args: list[str] = None) -> None:
        """
        Handle the 'flu local' command.

        Checks for a `.flutter-version` file in the project,
        links the correct SDK if installed,
        otherwise prompts to download and install it automatically.
        """
        # Step 1: Read .flutter-version file
        version_string = read_flutter_version_file()
        if not version_string:
            print("❌ No .flutter-version file found.")
            return

        # Step 2: Extract version and channel
        try:
            version, channel = version_string.split("-")
        except ValueError:
            print(f"❌ Invalid format in .flutter-version: {version_string}")
            return

        # Step 3: Prepare SDK and project link paths
        home = os.path.expanduser("~")
        sdk_path = os.path.join(
            home, f"flutter_versions/flutter_{version}_{channel}/flutter"
        )
        project_symlink = os.path.join(os.getcwd(), "flutter_sdk")

        # Step 4: Check if SDK is already installed
        if os.path.exists(sdk_path):
            # Step 5: If project symlink exists, remove it
            if os.path.islink(project_symlink) or os.path.exists(project_symlink):
                os.unlink(project_symlink)

            # Step 6: Create new symlink pointing to the correct SDK
            os.symlink(sdk_path, project_symlink)
            print(f"✅ Linked local flutter_sdk → {sdk_path}")
            print("💡 Use [cyan]./flutter_sdk/bin/flutter[/cyan] in this project")

        else:
            # Step 7: SDK not installed, offer to download
            response = (
                input(
                    f"❓ Flutter {version} ({channel}) not installed. Install now? [y/N]: "
                )
                .strip()
                .lower()
            )

            if response == "y":
                # Step 8: Download the SDK
                zip_path = download_flutter_sdk(version, channel)
                if zip_path:
                    # Step 9: Extract the archive
                    extract_to = zip_path.replace(".zip", "")
                    extract_zip(zip_path, extract_to)

                    # Step 10: Cleanup ZIP file
                    os.remove(zip_path)

                    print(f"✅ Installed Flutter {version} ({channel})")
                else:
                    print("❌ Download failed.")
            else:
                print("❌ Flutter SDK installation skipped.")
