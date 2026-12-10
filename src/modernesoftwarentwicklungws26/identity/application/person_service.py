"""Anwendungsservice für die Anmeldung (Übung 3, Kap. 5)."""

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import EmailAdresse
from modernesoftwarentwicklungws26.identity.domain.repository.person_repository import (
    PersonRepository,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId


class PersonService:
    def __init__(self, personen: PersonRepository) -> None:
        self._personen = personen

    def melde_an(self, email: EmailAdresse, passwort: str) -> PersonId:
        person = self._personen.finde_nach_email(email)
        if person is None or not person.passwort_pruefen(passwort):
            raise ValueError("E-Mail-Adresse oder Passwort ist falsch")
        return person.id
