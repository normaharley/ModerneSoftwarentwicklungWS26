"""Port für die Speicherung von Einladungscodes."""

from typing import Protocol

from modernesoftwarentwicklungws26.identity.domain.model.einladungscode import Einladungscode
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    EinladungscodeWert,
    MeldeId,
)


class EinladungscodeRepository(Protocol):
    def speichern(self, code: Einladungscode) -> None: ...

    def finde_nach_wert(self, code_wert: EinladungscodeWert) -> Einladungscode | None: ...

    def finde_nach_melde_id(self, melde_id: MeldeId) -> list[Einladungscode]: ...
