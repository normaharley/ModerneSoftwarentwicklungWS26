from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info import AbstimmungsInfo
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsoption,
)
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory import (
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


def test_zeitplan_und_schnittstelle() -> None:
    start = datetime(2026, 1, 2, tzinfo=UTC)
    optionen = (Abstimmungsoption(OptionId.neu(), "Ja"), Abstimmungsoption(OptionId.neu(), "Nein"))
    abstimmung = Abstimmung(
        AbstimmungId.neu(),
        "Frage",
        "Beschreibung",
        start - timedelta(days=1),
        start,
        start + timedelta(days=1),
        optionen,
    )
    repo = InMemoryAbstimmungRepository()
    repo.speichern(abstimmung)
    info = AbstimmungsInfo(repo)
    assert not info.ist_offen(abstimmung.id, start)
    with pytest.raises(ValueError):
        abstimmung.starten(start - timedelta(seconds=1))
    abstimmung.starten(start)
    assert info.ist_offen(abstimmung.id, start)
    assert info.option_ids(abstimmung.id) == {o.id for o in optionen}
    with pytest.raises(ValueError):
        abstimmung.bearbeiten("Neu", "", optionen)
    ende = start + timedelta(days=1)
    assert not info.ist_offen(abstimmung.id, ende)
    abstimmung.beenden(ende)
    with pytest.raises(ValueError):
        abstimmung.starten(ende)


def test_ungueltige_optionen_und_zeitpunkte() -> None:
    start = datetime(2026, 1, 2, tzinfo=UTC)
    option = Abstimmungsoption(OptionId.neu(), "Ja")
    with pytest.raises(ValueError):
        Abstimmung(AbstimmungId.neu(), "Frage", "", start, start, start, (option,))
    with pytest.raises(ValueError):
        Abstimmung(
            AbstimmungId.neu(),
            "Frage",
            "",
            start - timedelta(days=1),
            start,
            start + timedelta(days=1),
            (option, option),
        )
