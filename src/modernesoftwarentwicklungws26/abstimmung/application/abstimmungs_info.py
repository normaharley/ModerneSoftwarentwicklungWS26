"""stellt der stimmabgabe status und optionen einer abstimmung bereit."""

from datetime import datetime
from typing import Protocol

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import Abstimmung
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


class AbstimmungRepository(Protocol):
    """beschreibt den benötigten zugriff auf abstimmungen."""

    def speichern(self, abstimmung: Abstimmung) -> None: ...

    def finde_nach_id(self, abstimmung_id: AbstimmungId) -> Abstimmung | None: ...


class AbstimmungsInfo:
    """beantwortet anfragen der stimmabgabe zu einer abstimmung."""

    def __init__(self, repository: AbstimmungRepository) -> None:
        """merkt sich den zugang zu den abstimmungen."""
        self._repository = repository

    def ist_offen(self, abstimmung_id: AbstimmungId, jetzt: datetime) -> bool:
        """prüft, ob eine vorhandene abstimmung gerade offen ist."""
        abstimmung = self._repository.finde_nach_id(abstimmung_id)
        return abstimmung is not None and abstimmung.ist_offen(jetzt)

    def option_ids(self, abstimmung_id: AbstimmungId) -> set[OptionId]:
        """liefert die kennungen der antwortmöglichkeiten."""
        abstimmung = self._repository.finde_nach_id(abstimmung_id)
        return {option.id for option in abstimmung.optionen} if abstimmung else set()
