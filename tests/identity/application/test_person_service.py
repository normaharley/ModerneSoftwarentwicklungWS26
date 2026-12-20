"""TDD-Tests für den ``PersonService`` (Anmeldung, Übung 3, Kap. 5)."""

import pytest

from modernesoftwarentwicklungws26.identity.application.person_service import PersonService
from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EmailAdresse,
    PasswortHash,
    Rolle,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_person_repository import (
    InMemoryPersonRepository,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId

EMAIL = EmailAdresse("anna@beispiel.de")
ANNA = Person(
    PersonId.neu(),
    "Anna",
    EMAIL,
    PasswortHash.aus_klartext("geheim123"),
    Adresse("Musterstraße", "12", "10115", "Berlin"),
    Rolle.BUERGER,
)


@pytest.fixture
def service() -> PersonService:
    personen = InMemoryPersonRepository()
    personen.speichern(ANNA)
    return PersonService(personen)


def test_melde_an_liefert_die_person_id(service: PersonService) -> None:
    assert service.melde_an(EmailAdresse("Anna@Beispiel.de"), "geheim123") == ANNA.id


def test_falsches_passwort_wird_abgelehnt(service: PersonService) -> None:
    with pytest.raises(ValueError, match="oder Passwort ist falsch"):
        service.melde_an(EMAIL, "geheim124")


def test_unbekannte_email_adresse_wird_abgelehnt(service: PersonService) -> None:
    with pytest.raises(ValueError, match="oder Passwort ist falsch"):
        service.melde_an(EmailAdresse("ben@beispiel.de"), "geheim123")
