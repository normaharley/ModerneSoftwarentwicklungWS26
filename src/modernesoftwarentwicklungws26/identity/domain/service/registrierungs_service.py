"""Domain Service für die Regeln über mehrere ``Person``- und ``Einladungscode``-Aggregates."""

from datetime import datetime

from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EinladungscodeWert,
    EmailAdresse,
)
from modernesoftwarentwicklungws26.identity.domain.repository.einladungscode_repository import (
    EinladungscodeRepository,
)
from modernesoftwarentwicklungws26.identity.domain.repository.person_repository import (
    PersonRepository,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId


class RegistrierungsService:
    """``verifiziere`` ändert bewusst zwei Aggregates in einem Aufruf (Übung 4, V5)."""

    def __init__(self, personen: PersonRepository, codes: EinladungscodeRepository) -> None:
        self._personen = personen
        self._codes = codes

    def registriere(
        self, name: str, email: EmailAdresse, passwort: str, adresse: Adresse
    ) -> PersonId:
        if self._personen.finde_nach_email(email) is not None:
            raise ValueError("Diese E-Mail-Adresse ist bereits registriert")
        person = Person.registrieren(name, email, passwort, adresse)
        self._personen.speichern(person)
        return person.id

    def verifiziere(
        self, person_id: PersonId, code_wert: EinladungscodeWert, jetzt: datetime
    ) -> None:
        person = self._personen.finde_nach_id(person_id)
        if person is None:
            raise ValueError("Person nicht gefunden")
        code = self._codes.finde_nach_wert(code_wert)
        if code is None:
            raise ValueError("Code nicht gefunden")
        if self._personen.finde_nach_melde_id(code.melde_id) is not None:
            raise ValueError("Für diesen Meldeeintrag gibt es bereits ein verifiziertes Konto")
        code.einloesen(person_id, jetzt)
        person.verifizieren(code.melde_id, jetzt)
        self._codes.speichern(code)
        self._personen.speichern(person)
