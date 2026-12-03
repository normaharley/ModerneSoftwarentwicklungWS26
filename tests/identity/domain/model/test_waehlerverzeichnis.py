"""TDD-Tests für den Aggregate ``Waehlerverzeichnis`` (Invarianten aus Übung 3, Kap. 4)."""

import dataclasses
from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    MeldeId,
    WaehlerverzeichnisId,
)
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    Waehlerverzeichnis,
    WaehlerverzeichnisErstellt,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
ABSTIMMUNG = AbstimmungId.neu()
ANNA, BEN = MeldeId("W-000123"), MeldeId("W-000124")


def test_erstellen_ab_dem_stichtag() -> None:
    verzeichnis = Waehlerverzeichnis.erstellen(ABSTIMMUNG, STICHTAG, {ANNA}, STICHTAG)
    assert isinstance(verzeichnis.id, WaehlerverzeichnisId)
    assert (verzeichnis.abstimmung_id, verzeichnis.stichtag) == (ABSTIMMUNG, STICHTAG)
    assert verzeichnis.erstellt_am == STICHTAG
    assert verzeichnis.melde_ids == frozenset({ANNA})


def test_erstellen_vor_dem_stichtag_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Stichtag"):
        Waehlerverzeichnis.erstellen(ABSTIMMUNG, STICHTAG, {ANNA}, STICHTAG - timedelta(seconds=1))


def test_erstellen_erzeugt_ein_event_ohne_melde_ids() -> None:
    verzeichnis = Waehlerverzeichnis.erstellen(ABSTIMMUNG, STICHTAG, {ANNA}, STICHTAG)
    assert verzeichnis.ereignisse_abholen() == [WaehlerverzeichnisErstellt(STICHTAG, ABSTIMMUNG)]
    felder = [feld.name for feld in dataclasses.fields(WaehlerverzeichnisErstellt)]
    assert felder == ["zeitpunkt", "abstimmung_id"]
    assert verzeichnis.ereignisse_abholen() == []


def test_enthaelt_nur_die_gemeldeten_melde_ids() -> None:
    verzeichnis = Waehlerverzeichnis.erstellen(ABSTIMMUNG, STICHTAG, {ANNA}, STICHTAG)
    assert verzeichnis.enthaelt(ANNA) is True
    assert verzeichnis.enthaelt(BEN) is False


def test_nach_dem_erstellen_unveraenderlich() -> None:
    gemeldet = {ANNA}
    verzeichnis = Waehlerverzeichnis.erstellen(ABSTIMMUNG, STICHTAG, gemeldet, STICHTAG)
    gemeldet.add(BEN)
    assert verzeichnis.enthaelt(BEN) is False
    with pytest.raises(AttributeError):
        verzeichnis.melde_ids = frozenset({BEN})  # type: ignore[misc]


@pytest.mark.parametrize(
    ("stichtag", "jetzt"),
    [(STICHTAG.replace(tzinfo=None), STICHTAG), (STICHTAG, STICHTAG.replace(tzinfo=None))],
)
def test_zeitpunkte_brauchen_eine_zeitzone(stichtag: datetime, jetzt: datetime) -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        Waehlerverzeichnis.erstellen(ABSTIMMUNG, stichtag, {ANNA}, jetzt)
