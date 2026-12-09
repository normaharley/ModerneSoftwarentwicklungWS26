"""Port für die Speicherung von Wählerverzeichnissen."""

from typing import Protocol

from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    Waehlerverzeichnis,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class WaehlerverzeichnisRepository(Protocol):
    def speichern(self, verzeichnis: Waehlerverzeichnis) -> None: ...

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Waehlerverzeichnis | None: ...
