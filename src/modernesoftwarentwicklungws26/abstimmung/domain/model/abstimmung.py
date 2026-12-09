"""Aggregate Root ``Abstimmung``, ihre Optionen und das interne Event ``AbstimmungGestartet``."""

import re
from dataclasses import dataclass
from datetime import datetime
from enum import Enum, auto
from typing import Self

from modernesoftwarentwicklungws26.shared.events import (
    AbstimmungBeendet,
    DomainEvent,
    StichtagErreicht,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId

_NICHT_LEER = re.compile(r"(?s).*\S.*")


def _pruefe(muster: re.Pattern[str], wert: str, bezeichnung: str) -> None:
    if not muster.fullmatch(wert):
        raise ValueError(f"{bezeichnung} ist ungültig: {wert!r}")


def _mit_zeitzone(zeitpunkt: datetime) -> datetime:
    if zeitpunkt.tzinfo is None:
        raise ValueError("Der Zeitpunkt braucht eine Zeitzone, z. B. datetime.now(UTC)")
    return zeitpunkt


class Abstimmungsstatus(Enum):
    ENTWURF = auto()
    AKTIV = auto()
    BEENDET = auto()


@dataclass(frozen=True)
class Abstimmungsoption:
    """Entity innerhalb der ``Abstimmung``, nur über die Root erreichbar."""

    id: OptionId
    bezeichnung: str

    def __post_init__(self) -> None:
        _pruefe(_NICHT_LEER, self.bezeichnung, "Bezeichnung")


@dataclass(frozen=True)
class AbstimmungGestartet(DomainEvent):
    """Internes Event ohne Empfänger: Die Stimmabgabe fragt ``ist_offen`` ab."""

    abstimmung_id: AbstimmungId


def _optionen_aus(bezeichnungen: list[str]) -> tuple[Abstimmungsoption, ...]:
    return tuple(Abstimmungsoption(OptionId.neu(), bezeichnung) for bezeichnung in bezeichnungen)


def _pruefe_inhalt(titel: str, optionen: tuple[Abstimmungsoption, ...]) -> None:
    _pruefe(_NICHT_LEER, titel, "Titel")
    if len(optionen) < 2:
        raise ValueError("Eine Abstimmung braucht mindestens zwei Optionen")
    if len({option.bezeichnung for option in optionen}) < len(optionen):
        raise ValueError("Eine Bezeichnung darf nicht doppelt vorkommen")


def _pruefe_zeitplan(stichtag: datetime, startzeit: datetime, endzeit: datetime) -> None:
    for zeitpunkt in (stichtag, startzeit, endzeit):
        _mit_zeitzone(zeitpunkt)
    if not stichtag < startzeit:
        raise ValueError("Der Stichtag muss vor der Startzeit liegen")
    if not startzeit < endzeit:
        raise ValueError("Die Endzeit muss nach der Startzeit liegen")


class Abstimmung:
    """Aggregate Root. Der Status wechselt nur ENTWURF → AKTIV → BEENDET (Übung 3, Kap. 4)."""

    def __init__(
        self,
        abstimmung_id: AbstimmungId,
        titel: str,
        beschreibung: str,
        optionen: tuple[Abstimmungsoption, ...],
        stichtag: datetime,
        startzeit: datetime,
        endzeit: datetime,
    ) -> None:
        _pruefe_inhalt(titel, optionen)
        _pruefe_zeitplan(stichtag, startzeit, endzeit)
        self._id = abstimmung_id
        self._titel = titel
        self._beschreibung = beschreibung
        self._optionen = optionen
        self._stichtag = stichtag
        self._startzeit = startzeit
        self._endzeit = endzeit
        self._status = Abstimmungsstatus.ENTWURF
        self._stichtag_gemeldet = False
        self._ereignisse: list[DomainEvent] = []

    @classmethod
    def erstellen(
        cls,
        titel: str,
        beschreibung: str,
        optionen: list[str],
        stichtag: datetime,
        startzeit: datetime,
        endzeit: datetime,
    ) -> Self:
        return cls(
            AbstimmungId.neu(),
            titel,
            beschreibung,
            _optionen_aus(optionen),
            stichtag,
            startzeit,
            endzeit,
        )

    @property
    def id(self) -> AbstimmungId:
        return self._id

    @property
    def titel(self) -> str:
        return self._titel

    @property
    def beschreibung(self) -> str:
        return self._beschreibung

    @property
    def optionen(self) -> tuple[Abstimmungsoption, ...]:
        return self._optionen

    @property
    def stichtag(self) -> datetime:
        return self._stichtag

    @property
    def startzeit(self) -> datetime:
        return self._startzeit

    @property
    def endzeit(self) -> datetime:
        return self._endzeit

    @property
    def status(self) -> Abstimmungsstatus:
        return self._status

    @property
    def stichtag_gemeldet(self) -> bool:
        return self._stichtag_gemeldet

    def bearbeiten(self, titel: str, beschreibung: str, optionen: list[str]) -> None:
        if self._status is not Abstimmungsstatus.ENTWURF:
            raise ValueError("Nur eine Abstimmung im Entwurf kann bearbeitet werden")
        neue_optionen = _optionen_aus(optionen)
        _pruefe_inhalt(titel, neue_optionen)
        self._titel, self._beschreibung, self._optionen = titel, beschreibung, neue_optionen

    def stichtag_melden(self, jetzt: datetime) -> None:
        if _mit_zeitzone(jetzt) < self._stichtag:
            raise ValueError("Der Stichtag ist noch nicht erreicht")
        if self._stichtag_gemeldet:
            return
        self._stichtag_gemeldet = True
        self._ereignisse.append(StichtagErreicht(jetzt, self._id, self._stichtag))

    def starten(self, jetzt: datetime) -> None:
        _mit_zeitzone(jetzt)
        if self._status is not Abstimmungsstatus.ENTWURF:
            raise ValueError("Nur eine Abstimmung im Entwurf kann gestartet werden")
        if jetzt < self._startzeit:
            raise ValueError("Die Startzeit ist noch nicht erreicht")
        self._status = Abstimmungsstatus.AKTIV
        self._ereignisse.append(AbstimmungGestartet(jetzt, self._id))

    def beenden(self, jetzt: datetime) -> None:
        _mit_zeitzone(jetzt)
        if self._status is not Abstimmungsstatus.AKTIV:
            raise ValueError("Nur eine aktive Abstimmung kann beendet werden")
        if jetzt < self._endzeit:
            raise ValueError("Die Endzeit ist noch nicht erreicht")
        self._status = Abstimmungsstatus.BEENDET
        optionen = tuple((option.id, option.bezeichnung) for option in self._optionen)
        self._ereignisse.append(AbstimmungBeendet(jetzt, self._id, self._titel, optionen))

    def ist_offen(self, jetzt: datetime) -> bool:
        _mit_zeitzone(jetzt)
        return self._status is Abstimmungsstatus.AKTIV and self._startzeit <= jetzt < self._endzeit

    def ereignisse_abholen(self) -> list[DomainEvent]:
        ereignisse, self._ereignisse = self._ereignisse, []
        return ereignisse
