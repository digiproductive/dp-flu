from flu.commands.use import UseCommand


def test_use_missing_args(capsys):
    UseCommand()([])
    output = capsys.readouterr().out
    assert "Usage" in output
