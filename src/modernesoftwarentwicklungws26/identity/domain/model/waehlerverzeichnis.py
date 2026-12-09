"""Aggregate Root ``Waehlerverzeichnis`` und sein internes Event ``WaehlerverzeichnisErstellt``."""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime
from typing import Self

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    MeldeId,
    WaehlerverzeichnisId,
    _mit_zeitzone,
)
from modernesoftwarentwicklungws26.shared.events import DomainEvent
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


@dataclass(frozen=True)
class WaehlerverzeichnisErstellt(DomainEvent):
    """Bleibt in ``identity`` und trägt keine ``MeldeId`` (Übung 3, Kap. 5)."""

    abstimmung_id: AbstimmungId


class Waehlerverzeichnis:
    """Aggregate Root. Ab dem Stichtag erstellt und danach unveränderlich (Übung 3, Kap. 4)."""

    def __init__(
        self,
        waehlerverzeichnis_id: WaehlerverzeichnisId,
        abstimmung_id: AbstimmungId,
        stichtag: datetime,
        melde_ids: Iterable[MeldeId],
        erstellt_am: datetime,
    ) -> None:
        if _mit_zeitzone(erstellt_am) < _mit_zeitzone(stichtag):
            raise ValueError("Ein Wählerverzeichnis wird erst ab dem Stichtag erstellt")
        self._id = waehlerverzeichnis_id
        self._abstimmung_id = abstimmung_id
        self._stichtag = stichtag
        self._melde_ids = frozenset(melde_ids)
        self._erstellt_am = erstellt_am
        self._ereignisse: list[DomainEvent] = []

    @classmethod
    def erstellen(
        cls,
        abstimmung_id: AbstimmungId,
        stichtag: datetime,
        melde_ids: Iterable[MeldeId],
        jetzt: datetime,
    ) -> Self:
        verzeichnis = cls(WaehlerverzeichnisId.neu(), abstimmung_id, stichtag, melde_ids, jetzt)
        verzeichnis._ereignisse.append(WaehlerverzeichnisErstellt(jetzt, abstimmung_id))
        return verzeichnis

    @property
    def id(self) -> WaehlerverzeichnisId:
        return self._id

    @property
    def abstimmung_id(self) -> AbstimmungId:
        return self._abstimmung_id

    @property
    def stichtag(self) -> datetime:
        return self._stichtag

    @property
    def melde_ids(self) -> frozenset[MeldeId]:
        return self._melde_ids

    @property
    def erstellt_am(self) -> datetime:
        return self._erstellt_am

    def enthaelt(self, melde_id: MeldeId) -> bool:
        return melde_id in self._melde_ids

    def ereignisse_abholen(self) -> list[DomainEvent]:
        ereignisse, self._ereignisse = self._ereignisse, []
        return ereignisse
