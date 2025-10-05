import os
import tempfile
from flu.commands.local_sdk import LocalSdkCommand


def test_local_version_file_missing(monkeypatch, capsys):
    monkeypatch.chdir(tempfile.mkdtemp())
    LocalSdkCommand()()
    output = capsys.readouterr().out
    assert "No .flutter-version" in output
