"""Port für die Speicherung von Personen."""

from typing import Protocol

from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import EmailAdresse, MeldeId
from modernesoftwarentwicklungws26.shared.ids import PersonId


class PersonRepository(Protocol):
    def speichern(self, person: Person) -> None: ...

    def finde_nach_id(self, person_id: PersonId) -> Person | None: ...

    def finde_nach_email(self, email: EmailAdresse) -> Person | None: ...

    def finde_nach_melde_id(self, melde_id: MeldeId) -> Person | None: ...
