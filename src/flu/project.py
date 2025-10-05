from pathlib import Path


def read_flutter_version_file(project_dir: Path = Path.cwd()) -> str | None:
    """
    Read the .flutter-version file in the specified project directory.

    This file tells Flu which Flutter SDK version and channel the project expects.
    It should contain a value like "3.29.3-stable".

    Args:
        project_dir (Path, optional): The directory to look for the .flutter-verswwion file.
                                      Defaults to the current working directory.

    Returns:
        str | None: The Flutter version string if found, otherwise None.
    """
    # Step 1: Build the path to the .flutter-version file
    version_file = project_dir / ".flutter-version"

    # Step 2: Check if the file exists
    if version_file.exists():
        # Step 3: Read and return the file contents
        return version_file.read_text().strip()

    # Step 4: If not found, return None
    return None
