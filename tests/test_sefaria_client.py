import json

import pytest
import requests

from gematria.sefaria_client import SefariaClient, SefariaError


class _FakeResponse:
    def __init__(self, payload=None, status=200, raise_exc=None):
        self._payload = payload
        self.status_code = status
        self._raise_exc = raise_exc

    def raise_for_status(self):
        if self._raise_exc:
            raise self._raise_exc

    def json(self):
        return self._payload


class _FakeSession:
    def __init__(self, responses):
        self._responses = list(responses)
        self.calls = []

    def get(self, url, timeout=None):
        self.calls.append(url)
        response = self._responses.pop(0)
        if isinstance(response, Exception):
            raise response
        return response


def test_get_chapter_verses_fetches_and_parses_he_array(tmp_path):
    session = _FakeSession([_FakeResponse({"he": ["בְּרֵאשִׁית", "וְהָאָרֶץ"]})])
    client = SefariaClient(cache_dir=tmp_path / "cache", session=session)

    verses = client.get_chapter_verses("Genesis", 1)

    assert verses == ["בְּרֵאשִׁית", "וְהָאָרֶץ"]
    assert session.calls == ["https://www.sefaria.org/api/texts/Genesis.1"]


def test_get_chapter_verses_uses_cache_on_second_call(tmp_path):
    session = _FakeSession([_FakeResponse({"he": ["א"]})])
    client = SefariaClient(cache_dir=tmp_path / "cache", session=session)

    first = client.get_chapter_verses("Genesis", 1)
    second = client.get_chapter_verses("Genesis", 1)

    assert first == second == ["א"]
    assert len(session.calls) == 1  # second call served from cache


def test_get_chapter_verses_bypasses_cache_when_disabled(tmp_path):
    session = _FakeSession([
        _FakeResponse({"he": ["א"]}),
        _FakeResponse({"he": ["ב"]}),
    ])
    client = SefariaClient(cache_dir=tmp_path / "cache", session=session)

    client.get_chapter_verses("Genesis", 1)
    second = client.get_chapter_verses("Genesis", 1, use_cache=False)

    assert second == ["ב"]
    assert len(session.calls) == 2


def test_missing_he_field_raises_sefaria_error(tmp_path):
    session = _FakeSession([_FakeResponse({"text": ["English only"]})])
    client = SefariaClient(cache_dir=tmp_path / "cache", session=session)

    with pytest.raises(SefariaError):
        client.get_chapter_verses("Genesis", 1)


def test_network_failure_retries_then_raises(tmp_path, monkeypatch):
    monkeypatch.setattr("time.sleep", lambda *_: None)
    session = _FakeSession([
        requests.ConnectionError("boom"),
        requests.ConnectionError("boom"),
        requests.ConnectionError("boom"),
    ])
    client = SefariaClient(cache_dir=tmp_path / "cache", session=session)

    with pytest.raises(SefariaError):
        client.get_chapter_verses("Genesis", 1)
    assert len(session.calls) == 3


def test_get_book_chapters_iterates_range(tmp_path):
    session = _FakeSession([
        _FakeResponse({"he": ["ch1"]}),
        _FakeResponse({"he": ["ch2"]}),
        _FakeResponse({"he": ["ch3"]}),
    ])
    client = SefariaClient(cache_dir=tmp_path / "cache", session=session)

    chapters = client.get_book_chapters("Genesis", num_chapters=3, start=1)

    assert chapters == [["ch1"], ["ch2"], ["ch3"]]
