"""einfache speicher für berechtigte personen und wählerverzeichnisse."""

from modernesoftwarentwicklungws26.identity.domain.model.wahlberechtigung import (
    Waehlerverzeichnis,
    WahlberechtigtePerson,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, PersonId


class InMemoryPersonen:
    """hält personen für die laufzeit im arbeitsspeicher."""

    def __init__(self) -> None:
        """legt einen leeren personenspeicher an."""
        self._personen: dict[PersonId, WahlberechtigtePerson] = {}

    def speichern(self, person: WahlberechtigtePerson) -> None:
        """legt eine person ab oder aktualisiert sie."""
        self._personen[person.id] = person

    def finde_nach_id(self, person_id: PersonId) -> WahlberechtigtePerson | None:
        """sucht eine person anhand ihrer kennung."""
        return self._personen.get(person_id)


class InMemoryVerzeichnisse:
    """hält höchstens ein verzeichnis je abstimmung im arbeitsspeicher."""

    def __init__(self) -> None:
        """legt einen leeren verzeichnisspeicher an."""
        self._verzeichnisse: dict[AbstimmungId, Waehlerverzeichnis] = {}

    def speichern(self, verzeichnis: Waehlerverzeichnis) -> None:
        """speichert ein neues verzeichnis, sofern noch keines vorhanden ist."""
        if verzeichnis.abstimmung_id in self._verzeichnisse:
            raise ValueError("für diese abstimmung existiert bereits ein verzeichnis")
        self._verzeichnisse[verzeichnis.abstimmung_id] = verzeichnis

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Waehlerverzeichnis | None:
        """sucht das verzeichnis für eine abstimmung."""
        return self._verzeichnisse.get(abstimmung_id)
