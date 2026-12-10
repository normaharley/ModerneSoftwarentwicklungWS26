"""Prüft den Ablauf der Terminal-Demo von der Registrierung bis zum Ergebnis."""

import builtins
from collections.abc import Iterator

import pytest

from modernesoftwarentwicklungws26 import demo
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import EinladungscodeWert

REGISTRIEREN = ["1", "Test", "test@example.org", "testpasswort"]
ADRESSE = ["Rathausstraße", "1", "26789", "Leer"]
ANMELDEN = ["2", "test@example.org", "testpasswort"]
VERIFIZIEREN = ["3", "0123456789AB"]


def starte_demo(
    eingaben: list[str], monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> str:
    monkeypatch.setattr(EinladungscodeWert, "neu", lambda: EinladungscodeWert("0123456789AB"))
    folge: Iterator[str] = iter(eingaben)

    def eingabe(prompt: str) -> str:
        try:
            return next(folge)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr(builtins, "input", eingabe)
    demo.main()
    return capsys.readouterr().out


def test_registrieren_abstimmen_aendern_und_auswerten(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    eingaben = REGISTRIEREN + ADRESSE + ANMELDEN + VERIFIZIEREN + ["5", "1", "6", "2", "8"]
    ausgabe = starte_demo(eingaben, monkeypatch, capsys)
    assert "Einladungscode aus dem Brief: 0123456789AB" in ausgabe
    assert "Konto verifiziert." in ausgabe
    assert "Deine Stimme wurde geändert." in ausgabe
    assert "Ja: 0" in ausgabe
    assert "Nein: 1" in ausgabe


def test_ohne_anmeldung_und_bei_falschen_eingaben(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    eingaben = ["3", "5", "4", "0"] + ANMELDEN + ["7", "9"]
    ausgabe = starte_demo(eingaben, monkeypatch, capsys)
    assert ausgabe.count("Bitte zuerst anmelden.") == 2
    assert "Soll ein neuer Park entstehen?" in ausgabe
    assert "Bitte eine Zahl von 1 bis 9 eingeben." in ausgabe
    assert "Nicht möglich: E-Mail-Adresse oder Passwort ist falsch" in ausgabe
    assert "Abgemeldet." in ausgabe


def test_ungueltige_antwort_und_ende_der_eingabe(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    eingaben = REGISTRIEREN + ADRESSE + ANMELDEN + ["5", "3"]
    ausgabe = starte_demo(eingaben, monkeypatch, capsys)
    assert "Bitte 1 oder 2 eingeben." in ausgabe
    assert "Eingabe beendet." in ausgabe
