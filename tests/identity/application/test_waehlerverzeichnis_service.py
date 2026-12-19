"""TDD-Tests für den ``WaehlerverzeichnisService`` (Policy auf ``StichtagErreicht``)."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.identity.application.waehlerverzeichnis_service import (
    WaehlerverzeichnisService,
)
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    Meldeeintrag,
    MeldeId,
)
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    WaehlerverzeichnisErstellt,
)
from modernesoftwarentwicklungws26.identity.infrastructure.fake_melderegister import (
    FakeMelderegister,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_waehlerverzeichnis_repository import (  # noqa: E501
    InMemoryWaehlerverzeichnisRepository,
)
from modernesoftwarentwicklungws26.shared.events import DomainEvent, StichtagErreicht
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
ADRESSE = Adresse("Musterstraße", "12", "10115", "Berlin")
ANNA = Meldeeintrag(MeldeId("W-000123"), "Anna Beispiel", ADRESSE)
BEN = Meldeeintrag(MeldeId("W-000124"), "Ben Beispiel", ADRESSE)


class FakePublisher:
    def __init__(self) -> None:
        self.events: list[DomainEvent] = []

    def veroeffentliche(self, event: DomainEvent) -> None:
        self.events.append(event)


@pytest.fixture
def melderegister() -> FakeMelderegister:
    return FakeMelderegister([ANNA, BEN])


@pytest.fixture
def verzeichnisse() -> InMemoryWaehlerverzeichnisRepository:
    return InMemoryWaehlerverzeichnisRepository()


@pytest.fixture
def publisher() -> FakePublisher:
    return FakePublisher()


@pytest.fixture
def service(
    melderegister: FakeMelderegister,
    verzeichnisse: InMemoryWaehlerverzeichnisRepository,
    publisher: FakePublisher,
) -> WaehlerverzeichnisService:
    return WaehlerverzeichnisService(melderegister, verzeichnisse, publisher)


def stichtag_erreicht(abstimmung_id: AbstimmungId) -> StichtagErreicht:
    return StichtagErreicht(STICHTAG + timedelta(minutes=5), abstimmung_id, STICHTAG)


def test_erstellt_das_verzeichnis_aus_den_melde_ids_zum_stichtag(
    service: WaehlerverzeichnisService, verzeichnisse: InMemoryWaehlerverzeichnisRepository
) -> None:
    abstimmung_id = AbstimmungId.neu()
    verzeichnis_id = service.erstelle_verzeichnis(stichtag_erreicht(abstimmung_id))
    verzeichnis = verzeichnisse.finde_nach_abstimmung(abstimmung_id)
    assert verzeichnis is not None
    assert verzeichnis.id == verzeichnis_id
    assert verzeichnis.melde_ids == {ANNA.melde_id, BEN.melde_id}
    assert (verzeichnis.stichtag, verzeichnis.erstellt_am) == (
        STICHTAG,
        STICHTAG + timedelta(minutes=5),
    )


def test_fragt_das_melderegister_zum_stichtag(
    service: WaehlerverzeichnisService, melderegister: FakeMelderegister
) -> None:
    # Gefunden mit Mutationstests (Übung 5): Das Double ignorierte den Stichtag.
    service.erstelle_verzeichnis(stichtag_erreicht(AbstimmungId.neu()))
    assert melderegister.abgefragte_stichtage == [STICHTAG]


def test_veroeffentlicht_waehlerverzeichnis_erstellt(
    service: WaehlerverzeichnisService, publisher: FakePublisher
) -> None:
    abstimmung_id = AbstimmungId.neu()
    service.erstelle_verzeichnis(stichtag_erreicht(abstimmung_id))
    assert publisher.events == [
        WaehlerverzeichnisErstellt(STICHTAG + timedelta(minutes=5), abstimmung_id)
    ]


def test_pro_abstimmung_hoechstens_ein_verzeichnis(
    service: WaehlerverzeichnisService,
    melderegister: FakeMelderegister,
    verzeichnisse: InMemoryWaehlerverzeichnisRepository,
    publisher: FakePublisher,
) -> None:
    abstimmung_id = AbstimmungId.neu()
    erste_id = service.erstelle_verzeichnis(stichtag_erreicht(abstimmung_id))
    melderegister.eintraege.remove(BEN)
    assert service.erstelle_verzeichnis(stichtag_erreicht(abstimmung_id)) == erste_id
    verzeichnis = verzeichnisse.finde_nach_abstimmung(abstimmung_id)
    assert verzeichnis is not None
    assert verzeichnis.enthaelt(BEN.melde_id)
    assert len(publisher.events) == 1
