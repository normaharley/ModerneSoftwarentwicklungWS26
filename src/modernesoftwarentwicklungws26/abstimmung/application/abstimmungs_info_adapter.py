"""Erfüllt ``AbstimmungsInfo`` der Stimmabgabe (Published Language, Übung 3, Kap. 5)."""

from datetime import datetime

from modernesoftwarentwicklungws26.abstimmung.domain.repository.abstimmung_repository import (
    AbstimmungRepository,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


class AbstimmungsInfoAdapter:
    def __init__(self, abstimmungen: AbstimmungRepository) -> None:
        self._abstimmungen = abstimmungen

    def ist_offen(self, abstimmung_id: AbstimmungId, jetzt: datetime) -> bool:
        abstimmung = self._abstimmungen.finde_nach_id(abstimmung_id)
        return abstimmung is not None and abstimmung.ist_offen(jetzt)

    def option_ids(self, abstimmung_id: AbstimmungId) -> set[OptionId]:
        abstimmung = self._abstimmungen.finde_nach_id(abstimmung_id)
        if abstimmung is None:
            return set()
        return {option.id for option in abstimmung.optionen}
