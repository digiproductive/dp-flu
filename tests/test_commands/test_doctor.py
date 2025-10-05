import tempfile
from flu.commands.doctor import DoctorCommand


def test_doctor_empty(monkeypatch, capsys):
    temp_home = tempfile.mkdtemp()
    monkeypatch.setenv("HOME", temp_home)

    # 👇 Mock input() so that when Flu Doctor asks "Would you like to install?" → we auto-answer "n"
    monkeypatch.setattr("builtins.input", lambda _: "n")

    DoctorCommand()()

    captured = capsys.readouterr()
    assert "⚡ Flu detected no Flutter installation" in captured.out
