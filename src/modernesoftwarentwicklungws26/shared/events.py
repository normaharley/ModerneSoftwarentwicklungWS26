"""Domain-Events, die mehrere Bounded Contexts kennen (Übung 3, Kap. 3: ``shared/events``).

Dazu der einfache In-Process-Publisher aus Übung 4, V3.
"""

from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Protocol

from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


@dataclass(frozen=True)
class DomainEvent:
    """Basis aller Domain-Events.

    Trägt bewusst nur den ``zeitpunkt``: Metadaten wie ``ausgeloest_von`` wurden
    abgelehnt (Übung 4, V4), weil ein ``StimmeAbgegeben`` mit Personenbezug das
    Wahlgeheimnis aufheben würde.
    """

    zeitpunkt: datetime


@dataclass(frozen=True)
class StichtagErreicht(DomainEvent):
    """Integration-Event von ``abstimmung`` an ``identity``: Wählerverzeichnis erstellen."""

    abstimmung_id: AbstimmungId
    stichtag: datetime


@dataclass(frozen=True)
class AbstimmungBeendet(DomainEvent):
    """Integration-Event von ``abstimmung`` an ``auswertung``.

    Titel und Optionen reisen mit, damit die Auswertung ohne Rückgriff auf andere
    Contexts auskommt (Übung 3, Kap. 5).
    """

    abstimmung_id: AbstimmungId
    titel: str
    optionen: tuple[tuple[OptionId, str], ...]


class Publisher(Protocol):
    def veroeffentliche(self, event: DomainEvent) -> None: ...


class InProcessPublisher:
    """Stellt ein Event synchron allen Abonnenten seines genauen Typs zu."""

    def __init__(self) -> None:
        self._abonnenten: dict[type[DomainEvent], list[Callable[[Any], object]]] = defaultdict(list)

    def abonniere[E: DomainEvent](self, event_typ: type[E], handler: Callable[[E], object]) -> None:
        self._abonnenten[event_typ].append(handler)

    def veroeffentliche(self, event: DomainEvent) -> None:
        for handler in self._abonnenten.get(type(event), []):
            handler(event)
