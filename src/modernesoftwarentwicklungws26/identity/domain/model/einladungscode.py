"""Aggregate Root ``Einladungscode``: über die ``MeldeId`` an genau einen Meldeeintrag gebunden."""

from datetime import datetime
from typing import Self

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EinladungscodeId,
    EinladungscodeWert,
    MeldeId,
    _mit_zeitzone,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId


class Einladungscode:
    """Aggregate Root. Wird höchstens einmal und nur vor dem Ablaufdatum eingelöst."""

    def __init__(
        self,
        einladungscode_id: EinladungscodeId,
        code: EinladungscodeWert,
        melde_id: MeldeId,
        adresse: Adresse,
        ablaufdatum: datetime,
    ) -> None:
        self._id = einladungscode_id
        self._code = code
        self._melde_id = melde_id
        self._adresse = adresse
        self._ablaufdatum = _mit_zeitzone(ablaufdatum)
        self._eingeloest_von: PersonId | None = None

    @classmethod
    def generieren(cls, melde_id: MeldeId, adresse: Adresse, ablaufdatum: datetime) -> Self:
        return cls(EinladungscodeId.neu(), EinladungscodeWert.neu(), melde_id, adresse, ablaufdatum)

    @property
    def id(self) -> EinladungscodeId:
        return self._id

    @property
    def code(self) -> EinladungscodeWert:
        return self._code

    @property
    def melde_id(self) -> MeldeId:
        return self._melde_id

    @property
    def adresse(self) -> Adresse:
        return self._adresse

    @property
    def ablaufdatum(self) -> datetime:
        return self._ablaufdatum

    @property
    def eingeloest(self) -> bool:
        return self._eingeloest_von is not None

    @property
    def eingeloest_von(self) -> PersonId | None:
        return self._eingeloest_von

    def ist_abgelaufen(self, jetzt: datetime) -> bool:
        return _mit_zeitzone(jetzt) >= self._ablaufdatum

    def einloesen(self, person_id: PersonId, jetzt: datetime) -> None:
        if self.ist_abgelaufen(jetzt):
            raise ValueError("Der Einladungscode ist abgelaufen")
        if self.eingeloest:
            raise ValueError("Der Einladungscode wurde bereits eingelöst")
        self._eingeloest_von = person_id
