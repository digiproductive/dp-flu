from flu.commands.install import InstallCommand


def test_install_missing_args(capsys):
    InstallCommand()([])
    output = capsys.readouterr().out
    assert "Usage" in output
