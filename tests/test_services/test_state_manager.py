from flu.services.state_manager import save_flu_state, load_flu_state
import os

def test_save_and_load_flu_state(tmp_path, monkeypatch):
    # Patch the STATE_FILE path to a temp file
    monkeypatch.setattr('flu.services.state_manager.STATE_FILE', str(tmp_path / "state.json"))

    save_flu_state("3.29.3", "stable")
    data = load_flu_state()

    assert data["current_version"] == "3.29.3"
    assert data["current_channel"] == "stable"