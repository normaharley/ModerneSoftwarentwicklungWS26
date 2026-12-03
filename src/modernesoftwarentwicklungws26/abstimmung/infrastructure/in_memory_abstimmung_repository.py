"""In-Memory-Adapter für das ``AbstimmungRepository``."""

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class InMemoryAbstimmungRepository:
    def __init__(self) -> None:
        self._speicher: dict[AbstimmungId, Abstimmung] = {}

    def speichern(self, abstimmung: Abstimmung) -> None:
        self._speicher[abstimmung.id] = abstimmung

    def finde_nach_id(self, abstimmung_id: AbstimmungId) -> Abstimmung | None:
        return self._speicher.get(abstimmung_id)

    def finde_nach_status(self, status: Abstimmungsstatus) -> list[Abstimmung]:
        return [abstimmung for abstimmung in self._speicher.values() if abstimmung.status is status]
