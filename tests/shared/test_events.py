"""TDD-Tests für die Domain-Events und den Publisher im Shared Kernel."""

import dataclasses
from datetime import UTC, datetime

import pytest

from modernesoftwarentwicklungws26.shared.events import (
    AbstimmungBeendet,
    DomainEvent,
    InProcessPublisher,
    StichtagErreicht,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId

JETZT = datetime(2026, 11, 17, 12, 0, tzinfo=UTC)
STICHTAG = datetime(2026, 11, 1, tzinfo=UTC)


@dataclasses.dataclass(frozen=True)
class BeispielEvent(DomainEvent):
    abstimmung_id: AbstimmungId


def test_domain_event_traegt_nur_den_zeitpunkt() -> None:
    # Übung 4, V4 abgelehnt: keine Metadaten wie `ausgeloest_von`, sonst könnte ein
    # Event eine Stimme mit einer Person verknüpfen (Wahlgeheimnis).
    assert [feld.name for feld in dataclasses.fields(DomainEvent)] == ["zeitpunkt"]


def test_event_traegt_zeitpunkt_und_nutzdaten() -> None:
    abstimmung_id = AbstimmungId.neu()
    event = BeispielEvent(JETZT, abstimmung_id)
    assert isinstance(event, DomainEvent)
    assert (event.zeitpunkt, event.abstimmung_id) == (JETZT, abstimmung_id)


def test_events_sind_gleich_nach_wert() -> None:
    abstimmung_id = AbstimmungId.neu()
    assert BeispielEvent(JETZT, abstimmung_id) == BeispielEvent(JETZT, abstimmung_id)


def test_event_ist_unveraenderlich() -> None:
    event = BeispielEvent(JETZT, AbstimmungId.neu())
    with pytest.raises(dataclasses.FrozenInstanceError):
        event.zeitpunkt = datetime(2027, 1, 1, tzinfo=UTC)  # type: ignore[misc]


# --- Integration-Events (Übung 4, Aufgabe 1) ---------------------------------


def test_stichtag_erreicht_traegt_abstimmung_und_stichtag() -> None:
    assert issubclass(StichtagErreicht, DomainEvent)
    felder = [feld.name for feld in dataclasses.fields(StichtagErreicht)]
    assert felder == ["zeitpunkt", "abstimmung_id", "stichtag"]


def test_abstimmung_beendet_traegt_titel_und_optionen() -> None:
    assert issubclass(AbstimmungBeendet, DomainEvent)
    felder = [feld.name for feld in dataclasses.fields(AbstimmungBeendet)]
    assert felder == ["zeitpunkt", "abstimmung_id", "titel", "optionen"]


def test_integration_events_sind_unveraenderlich() -> None:
    event = AbstimmungBeendet(JETZT, AbstimmungId.neu(), "Frage", ((OptionId.neu(), "Ja"),))
    with pytest.raises(dataclasses.FrozenInstanceError):
        event.titel = "Andere Frage"  # type: ignore[misc]


# --- InProcessPublisher (Übung 4, V3) ----------------------------------------


def test_publisher_stellt_event_nur_den_abonnenten_seines_typs_zu() -> None:
    publisher = InProcessPublisher()
    erhalten: list[StichtagErreicht] = []
    publisher.abonniere(StichtagErreicht, erhalten.append)
    stichtag = StichtagErreicht(JETZT, AbstimmungId.neu(), STICHTAG)
    publisher.veroeffentliche(stichtag)
    publisher.veroeffentliche(BeispielEvent(JETZT, AbstimmungId.neu()))
    assert erhalten == [stichtag]


def test_publisher_ruft_alle_abonnenten_in_reihenfolge_auf() -> None:
    publisher = InProcessPublisher()
    aufrufe: list[str] = []
    publisher.abonniere(BeispielEvent, lambda _: aufrufe.append("erster"))
    publisher.abonniere(BeispielEvent, lambda _: aufrufe.append("zweiter"))
    publisher.veroeffentliche(BeispielEvent(JETZT, AbstimmungId.neu()))
    assert aufrufe == ["erster", "zweiter"]


def test_publisher_ohne_abonnenten_verwirft_das_event() -> None:
    InProcessPublisher().veroeffentliche(BeispielEvent(JETZT, AbstimmungId.neu()))
