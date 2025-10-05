import os
import subprocess


def fix_flutter_sdk_permissions(sdk_root: str, quiet: bool = True) -> None:
    """
    Fix executable permissions across all important files inside a Flutter SDK.

    Args:
        sdk_root (str): Path to the root of Flutter SDK.
        quiet (bool): If True, suppress output.
    """
    if not os.path.exists(sdk_root):
        if not quiet:
            print(f"⚠️ SDK root not found: {sdk_root}")
        return

    # Collect targets
    targets = []
    for root, _, files in os.walk(sdk_root):
        for file in files:
            if (
                file.endswith(".sh")
                or file.endswith(".bat")
                or file in ("flutter", "dart", "dartaotruntime", "impellerc")
            ):
                targets.append(os.path.join(root, file))

    # Fix permissions
    for filepath in targets:
        try:
            subprocess.run(["chmod", "755", filepath], check=True)
            subprocess.run(
                ["xattr", "-d", "com.apple.quarantine", filepath], check=False
            )
            if not quiet:
                print(f"🔧 Fixed: {filepath}")
        except subprocess.CalledProcessError as e:
            if not quiet:
                print(f"❌ Failed to fix {filepath}: {e}")
