"""In-Memory-Adapter für das ``WaehlerverzeichnisRepository``."""

from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    Waehlerverzeichnis,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class InMemoryWaehlerverzeichnisRepository:
    def __init__(self) -> None:
        self._speicher: dict[AbstimmungId, Waehlerverzeichnis] = {}

    def speichern(self, verzeichnis: Waehlerverzeichnis) -> None:
        self._speicher[verzeichnis.abstimmung_id] = verzeichnis

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Waehlerverzeichnis | None:
        return self._speicher.get(abstimmung_id)
