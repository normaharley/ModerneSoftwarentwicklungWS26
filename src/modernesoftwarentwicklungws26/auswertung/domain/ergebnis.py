"""unveränderliche ergebnisansicht einer beendeten abstimmung."""

from dataclasses import dataclass
from datetime import datetime

from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


@dataclass(frozen=True)
class Ergebnis:
    """hält die summierten stimmen und den zeitpunkt der ermittlung fest."""

    abstimmung_id: AbstimmungId
    titel: str
    # die tupel enthalten jeweils options-id, bezeichnung und anzahl der stimmen.
    stimmen: tuple[tuple[OptionId, str, int], ...]
    ermittelt_am: datetime

    @property
    def beteiligung(self) -> int:
        """addiert die stimmen aller antwortmöglichkeiten."""
        return sum(anzahl for _, _, anzahl in self.stimmen)
