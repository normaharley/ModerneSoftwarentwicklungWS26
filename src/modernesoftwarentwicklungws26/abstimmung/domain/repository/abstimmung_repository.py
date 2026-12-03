"""Port für die Speicherung von Abstimmungen."""

from typing import Protocol

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class AbstimmungRepository(Protocol):
    def speichern(self, abstimmung: Abstimmung) -> None: ...

    def finde_nach_id(self, abstimmung_id: AbstimmungId) -> Abstimmung | None: ...

    def finde_nach_status(self, status: Abstimmungsstatus) -> list[Abstimmung]: ...
