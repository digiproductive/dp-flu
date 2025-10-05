from flu.commands.flutter_proxy import FlutterProxyCommand


def test_flutter_proxy_upgrade_blocked(capsys):
    args = ["flutter", "upgrade"]
    FlutterProxyCommand()(args)
    captured = capsys.readouterr()
    assert "Flutter upgrade is disabled" in captured.out


def test_flutter_proxy_other_command(monkeypatch):
    import subprocess

    # Patch subprocess.run to simulate a successful flutter command execution
    monkeypatch.setattr(subprocess, "run", lambda *a, **kw: None)
    args = ["flutter", "pub", "get"]
    FlutterProxyCommand()(args)
    # No exception means success
