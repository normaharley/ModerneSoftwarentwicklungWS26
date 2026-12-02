"""prüft den bedienbaren ablauf des terminalbeispiels."""

import builtins
from collections.abc import Iterator

import pytest

from modernesoftwarentwicklungws26 import demo
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import EinladungscodeWert


def test_demo_registrieren_abstimmen_und_aendern(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """meldet eine person an und prüft, dass ihre geänderte stimme gezählt wird."""
    monkeypatch.setattr(EinladungscodeWert, "neu", lambda: EinladungscodeWert("0123456789AB"))
    eingaben: Iterator[str] = iter(
        [
            "1",
            "test",
            "test@example.org",
            "testpasswort",
            "2",
            "test@example.org",
            "testpasswort",
            "3",
            "0123456789AB",
            "5",
            "1",
            "6",
            "2",
            "8",
        ]
    )
    monkeypatch.setattr(builtins, "input", lambda prompt: next(eingaben))
    demo.main()
    ausgabe = capsys.readouterr().out
    assert "konto verifiziert" in ausgabe
    assert "deine stimme wurde geändert" in ausgabe
    assert "ja: 0" in ausgabe
    assert "nein: 1" in ausgabe
