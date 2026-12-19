"""TDD-Tests für den ``AuswertungsService`` (Policy auf ``AbstimmungBeendet``, Übung 3, Kap. 5)."""

from datetime import UTC, datetime

import pytest

from modernesoftwarentwicklungws26.auswertung.application.auswertungs_service import (
    AuswertungsService,
)
from modernesoftwarentwicklungws26.auswertung.infrastructure.in_memory_ergebnis_repository import (
    InMemoryErgebnisRepository,
)
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId

ENDE = datetime(2026, 12, 22, 18, 0, tzinfo=UTC)
ABSTIMMUNG = AbstimmungId.neu()
JA, NEIN, ENTHALTUNG = OptionId.neu(), OptionId.neu(), OptionId.neu()
BEENDET = AbstimmungBeendet(
    ENDE, ABSTIMMUNG, "Neuer Park?", ((JA, "Ja"), (NEIN, "Nein"), (ENTHALTUNG, "Enthaltung"))
)


class FakeStimmen:
    """Double für den Open Host Service der Stimmabgabe."""

    def __init__(self, zaehlung: dict[OptionId, int]) -> None:
        self.zaehlung = zaehlung

    def zaehle_stimmen(self, abstimmung_id: AbstimmungId) -> dict[OptionId, int]:
        return dict(self.zaehlung)


@pytest.fixture
def stimmen() -> FakeStimmen:
    return FakeStimmen({JA: 3, NEIN: 1})


@pytest.fixture
def ergebnisse() -> InMemoryErgebnisRepository:
    return InMemoryErgebnisRepository()


@pytest.fixture
def service(stimmen: FakeStimmen, ergebnisse: InMemoryErgebnisRepository) -> AuswertungsService:
    return AuswertungsService(stimmen, ergebnisse)


def test_werte_aus_zaehlt_jede_option_auch_ohne_stimmen(
    service: AuswertungsService, ergebnisse: InMemoryErgebnisRepository
) -> None:
    assert service.werte_aus(BEENDET) == ABSTIMMUNG
    ergebnis = ergebnisse.finde_nach_abstimmung(ABSTIMMUNG)
    assert ergebnis is not None
    assert ergebnis.stimmenverteilung == {JA: 3, NEIN: 1, ENTHALTUNG: 0}
    assert ergebnis.beteiligung == 4
    assert (ergebnis.titel, ergebnis.optionen) == (BEENDET.titel, BEENDET.optionen)
    assert ergebnis.ermittelt_am == ENDE
    assert ergebnis.veroeffentlicht is False


def test_werte_aus_wenn_jede_option_stimmen_hat(
    service: AuswertungsService, stimmen: FakeStimmen, ergebnisse: InMemoryErgebnisRepository
) -> None:
    # Gefunden mit Mutationstests (Übung 5): Mit "<" statt "<=" würde dieser Normalfall
    # als "Stimmen für eine fremde Option" abgelehnt.
    stimmen.zaehlung = {JA: 3, NEIN: 1, ENTHALTUNG: 2}
    service.werte_aus(BEENDET)
    ergebnis = ergebnisse.finde_nach_abstimmung(ABSTIMMUNG)
    assert ergebnis is not None
    assert ergebnis.stimmenverteilung == {JA: 3, NEIN: 1, ENTHALTUNG: 2}


def test_erneute_zustellung_aendert_das_ergebnis_nicht(
    service: AuswertungsService, stimmen: FakeStimmen, ergebnisse: InMemoryErgebnisRepository
) -> None:
    service.werte_aus(BEENDET)
    erstes = ergebnisse.finde_nach_abstimmung(ABSTIMMUNG)
    stimmen.zaehlung[NEIN] = 10
    service.werte_aus(BEENDET)
    assert ergebnisse.finde_nach_abstimmung(ABSTIMMUNG) is erstes


def test_stimmen_fuer_fremde_optionen_werden_abgelehnt(
    stimmen: FakeStimmen, ergebnisse: InMemoryErgebnisRepository
) -> None:
    stimmen.zaehlung[OptionId.neu()] = 1
    with pytest.raises(ValueError, match="Option"):
        AuswertungsService(stimmen, ergebnisse).werte_aus(BEENDET)
    assert ergebnisse.finde_nach_abstimmung(ABSTIMMUNG) is None


def test_veroeffentliche_gibt_das_ergebnis_frei(
    service: AuswertungsService, ergebnisse: InMemoryErgebnisRepository
) -> None:
    service.werte_aus(BEENDET)
    service.veroeffentliche(ABSTIMMUNG)
    ergebnis = ergebnisse.finde_nach_abstimmung(ABSTIMMUNG)
    assert ergebnis is not None
    assert ergebnis.veroeffentlicht is True
    assert ergebnis.stimmenverteilung == {JA: 3, NEIN: 1, ENTHALTUNG: 0}


def test_ohne_ergebnis_kann_nichts_veroeffentlicht_werden(service: AuswertungsService) -> None:
    with pytest.raises(ValueError, match="Ergebnis"):
        service.veroeffentliche(ABSTIMMUNG)
