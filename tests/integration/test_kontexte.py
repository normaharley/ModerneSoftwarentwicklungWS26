"""prüft den weg von der berechtigung bis zum ergebnis."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.abstimmung.application.abschluss import abstimmung_beenden
from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info import AbstimmungsInfo
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsoption,
)
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory import (
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.auswertung.application.auswertungs_service import (
    AuswertungsService,
)
from modernesoftwarentwicklungws26.auswertung.infrastructure.in_memory import (
    InMemoryErgebnisRepository,
)
from modernesoftwarentwicklungws26.identity.application.wahlberechtigung import Wahlberechtigung
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import MeldeId
from modernesoftwarentwicklungws26.identity.domain.model.wahlberechtigung import (
    Rolle,
    Waehlerverzeichnis,
    WahlberechtigtePerson,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory import (
    InMemoryPersonen,
    InMemoryVerzeichnisse,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId, PersonId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    StimmabgabeService,
)
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.waehler_token_service import (
    WaehlerTokenService,
)
from modernesoftwarentwicklungws26.stimmabgabe.infrastructure import (
    in_memory_stimmzettel_repository,
)


def test_ablauf_ueber_alle_kontexte() -> None:
    start = datetime(2026, 1, 2, tzinfo=UTC)
    ende = start + timedelta(days=1)
    optionen = (Abstimmungsoption(OptionId.neu(), "ja"), Abstimmungsoption(OptionId.neu(), "nein"))
    abstimmung = Abstimmung(
        AbstimmungId.neu(), "frage", "", start - timedelta(days=1), start, ende, optionen
    )
    abstimmungen = InMemoryAbstimmungRepository()
    abstimmungen.speichern(abstimmung)
    personen, verzeichnisse = InMemoryPersonen(), InMemoryVerzeichnisse()
    person_id, melde_id = PersonId.neu(), MeldeId("123")
    personen.speichern(WahlberechtigtePerson(person_id, Rolle.BUERGER, melde_id))
    verzeichnisse.speichern(
        Waehlerverzeichnis(
            abstimmung.id, abstimmung.stichtag, abstimmung.stichtag, frozenset({melde_id})
        )
    )
    stimmabgabe = StimmabgabeService(
        in_memory_stimmzettel_repository.InMemoryStimmzettelRepository(),
        WaehlerTokenService(b"x" * 32),
        Wahlberechtigung(personen, verzeichnisse),
        AbstimmungsInfo(abstimmungen),
    )
    abstimmung.starten(start)
    stimmabgabe.stimme_abgeben(person_id, abstimmung.id, optionen[0].id, start)
    with pytest.raises(ValueError):
        stimmabgabe.stimme_abgeben(person_id, abstimmung.id, optionen[1].id, start)
    with pytest.raises(ValueError):
        stimmabgabe.stimme_abgeben(PersonId.neu(), abstimmung.id, optionen[0].id, start)
    event = abstimmung_beenden(abstimmungen, abstimmung.id, ende)
    auswertung = AuswertungsService(stimmabgabe, InMemoryErgebnisRepository())
    ergebnis = auswertung.werte_aus(event, ende)
    assert ergebnis.beteiligung == 1
    assert ergebnis.stimmen == ((optionen[0].id, "ja", 1), (optionen[1].id, "nein", 0))
    assert auswertung.werte_aus(event, ende) is ergebnis
