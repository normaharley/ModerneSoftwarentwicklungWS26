"""speichert abstimmungen für tests und lokale verwendung im arbeitsspeicher."""

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import Abstimmung
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class InMemoryAbstimmungRepository:
    """hält abstimmungen im arbeitsspeicher."""

    def __init__(self) -> None:
        """legt einen leeren speicher an."""
        self._abstimmungen: dict[AbstimmungId, Abstimmung] = {}

    def speichern(self, abstimmung: Abstimmung) -> None:
        """legt eine abstimmung ab oder aktualisiert sie."""
        self._abstimmungen[abstimmung.id] = abstimmung

    def finde_nach_id(self, abstimmung_id: AbstimmungId) -> Abstimmung | None:
        """sucht eine abstimmung anhand ihrer kennung."""
        return self._abstimmungen.get(abstimmung_id)
