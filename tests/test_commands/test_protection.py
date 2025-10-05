from flu.commands.protection import prompt_user_for_protection

def test_prompt_user_for_protection(monkeypatch):
    # Simulate user saying "n" to protection
    monkeypatch.setattr('builtins.input', lambda _: "n")
    prompt_user_for_protection()
    # No assertion needed, just ensure no crash or errors