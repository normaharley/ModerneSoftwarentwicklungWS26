"""TDD-Tests für den ``AbstimmungsInfoAdapter`` (Published Language, Übung 3, Kap. 5)."""

from datetime import UTC, datetime

import pytest

from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info_adapter import (
    AbstimmungsInfoAdapter,
)
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import Abstimmung
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory_abstimmung_repository import (  # noqa: E501
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    AbstimmungsInfo,
)

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
START = datetime(2026, 12, 15, 8, 0, tzinfo=UTC)
ENDE = datetime(2026, 12, 22, 18, 0, tzinfo=UTC)


@pytest.fixture
def abstimmung() -> Abstimmung:
    return Abstimmung.erstellen("Frage", "", ["Ja", "Nein"], STICHTAG, START, ENDE)


@pytest.fixture
def info(abstimmung: Abstimmung) -> AbstimmungsInfo:
    repository = InMemoryAbstimmungRepository()
    repository.speichern(abstimmung)
    return AbstimmungsInfoAdapter(repository)


def test_unbekannte_abstimmung_ist_nicht_offen_und_hat_keine_optionen(
    info: AbstimmungsInfo,
) -> None:
    unbekannt = AbstimmungId.neu()
    assert info.ist_offen(unbekannt, START) is False
    assert info.option_ids(unbekannt) == set()


def test_ist_offen_folgt_der_abstimmung(info: AbstimmungsInfo, abstimmung: Abstimmung) -> None:
    assert info.ist_offen(abstimmung.id, START) is False
    abstimmung.starten(START)
    assert info.ist_offen(abstimmung.id, START) is True


def test_liefert_die_ids_der_optionen(info: AbstimmungsInfo, abstimmung: Abstimmung) -> None:
    assert info.option_ids(abstimmung.id) == {option.id for option in abstimmung.optionen}


def test_jetzt_ohne_zeitzone_wird_abgelehnt(info: AbstimmungsInfo, abstimmung: Abstimmung) -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        info.ist_offen(abstimmung.id, datetime(2026, 12, 15, 8, 0))
