"""Read Model ``Ergebnis`` der Ergebnisverwaltung (Übung 3, Kap. 4)."""

from dataclasses import dataclass
from datetime import datetime

from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


@dataclass(frozen=True)
class Ergebnis:
    """Einmalig aus den Stimmen berechnet. Nur ``veroeffentlicht`` ändert sich danach noch."""

    abstimmung_id: AbstimmungId
    titel: str
    optionen: tuple[tuple[OptionId, str], ...]
    stimmenverteilung: dict[OptionId, int]
    beteiligung: int
    ermittelt_am: datetime
    veroeffentlicht: bool = False
