import tempfile
from flu.commands.current_sdk import CurrentSdkCommand


def test_current_symlinks(monkeypatch, capsys):
    temp_home = tempfile.mkdtemp()
    monkeypatch.setenv("HOME", temp_home)
    monkeypatch.chdir(temp_home)  # Change to temp_home to avoid issues with symlinks
    CurrentSdkCommand()()
    output = capsys.readouterr().out
    assert "Current Flutter SDK settings" in output
