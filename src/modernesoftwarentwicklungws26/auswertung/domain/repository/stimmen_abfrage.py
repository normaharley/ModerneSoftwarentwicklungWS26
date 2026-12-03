"""Port zum Open Host Service der Stimmabgabe (Übung 3, Kap. 5)."""

from typing import Protocol

from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


class StimmenAbfrage(Protocol):
    def zaehle_stimmen(self, abstimmung_id: AbstimmungId) -> dict[OptionId, int]: ...
