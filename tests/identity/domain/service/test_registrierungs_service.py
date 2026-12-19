"""TDD-Tests für den ``RegistrierungsService`` (Regeln über mehrere Aggregates, Übung 3, Kap. 4)."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.identity.domain.model.einladungscode import Einladungscode
from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EinladungscodeWert,
    EmailAdresse,
    MeldeId,
    PasswortHash,
    Rolle,
)
from modernesoftwarentwicklungws26.identity.domain.service.registrierungs_service import (
    RegistrierungsService,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_einladungscode_repository import (  # noqa: E501
    InMemoryEinladungscodeRepository,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_person_repository import (
    InMemoryPersonRepository,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId

JETZT = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
ADRESSE = Adresse("Musterstraße", "12", "10115", "Berlin")
MELDE_ID = MeldeId("W-000123")
HASH = PasswortHash.aus_klartext("geheim123")


@pytest.fixture
def personen() -> InMemoryPersonRepository:
    return InMemoryPersonRepository()


@pytest.fixture
def codes() -> InMemoryEinladungscodeRepository:
    return InMemoryEinladungscodeRepository()


@pytest.fixture
def service(
    personen: InMemoryPersonRepository, codes: InMemoryEinladungscodeRepository
) -> RegistrierungsService:
    return RegistrierungsService(personen, codes)


def buerger(personen: InMemoryPersonRepository, email: str) -> Person:
    person = Person(PersonId.neu(), "Anna", EmailAdresse(email), HASH, ADRESSE, Rolle.BUERGER)
    personen.speichern(person)
    return person


def code_fuer(
    codes: InMemoryEinladungscodeRepository, ablauf: datetime = JETZT + timedelta(days=30)
) -> Einladungscode:
    code = Einladungscode.generieren(MELDE_ID, ADRESSE, ablauf)
    codes.speichern(code)
    return code


# --- registriere -------------------------------------------------------------


def test_registriere_speichert_eine_unverifizierte_person(
    service: RegistrierungsService, personen: InMemoryPersonRepository
) -> None:
    person_id = service.registriere("Anna", EmailAdresse("anna@beispiel.de"), "geheim123", ADRESSE)
    person = personen.finde_nach_id(person_id)
    assert person is not None
    assert person.darf_abstimmen() is False
    assert person.adresse == ADRESSE


def test_eine_email_adresse_darf_nur_einmal_vorkommen(
    service: RegistrierungsService, personen: InMemoryPersonRepository
) -> None:
    buerger(personen, "anna@beispiel.de")
    with pytest.raises(ValueError, match="E-Mail"):
        service.registriere("Andere Anna", EmailAdresse("Anna@Beispiel.de"), "geheim", ADRESSE)


# --- verifiziere -------------------------------------------------------------


def test_verifiziere_loest_den_code_ein_und_uebernimmt_die_melde_id(
    service: RegistrierungsService,
    personen: InMemoryPersonRepository,
    codes: InMemoryEinladungscodeRepository,
) -> None:
    anna = buerger(personen, "anna@beispiel.de")
    code = code_fuer(codes)
    service.verifiziere(anna.id, code.code, JETZT)
    assert anna.darf_abstimmen() is True
    assert anna.melde_id == MELDE_ID
    assert code.eingeloest_von == anna.id


def test_unbekannte_person_wird_abgelehnt(
    service: RegistrierungsService, codes: InMemoryEinladungscodeRepository
) -> None:
    code = code_fuer(codes)
    with pytest.raises(ValueError, match="Person"):
        service.verifiziere(PersonId.neu(), code.code, JETZT)
    assert code.eingeloest is False


def test_unbekannter_code_wird_abgelehnt(
    service: RegistrierungsService, personen: InMemoryPersonRepository
) -> None:
    anna = buerger(personen, "anna@beispiel.de")
    with pytest.raises(ValueError, match="Code"):
        service.verifiziere(anna.id, EinladungscodeWert.neu(), JETZT)
    assert anna.darf_abstimmen() is False


def test_zu_einem_meldeeintrag_gibt_es_hoechstens_ein_konto(
    service: RegistrierungsService,
    personen: InMemoryPersonRepository,
    codes: InMemoryEinladungscodeRepository,
) -> None:
    anna = buerger(personen, "anna@beispiel.de")
    service.verifiziere(anna.id, code_fuer(codes).code, JETZT)
    ben = buerger(personen, "ben@beispiel.de")
    neu_ausgestellt = code_fuer(codes)
    with pytest.raises(ValueError, match="Meldeeintrag"):
        service.verifiziere(ben.id, neu_ausgestellt.code, JETZT)
    assert ben.darf_abstimmen() is False
    assert neu_ausgestellt.eingeloest is False


def test_abgelaufener_code_verifiziert_niemanden(
    service: RegistrierungsService,
    personen: InMemoryPersonRepository,
    codes: InMemoryEinladungscodeRepository,
) -> None:
    anna = buerger(personen, "anna@beispiel.de")
    code = code_fuer(codes, ablauf=JETZT)
    with pytest.raises(ValueError, match="abgelaufen"):
        service.verifiziere(anna.id, code.code, JETZT)
    assert anna.darf_abstimmen() is False
