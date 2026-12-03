"""Erfüllt ``WahlberechtigungPruefer`` der Stimmabgabe (ACL, Übung 3, Kap. 5 und 6)."""

from modernesoftwarentwicklungws26.identity.domain.repository.person_repository import (
    PersonRepository,
)
from modernesoftwarentwicklungws26.identity.domain.repository.waehlerverzeichnis_repository import (
    WaehlerverzeichnisRepository,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, PersonId


class WahlberechtigungAdapter:
    """Kombiniert ``Person`` und ``Waehlerverzeichnis`` und antwortet nur mit ja oder nein."""

    def __init__(
        self, personen: PersonRepository, verzeichnisse: WaehlerverzeichnisRepository
    ) -> None:
        self._personen = personen
        self._verzeichnisse = verzeichnisse

    def darf_abstimmen(self, person_id: PersonId, abstimmung_id: AbstimmungId) -> bool:
        person = self._personen.finde_nach_id(person_id)
        if person is None or not person.darf_abstimmen() or person.melde_id is None:
            return False
        verzeichnis = self._verzeichnisse.finde_nach_abstimmung(abstimmung_id)
        return verzeichnis is not None and verzeichnis.enthaelt(person.melde_id)
