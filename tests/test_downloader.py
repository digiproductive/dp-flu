import pytest
from flu.downloader import _get_download_url


def test_get_download_url():
    version = "3.24.5"
    channel = "stable"
    url = _get_download_url(version, channel)
    assert "flutter_macos" in url
    assert version in url
    assert channel in url
