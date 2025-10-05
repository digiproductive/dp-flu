import os
import tempfile
import shutil
from flu.commands.remove import RemoveCommand


def test_remove_without_args(capsys):
    RemoveCommand()([])
    output = capsys.readouterr().out
    assert "Usage" in output


def test_remove_nonexistent(monkeypatch, capsys):
    temp_home = tempfile.mkdtemp()
    monkeypatch.setenv("HOME", temp_home)
    RemoveCommand()(["3.0.0", "stable", "--yes"])
    output = capsys.readouterr().out
    assert "not found" in output
