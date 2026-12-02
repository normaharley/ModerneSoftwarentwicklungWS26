"""fachliche grundlagen für die prüfung der wahlberechtigung."""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import MeldeId
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, PersonId


class Rolle(Enum):
    """unterscheidet bürger und verwaltende personen."""

    BUERGER = "buerger"
    ADMIN = "admin"


@dataclass(frozen=True)
class WahlberechtigtePerson:
    """enthält nur die angaben, die für die berechtigungsprüfung nötig sind."""

    id: PersonId
    rolle: Rolle
    melde_id: MeldeId | None = None

    def darf_abstimmen(self) -> bool:
        """prüft die grundvoraussetzungen für eine stimmabgabe."""
        # eine melde-id steht hier für eine bereits verifizierte person.
        return self.rolle is Rolle.BUERGER and self.melde_id is not None


@dataclass(frozen=True)
class Waehlerverzeichnis:
    """hält die zum stichtag wahlberechtigten melde-ids unveränderlich fest."""

    abstimmung_id: AbstimmungId
    stichtag: datetime
    erstellt_am: datetime
    melde_ids: frozenset[MeldeId]

    def __post_init__(self) -> None:
        """prüft den erstellungszeitpunkt und schützt die menge vor änderungen."""
        if self.stichtag.utcoffset() is None or self.erstellt_am.utcoffset() is None:
            raise ValueError("zeitpunkte müssen eine zeitzone enthalten")
        if self.erstellt_am < self.stichtag:
            raise ValueError("das verzeichnis darf erst zum stichtag erstellt werden")
        # eine kopie verhindert, dass eine übergebene veränderliche menge später wirkt.
        object.__setattr__(self, "melde_ids", frozenset(self.melde_ids))

    def enthaelt(self, melde_id: MeldeId) -> bool:
        """prüft, ob eine melde-id im verzeichnis steht."""
        return melde_id in self.melde_ids
