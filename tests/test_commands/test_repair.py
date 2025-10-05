# from flu.commands.repair import handle_repair
#
# def test_handle_repair_no_state(monkeypatch, capsys):
#     monkeypatch.setattr('flu.services.state_manager.load_flu_state', lambda: None)
#     handle_repair()
#     captured = capsys.readouterr()
#     assert "No saved Flu-managed Flutter version found" in captured.out
