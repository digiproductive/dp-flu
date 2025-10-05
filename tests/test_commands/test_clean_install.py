import os
import tempfile
from flu.commands.clean_uninstall import clean_uninstall
from pathlib import Path


def test_clean_install(monkeypatch, capsys):
    temp_home = tempfile.mkdtemp()
    monkeypatch.setenv("HOME", temp_home)
    monkeypatch.chdir(temp_home)

    # Setup fake files to delete
    (Path(temp_home) / "flutter_versions").mkdir()
    (Path(temp_home) / ".flu").mkdir()
    (Path(temp_home) / "flutter").symlink_to("/fake/flutter")
    local_symlink = Path(temp_home) / "flutter_sdk"
    local_symlink.symlink_to("/fake/local")

    # 🛠 Create fake file inside .flu
    (Path(temp_home) / ".flu" / "dummy.txt").write_text("dummy content")

    # Simulate user confirming the wipe
    monkeypatch.setattr("builtins.input", lambda *args, **kwargs: "y")

    clean_uninstall([])

    # Check output
    output = capsys.readouterr().out
    assert "Deleted" in output or "Removed" in output
    assert not os.path.exists(os.path.join(temp_home, "flutter_versions"))
    assert not os.path.exists(os.path.join(temp_home, ".flu"))
