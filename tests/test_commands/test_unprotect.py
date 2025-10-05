from flu.commands.unprotect import UnprotectCommand


def test_handle_unprotect_no_alias(monkeypatch, tmp_path, capsys):
    # Simulate a shell config with no alias
    shell_config = tmp_path / ".zshrc"
    shell_config.write_text("export PATH=$PATH:/some/path\n")

    home = tmp_path
    monkeypatch.setenv("HOME", str(home))

    UnprotectCommand()()
    captured = capsys.readouterr()
    assert "No Flu alias found" in captured.out
