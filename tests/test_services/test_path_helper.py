import os
import tempfile
from flu.services.path_helper import detect_shell, ensure_flutter_in_path


def test_detect_shell_zsh(monkeypatch):
    """Test that detect_shell returns .zshrc for ZSH shells."""
    monkeypatch.setenv("SHELL", "/bin/zsh")
    assert detect_shell() == ".zshrc"

def test_detect_shell_bash(monkeypatch):
    """Test that detect_shell returns .bashrc for BASH shells."""
    monkeypatch.setenv("SHELL", "/bin/bash")
    assert detect_shell() == ".bashrc"

def test_detect_shell_unknown(monkeypatch):
    """Test that detect_shell returns None for unknown shells."""
    monkeypatch.setenv("SHELL", "/bin/fish")
    assert detect_shell() is None

def test_ensure_flutter_in_path(monkeypatch, capsys):
    """Simulate that no PATH exists and test PATH addition."""
    temp_home = tempfile.mkdtemp()
    fake_profile = os.path.join(temp_home, ".zshrc")

    monkeypatch.setenv("HOME", temp_home)
    monkeypatch.setenv("SHELL", "/bin/zsh")
    monkeypatch.setattr("builtins.input", lambda _: "y")  # Simulate user typing 'y'

    # Run the function
    ensure_flutter_in_path()

    # Check the file was created
    with open(fake_profile) as f:
        content = f.read()
        assert 'export PATH="$HOME/flutter/bin:$PATH"' in content

    # Check console output
    output = capsys.readouterr().out
    assert "Flutter bin path added" in output
