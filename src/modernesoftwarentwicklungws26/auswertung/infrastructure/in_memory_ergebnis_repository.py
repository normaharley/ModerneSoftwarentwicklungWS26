"""In-Memory-Adapter für das ``ErgebnisRepository``."""

from modernesoftwarentwicklungws26.auswertung.domain.model.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class InMemoryErgebnisRepository:
    def __init__(self) -> None:
        self._speicher: dict[AbstimmungId, Ergebnis] = {}

    def speichern(self, ergebnis: Ergebnis) -> None:
        self._speicher[ergebnis.abstimmung_id] = ergebnis

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Ergebnis | None:
        return self._speicher.get(abstimmung_id)
