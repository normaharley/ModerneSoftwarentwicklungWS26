"""TDD-Tests für den Aggregate ``Einladungscode`` (Invarianten aus Übung 3, Kap. 4)."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.identity.domain.model.einladungscode import Einladungscode
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EinladungscodeId,
    EinladungscodeWert,
    MeldeId,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId

JETZT = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
ABLAUF = JETZT + timedelta(days=30)
MELDE_ID = MeldeId("W-000123")
ADRESSE = Adresse("Musterstraße", "12", "10115", "Berlin")
ANNA = PersonId.neu()


def neuer_code() -> Einladungscode:
    return Einladungscode.generieren(MELDE_ID, ADRESSE, ABLAUF)


def test_generieren_bindet_einen_neuen_code_an_die_melde_id() -> None:
    code = neuer_code()
    assert isinstance(code.id, EinladungscodeId)
    assert isinstance(code.code, EinladungscodeWert)
    assert (code.melde_id, code.adresse, code.ablaufdatum) == (MELDE_ID, ADRESSE, ABLAUF)
    assert (code.eingeloest, code.eingeloest_von) == (False, None)


def test_einloesen_merkt_sich_die_person() -> None:
    code = neuer_code()
    code.einloesen(ANNA, JETZT)
    assert (code.eingeloest, code.eingeloest_von) == (True, ANNA)


def test_ein_code_wird_nur_einmal_eingeloest() -> None:
    code = neuer_code()
    code.einloesen(ANNA, JETZT)
    with pytest.raises(ValueError, match="eingelöst"):
        code.einloesen(PersonId.neu(), JETZT)
    assert code.eingeloest_von == ANNA


def test_ist_ab_dem_ablaufdatum_abgelaufen() -> None:
    code = neuer_code()
    assert code.ist_abgelaufen(ABLAUF - timedelta(seconds=1)) is False
    assert code.ist_abgelaufen(ABLAUF) is True


def test_abgelaufener_code_kann_nicht_eingeloest_werden() -> None:
    code = neuer_code()
    with pytest.raises(ValueError, match="abgelaufen"):
        code.einloesen(ANNA, ABLAUF)
    assert (code.eingeloest, code.eingeloest_von) == (False, None)


def test_ablaufdatum_braucht_eine_zeitzone() -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        Einladungscode.generieren(MELDE_ID, ADRESSE, ABLAUF.replace(tzinfo=None))


def test_einloesen_ohne_zeitzone_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        neuer_code().einloesen(ANNA, JETZT.replace(tzinfo=None))


def test_ist_abgelaufen_ohne_zeitzone_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Zeitzone"):
        neuer_code().ist_abgelaufen(JETZT.replace(tzinfo=None))
