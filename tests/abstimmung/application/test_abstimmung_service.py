"""TDD-Tests für den ``AbstimmungService`` (Übung 3, Kap. 5; Übung 4, V2/V7/V8)."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.abstimmung.application.abstimmung_service import (
    AbstimmungService,
)
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    AbstimmungGestartet,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory_abstimmung_repository import (  # noqa: E501
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.shared.events import (
    AbstimmungBeendet,
    DomainEvent,
    StichtagErreicht,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
START = datetime(2026, 12, 15, 8, 0, tzinfo=UTC)
ENDE = datetime(2026, 12, 22, 18, 0, tzinfo=UTC)


class Protokoll:
    """Double für Repository und Publisher, das die Reihenfolge der Aufrufe festhält."""

    def __init__(self) -> None:
        self.eintraege: list[str] = []
        self.events: list[DomainEvent] = []
        self._repository = InMemoryAbstimmungRepository()

    def speichern(self, abstimmung: Abstimmung) -> None:
        self.eintraege.append(f"gespeichert: {abstimmung.status.name}")
        self._repository.speichern(abstimmung)

    def finde_nach_id(self, abstimmung_id: AbstimmungId) -> Abstimmung | None:
        return self._repository.finde_nach_id(abstimmung_id)

    def finde_nach_status(self, status: Abstimmungsstatus) -> list[Abstimmung]:
        return self._repository.finde_nach_status(status)

    def veroeffentliche(self, event: DomainEvent) -> None:
        self.eintraege.append(f"veröffentlicht: {type(event).__name__}")
        self.events.append(event)


@pytest.fixture
def protokoll() -> Protokoll:
    return Protokoll()


@pytest.fixture
def service(protokoll: Protokoll) -> AbstimmungService:
    return AbstimmungService(protokoll, protokoll)


def erstelle(service: AbstimmungService) -> AbstimmungId:
    return service.erstelle_abstimmung(
        "Soll ein neuer Park entstehen?", "Am Stadtrand", ["Ja", "Nein"], STICHTAG, START, ENDE
    )


def test_erstelle_abstimmung_speichert_einen_entwurf(
    service: AbstimmungService, protokoll: Protokoll
) -> None:
    abstimmung = protokoll.finde_nach_id(erstelle(service))
    assert abstimmung is not None
    assert abstimmung.status is Abstimmungsstatus.ENTWURF
    assert abstimmung.beschreibung == "Am Stadtrand"
    assert protokoll.events == []


def test_vor_dem_stichtag_passiert_nichts(service: AbstimmungService, protokoll: Protokoll) -> None:
    erstelle(service)
    protokoll.eintraege.clear()
    service.pruefe_zeitplan(STICHTAG - timedelta(seconds=1))
    assert protokoll.eintraege == []


def test_stichtag_wird_bei_mehreren_laeufen_einmal_gemeldet(
    service: AbstimmungService, protokoll: Protokoll
) -> None:
    abstimmung_id = erstelle(service)
    service.pruefe_zeitplan(STICHTAG)
    service.pruefe_zeitplan(STICHTAG + timedelta(hours=1))
    assert protokoll.events == [StichtagErreicht(STICHTAG, abstimmung_id, STICHTAG)]


def test_stichtag_wird_auch_von_einer_neuen_service_instanz_nicht_erneut_gemeldet(
    service: AbstimmungService, protokoll: Protokoll
) -> None:
    erstelle(service)
    service.pruefe_zeitplan(STICHTAG)
    AbstimmungService(protokoll, protokoll).pruefe_zeitplan(STICHTAG + timedelta(hours=1))
    assert len(protokoll.events) == 1


def test_startzeit_startet_die_abstimmung(service: AbstimmungService, protokoll: Protokoll) -> None:
    abstimmung_id = erstelle(service)
    service.pruefe_zeitplan(START)
    abstimmung = protokoll.finde_nach_id(abstimmung_id)
    assert abstimmung is not None
    assert abstimmung.status is Abstimmungsstatus.AKTIV
    assert [type(event) for event in protokoll.events] == [StichtagErreicht, AbstimmungGestartet]


def test_endzeit_beendet_die_abstimmung(service: AbstimmungService, protokoll: Protokoll) -> None:
    abstimmung_id = erstelle(service)
    service.pruefe_zeitplan(START)
    service.pruefe_zeitplan(ENDE)
    abstimmung = protokoll.finde_nach_id(abstimmung_id)
    assert abstimmung is not None
    assert abstimmung.status is Abstimmungsstatus.BEENDET
    beendet = protokoll.events[-1]
    assert isinstance(beendet, AbstimmungBeendet)
    assert [bezeichnung for _, bezeichnung in beendet.optionen] == ["Ja", "Nein"]


def test_verspaeteter_lauf_fuehrt_jeden_schritt_einzeln_aus(
    service: AbstimmungService, protokoll: Protokoll
) -> None:
    erstelle(service)
    protokoll.eintraege.clear()
    service.pruefe_zeitplan(ENDE)
    assert protokoll.eintraege == [
        "gespeichert: ENTWURF",
        "veröffentlicht: StichtagErreicht",
        "gespeichert: AKTIV",
        "veröffentlicht: AbstimmungGestartet",
        "gespeichert: BEENDET",
        "veröffentlicht: AbstimmungBeendet",
    ]


def test_jetzt_ohne_zeitzone_wird_abgelehnt(service: AbstimmungService) -> None:
    erstelle(service)
    with pytest.raises(ValueError, match="Zeitzone"):
        service.pruefe_zeitplan(datetime(2026, 12, 15, 8, 0))
