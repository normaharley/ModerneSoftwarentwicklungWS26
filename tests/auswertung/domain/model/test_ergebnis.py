"""TDD-Tests für das Read Model ``Ergebnis`` (Übung 3, Kap. 4)."""

import dataclasses
from datetime import UTC, datetime

import pytest

from modernesoftwarentwicklungws26.auswertung.domain.model.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


def test_ergebnis_ist_unveraenderlich() -> None:
    ja = OptionId.neu()
    ergebnis = Ergebnis(
        AbstimmungId.neu(), "Frage", ((ja, "Ja"),), {ja: 3}, 3, datetime(2026, 12, 22, tzinfo=UTC)
    )
    assert ergebnis.veroeffentlicht is False
    with pytest.raises(dataclasses.FrozenInstanceError):
        ergebnis.beteiligung = 4  # type: ignore[misc]
