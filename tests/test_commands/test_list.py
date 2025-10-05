import os
import tempfile
import shutil
from flu.commands.list_ import ListCommand
import pytest


def test_list_versions(monkeypatch, capsys):
    temp_home = tempfile.mkdtemp()
    versions_dir = os.path.join(temp_home, "flutter_versions")
    flutter_dir = os.path.join(versions_dir, "flutter_3.24.5_stable", "flutter", "bin")
    os.makedirs(flutter_dir, exist_ok=True)

    # 🛠 Create dummy flutter executable
    flutter_exe = os.path.join(flutter_dir, "flutter")
    with open(flutter_exe, "w") as f:
        f.write("#!/bin/bash\necho 'Flutter dummy'")

    os.chmod(flutter_exe, 0o755)  # 🛠 Make it executable!

    monkeypatch.setenv("HOME", temp_home)

    ListCommand()([])

    output = capsys.readouterr().out
    assert f"📦 Installed Flutter SDKs:\n - flutter_3.24.5_stable\n" in output
