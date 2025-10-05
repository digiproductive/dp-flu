import os
import platform
import pytest
from flu.symlink import create_symlink


@pytest.mark.skipif(
    platform.system() == "Windows", reason="Symlinks behave differently on Windows"
)
def test_create_symlink(tmp_path):
    # Create fake flutter dir
    flutter_dir = tmp_path / "flutter_versions" / "flutter_3.24.5_stable" / "flutter"
    flutter_dir.mkdir(parents=True)

    # Patch HOME
    monkey_home = str(tmp_path)
    os.environ["HOME"] = monkey_home

    create_symlink("3.24.5", "stable")

    link_path = tmp_path / "flutter"
    assert link_path.is_symlink()
    assert link_path.resolve() == flutter_dir.resolve()
