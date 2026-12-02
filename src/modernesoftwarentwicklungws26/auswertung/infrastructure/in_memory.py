"""speichert ergebnisse für die laufzeit des programms im arbeitsspeicher."""

from modernesoftwarentwicklungws26.auswertung.domain.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class InMemoryErgebnisRepository:
    """hält ergebnisse während der laufzeit im arbeitsspeicher."""

    def __init__(self) -> None:
        """legt einen leeren ergebnisspeicher an."""
        self._ergebnisse: dict[AbstimmungId, Ergebnis] = {}

    def speichern(self, ergebnis: Ergebnis) -> None:
        """speichert ein ergebnis, sofern noch keines vorhanden ist."""
        if ergebnis.abstimmung_id in self._ergebnisse:
            raise ValueError("für diese abstimmung existiert bereits ein ergebnis")
        self._ergebnisse[ergebnis.abstimmung_id] = ergebnis

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Ergebnis | None:
        """sucht das ergebnis für eine abstimmung."""
        return self._ergebnisse.get(abstimmung_id)
