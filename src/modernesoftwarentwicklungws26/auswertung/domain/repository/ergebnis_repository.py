"""Port für die Speicherung von Ergebnissen."""

from typing import Protocol

from modernesoftwarentwicklungws26.auswertung.domain.model.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class ErgebnisRepository(Protocol):
    def speichern(self, ergebnis: Ergebnis) -> None: ...

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Ergebnis | None: ...
