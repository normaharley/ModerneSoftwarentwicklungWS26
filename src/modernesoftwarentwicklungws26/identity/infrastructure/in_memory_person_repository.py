"""In-Memory-Adapter für das ``PersonRepository``."""

from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import EmailAdresse, MeldeId
from modernesoftwarentwicklungws26.shared.ids import PersonId


class InMemoryPersonRepository:
    def __init__(self) -> None:
        self._speicher: dict[PersonId, Person] = {}

    def speichern(self, person: Person) -> None:
        self._speicher[person.id] = person

    def finde_nach_id(self, person_id: PersonId) -> Person | None:
        return self._speicher.get(person_id)

    def finde_nach_email(self, email: EmailAdresse) -> Person | None:
        return next((p for p in self._speicher.values() if p.email == email), None)

    def finde_nach_melde_id(self, melde_id: MeldeId) -> Person | None:
        return next((p for p in self._speicher.values() if p.melde_id == melde_id), None)
