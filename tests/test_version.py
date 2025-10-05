from flu.version import get_latest_flutter_version

def test_get_latest_flutter_version(monkeypatch):
    def mock_get(*args, **kwargs):
        class MockResponse:
            status_code = 200

            def raise_for_status(self):
                pass  # simulate success

            def json(self):
                return {
                    "base_url": "https://storage.googleapis.com/flutter_infra_release/releases",
                    "current_release": {
                        "stable": "mock-stable-hash",
                        "beta": "mock-beta-hash"
                    },
                    "releases": [
                        {
                            "hash": "mock-stable-hash",
                            "channel": "stable",
                            "version": "3.29.3"
                        },
                        {
                            "hash": "mock-beta-hash",
                            "channel": "beta",
                            "version": "3.30.0-beta.1"
                        }
                    ]
                }
        return MockResponse()

    import requests
    monkeypatch.setattr(requests, "get", mock_get)

    version = get_latest_flutter_version("stable")
    assert version == "3.29.3"

    version = get_latest_flutter_version("beta")
    assert version == "3.30.0-beta.1"