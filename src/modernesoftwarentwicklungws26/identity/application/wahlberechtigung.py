"""gibt der stimmabgabe nur die antwort auf die berechtigungsfrage."""

from typing import Protocol

from modernesoftwarentwicklungws26.identity.domain.model.wahlberechtigung import (
    Waehlerverzeichnis,
    WahlberechtigtePerson,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, PersonId


class PersonenAbfrage(Protocol):
    """beschreibt die suche nach einer person."""

    def finde_nach_id(self, person_id: PersonId) -> WahlberechtigtePerson | None: ...


class VerzeichnisAbfrage(Protocol):
    """beschreibt die suche nach einem wählerverzeichnis."""

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Waehlerverzeichnis | None: ...


class Wahlberechtigung:
    """prüft person und verzeichnis, ohne meldedaten nach außen zu geben."""

    def __init__(self, personen: PersonenAbfrage, verzeichnisse: VerzeichnisAbfrage) -> None:
        """merkt sich die benötigten suchschnittstellen."""
        self._personen = personen
        self._verzeichnisse = verzeichnisse

    def darf_abstimmen(self, person_id: PersonId, abstimmung_id: AbstimmungId) -> bool:
        """prüft, ob die person für die angegebene abstimmung berechtigt ist."""
        person = self._personen.finde_nach_id(person_id)
        verzeichnis = self._verzeichnisse.finde_nach_abstimmung(abstimmung_id)
        return (
            person is not None
            and person.darf_abstimmen()
            and person.melde_id is not None
            and verzeichnis is not None
            and verzeichnis.enthaelt(person.melde_id)
        )
