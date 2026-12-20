"""TDD-Tests für den Aggregate ``Abstimmung`` (Invarianten aus Übung 3, Kap. 4; Übung 4, V2/V8)."""

from collections.abc import Sequence
from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    AbstimmungGestartet,
    Abstimmungsoption,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet, StichtagErreicht
from modernesoftwarentwicklungws26.shared.ids import OptionId

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
START = datetime(2026, 12, 15, 8, 0, tzinfo=UTC)
ENDE = datetime(2026, 12, 22, 18, 0, tzinfo=UTC)
SEKUNDE = timedelta(seconds=1)


def neue_abstimmung(
    titel: str = "Soll ein neuer Park entstehen?",
    optionen: Sequence[str] = ("Ja", "Nein"),
    stichtag: datetime = STICHTAG,
    startzeit: datetime = START,
    endzeit: datetime = ENDE,
) -> Abstimmung:
    return Abstimmung.erstellen(titel, "Beschreibung", list(optionen), stichtag, startzeit, endzeit)


def aktive_abstimmung() -> Abstimmung:
    abstimmung = neue_abstimmung()
    abstimmung.starten(START)
    abstimmung.ereignisse_abholen()
    return abstimmung


# --- erstellen ---------------------------------------------------------------


def test_erstellen_legt_einen_entwurf_an() -> None:
    abstimmung = neue_abstimmung()
    assert abstimmung.status is Abstimmungsstatus.ENTWURF
    assert abstimmung.titel == "Soll ein neuer Park entstehen?"
    assert abstimmung.beschreibung == "Beschreibung"
    assert [option.bezeichnung for option in abstimmung.optionen] == ["Ja", "Nein"]
    assert (abstimmung.stichtag, abstimmung.startzeit, abstimmung.endzeit) == (
        STICHTAG,
        START,
        ENDE,
    )
    assert abstimmung.stichtag_gemeldet is False
    assert abstimmung.ereignisse_abholen() == []


def test_jede_option_bekommt_eine_eigene_id() -> None:
    erste, zweite = neue_abstimmung().optionen
    assert isinstance(erste.id, OptionId)
    assert erste.id != zweite.id


@pytest.mark.parametrize("titel", ["", "   ", "\n"])
def test_lehnt_leeren_titel_ab(titel: str) -> None:
    with pytest.raises(ValueError, match="Titel"):
        neue_abstimmung(titel=titel)


def test_lehnt_leere_optionsbezeichnung_ab() -> None:
    with pytest.raises(ValueError, match="Bezeichnung"):
        Abstimmungsoption(OptionId.neu(), "  ")


def test_braucht_mindestens_zwei_optionen() -> None:
    with pytest.raises(ValueError, match="zwei Optionen"):
        neue_abstimmung(optionen=["Ja"])


def test_lehnt_doppelte_bezeichnung_ab() -> None:
    with pytest.raises(ValueError, match="doppelt"):
        neue_abstimmung(optionen=["Ja", "Nein", "Ja"])


def test_stichtag_muss_vor_der_startzeit_liegen() -> None:
    with pytest.raises(ValueError, match="Stichtag"):
        neue_abstimmung(stichtag=START)


def test_endzeit_muss_nach_der_startzeit_liegen() -> None:
    with pytest.raises(ValueError, match="Endzeit"):
        neue_abstimmung(endzeit=START)


@pytest.mark.parametrize(
    ("stichtag", "startzeit", "endzeit"),
    [
        (STICHTAG.replace(tzinfo=None), START, ENDE),
        (STICHTAG, START.replace(tzinfo=None), ENDE),
        (STICHTAG, START, ENDE.replace(tzinfo=None)),
    ],
)
def test_zeitpunkte_brauchen_eine_zeitzone(
    stichtag: datetime, startzeit: datetime, endzeit: datetime
) -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        neue_abstimmung(stichtag=stichtag, startzeit=startzeit, endzeit=endzeit)


def test_zustand_ist_nur_ueber_fachmethoden_aenderbar() -> None:
    abstimmung = neue_abstimmung()
    with pytest.raises(AttributeError):
        abstimmung.status = Abstimmungsstatus.AKTIV  # type: ignore[misc]


# --- bearbeiten --------------------------------------------------------------


def test_entwurf_kann_bearbeitet_werden() -> None:
    abstimmung = neue_abstimmung()
    abstimmung.bearbeiten("Wo soll der Park entstehen?", "Neu", ["Nord", "Süd", "Ost"])
    assert abstimmung.titel == "Wo soll der Park entstehen?"
    assert abstimmung.beschreibung == "Neu"
    assert [option.bezeichnung for option in abstimmung.optionen] == ["Nord", "Süd", "Ost"]


def test_bearbeiten_prueft_dieselben_regeln_wie_erstellen() -> None:
    abstimmung = neue_abstimmung()
    with pytest.raises(ValueError, match="zwei Optionen"):
        abstimmung.bearbeiten("Frage", "", ["Ja"])
    assert [option.bezeichnung for option in abstimmung.optionen] == ["Ja", "Nein"]


def test_ab_aktiv_ist_der_inhalt_unveraenderlich() -> None:
    abstimmung = aktive_abstimmung()
    with pytest.raises(ValueError, match="Entwurf"):
        abstimmung.bearbeiten("Andere Frage", "", ["Ja", "Nein"])


# --- stichtag_melden (Übung 4, V8) -------------------------------------------


def test_stichtag_melden_erzeugt_stichtag_erreicht() -> None:
    abstimmung = neue_abstimmung()
    abstimmung.stichtag_melden(STICHTAG)
    assert abstimmung.stichtag_gemeldet is True
    assert abstimmung.ereignisse_abholen() == [StichtagErreicht(STICHTAG, abstimmung.id, STICHTAG)]


def test_stichtag_wird_nur_einmal_gemeldet() -> None:
    abstimmung = neue_abstimmung()
    abstimmung.stichtag_melden(STICHTAG)
    abstimmung.stichtag_melden(STICHTAG + SEKUNDE)
    assert len(abstimmung.ereignisse_abholen()) == 1


def test_stichtag_melden_vor_dem_stichtag_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Stichtag"):
        neue_abstimmung().stichtag_melden(STICHTAG - SEKUNDE)


# --- starten und beenden -----------------------------------------------------


def test_starten_ab_startzeit_erzeugt_abstimmung_gestartet() -> None:
    abstimmung = neue_abstimmung()
    abstimmung.starten(START)
    assert abstimmung.status is Abstimmungsstatus.AKTIV
    assert abstimmung.ereignisse_abholen() == [AbstimmungGestartet(START, abstimmung.id)]


def test_starten_vor_der_startzeit_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Startzeit"):
        neue_abstimmung().starten(START - SEKUNDE)


def test_nur_ein_entwurf_kann_gestartet_werden() -> None:
    with pytest.raises(ValueError, match="Entwurf"):
        aktive_abstimmung().starten(START)


def test_beenden_erzeugt_abstimmung_beendet_mit_titel_und_optionen() -> None:
    abstimmung = aktive_abstimmung()
    abstimmung.beenden(ENDE)
    ja, nein = abstimmung.optionen
    assert abstimmung.status is Abstimmungsstatus.BEENDET
    assert abstimmung.ereignisse_abholen() == [
        AbstimmungBeendet(
            ENDE,
            abstimmung.id,
            "Soll ein neuer Park entstehen?",
            ((ja.id, "Ja"), (nein.id, "Nein")),
        )
    ]


def test_beenden_vor_der_endzeit_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Endzeit"):
        aktive_abstimmung().beenden(ENDE - SEKUNDE)


def test_nur_eine_aktive_abstimmung_kann_beendet_werden() -> None:
    with pytest.raises(ValueError, match="aktive"):
        neue_abstimmung().beenden(ENDE)


def test_status_wechselt_nie_zurueck() -> None:
    abstimmung = aktive_abstimmung()
    abstimmung.beenden(ENDE)
    with pytest.raises(ValueError, match="im Entwurf"):
        abstimmung.starten(ENDE)


def test_ereignisse_abholen_leert_die_liste() -> None:
    abstimmung = neue_abstimmung()
    abstimmung.starten(START)
    abstimmung.ereignisse_abholen()
    assert abstimmung.ereignisse_abholen() == []


# --- ist_offen ---------------------------------------------------------------


@pytest.mark.parametrize(
    ("zeitpunkt", "erwartet"),
    [(START, True), (ENDE - SEKUNDE, True), (ENDE, False), (START - SEKUNDE, False)],
)
def test_offen_nur_im_zeitraum_einer_aktiven_abstimmung(
    zeitpunkt: datetime, erwartet: bool
) -> None:
    assert aktive_abstimmung().ist_offen(zeitpunkt) is erwartet


def test_entwurf_ist_nie_offen() -> None:
    assert neue_abstimmung().ist_offen(START) is False


# --- Zeitzone (Übung 4, R2) --------------------------------------------------


@pytest.mark.parametrize("methode", ["stichtag_melden", "starten", "beenden", "ist_offen"])
def test_jetzt_ohne_zeitzone_wird_abgelehnt(methode: str) -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        getattr(aktive_abstimmung(), methode)(datetime(2026, 12, 23, 12, 0))
