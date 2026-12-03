"""In-Memory-Adapter für das ``EinladungscodeRepository``."""

from modernesoftwarentwicklungws26.identity.domain.model.einladungscode import Einladungscode
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    EinladungscodeId,
    EinladungscodeWert,
    MeldeId,
)


class InMemoryEinladungscodeRepository:
    def __init__(self) -> None:
        self._speicher: dict[EinladungscodeId, Einladungscode] = {}

    def speichern(self, code: Einladungscode) -> None:
        self._speicher[code.id] = code

    def finde_nach_wert(self, code_wert: EinladungscodeWert) -> Einladungscode | None:
        return next((c for c in self._speicher.values() if c.code == code_wert), None)

    def finde_nach_melde_id(self, melde_id: MeldeId) -> list[Einladungscode]:
        return [c for c in self._speicher.values() if c.melde_id == melde_id]
