"""TDD-Tests für den ``EinladungscodeService`` (Policy auf ``WaehlerverzeichnisErstellt``)."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.identity.application.einladungscode_service import (
    EinladungscodeService,
)
from modernesoftwarentwicklungws26.identity.domain.model.einladungscode import Einladungscode
from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EmailAdresse,
    Meldeeintrag,
    MeldeId,
    PasswortHash,
    Rolle,
)
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    Waehlerverzeichnis,
    WaehlerverzeichnisErstellt,
)
from modernesoftwarentwicklungws26.identity.infrastructure.fake_melderegister import (
    FakeMelderegister,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_einladungscode_repository import (  # noqa: E501
    InMemoryEinladungscodeRepository,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_person_repository import (
    InMemoryPersonRepository,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_waehlerverzeichnis_repository import (  # noqa: E501
    InMemoryWaehlerverzeichnisRepository,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, PersonId

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
JETZT = STICHTAG + timedelta(minutes=5)
ABLAUF = STICHTAG + timedelta(days=30)
ABSTIMMUNG = AbstimmungId.neu()
ANNA = Meldeeintrag(MeldeId("W-000123"), "Anna", Adresse("Musterstraße", "12", "10115", "Berlin"))
BEN = Meldeeintrag(MeldeId("W-000124"), "Ben", Adresse("Parkweg", "3", "26789", "Leer"))
EVENT = WaehlerverzeichnisErstellt(JETZT, ABSTIMMUNG)


class Umgebung:
    def __init__(self, gemeldet: list[Meldeeintrag], im_verzeichnis: list[Meldeeintrag]) -> None:
        self.personen = InMemoryPersonRepository()
        self.codes = InMemoryEinladungscodeRepository()
        verzeichnisse = InMemoryWaehlerverzeichnisRepository()
        verzeichnisse.speichern(
            Waehlerverzeichnis.erstellen(
                ABSTIMMUNG, STICHTAG, [eintrag.melde_id for eintrag in im_verzeichnis], JETZT
            )
        )
        self.melderegister = FakeMelderegister(gemeldet)
        self.service = EinladungscodeService(
            self.melderegister, verzeichnisse, self.personen, self.codes
        )

    def code_von(self, eintrag: Meldeeintrag) -> list[Einladungscode]:
        return self.codes.finde_nach_melde_id(eintrag.melde_id)


@pytest.fixture
def umgebung() -> Umgebung:
    return Umgebung([ANNA, BEN], [ANNA, BEN])


def test_jede_gemeldete_person_ohne_konto_bekommt_einen_code(umgebung: Umgebung) -> None:
    neue = umgebung.service.generiere_codes_fuer_neue(EVENT, ABLAUF)
    (code_anna,), (code_ben,) = umgebung.code_von(ANNA), umgebung.code_von(BEN)
    assert neue == [code_anna.id, code_ben.id]
    assert (code_anna.adresse, code_anna.ablaufdatum) == (ANNA.adresse, ABLAUF)
    assert code_ben.adresse == BEN.adresse


def test_fragt_das_melderegister_zum_stichtag_des_verzeichnisses(umgebung: Umgebung) -> None:
    # Gefunden mit Mutationstests (Übung 5): Das Double ignorierte den Stichtag.
    umgebung.service.generiere_codes_fuer_neue(EVENT, ABLAUF)
    assert umgebung.melderegister.abgefragte_stichtage == [STICHTAG]


def test_verifiziertes_konto_bekommt_keinen_code(umgebung: Umgebung) -> None:
    anna = Person(
        PersonId.neu(),
        "Anna",
        EmailAdresse("anna@beispiel.de"),
        PasswortHash.aus_klartext("geheim123"),
        ANNA.adresse,
        Rolle.BUERGER,
    )
    anna.verifizieren(ANNA.melde_id, JETZT)
    umgebung.personen.speichern(anna)
    umgebung.service.generiere_codes_fuer_neue(EVENT, ABLAUF)
    assert umgebung.code_von(ANNA) == []
    # Mutationstests (Übung 5): Wer übersprungen wird, beendet die Schleife nicht.
    assert len(umgebung.code_von(BEN)) == 1


def test_gueltiger_offener_code_reicht(umgebung: Umgebung) -> None:
    vorhanden = Einladungscode.generieren(ANNA.melde_id, ANNA.adresse, ABLAUF)
    umgebung.codes.speichern(vorhanden)
    umgebung.service.generiere_codes_fuer_neue(EVENT, ABLAUF)
    assert umgebung.code_von(ANNA) == [vorhanden]


def test_abgelaufener_code_wird_ersetzt(umgebung: Umgebung) -> None:
    abgelaufen = Einladungscode.generieren(ANNA.melde_id, ANNA.adresse, JETZT)
    umgebung.codes.speichern(abgelaufen)
    umgebung.service.generiere_codes_fuer_neue(EVENT, ABLAUF)
    assert len(umgebung.code_von(ANNA)) == 2


def test_nur_wer_im_verzeichnis_steht_bekommt_einen_code() -> None:
    # Die Fehlende steht vorn: Mutationstests (Übung 5) zeigten, dass sonst ein "break"
    # statt "continue" unbemerkt bliebe.
    umgebung = Umgebung(gemeldet=[ANNA, BEN], im_verzeichnis=[BEN])
    umgebung.service.generiere_codes_fuer_neue(EVENT, ABLAUF)
    assert umgebung.code_von(ANNA) == []
    assert len(umgebung.code_von(BEN)) == 1


def test_ohne_verzeichnis_wird_abgelehnt(umgebung: Umgebung) -> None:
    with pytest.raises(ValueError, match="Wählerverzeichnis"):
        umgebung.service.generiere_codes_fuer_neue(
            WaehlerverzeichnisErstellt(JETZT, AbstimmungId.neu()), ABLAUF
        )
