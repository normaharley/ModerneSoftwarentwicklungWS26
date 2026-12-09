"""Ersetzt das externe Melderegister in Tests und in der Demo (Übung 3, Kap. 5)."""

from collections.abc import Iterable
from datetime import datetime

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import Meldeeintrag


class FakeMelderegister:
    def __init__(self, eintraege: Iterable[Meldeeintrag] = ()) -> None:
        self.eintraege = list(eintraege)

    def wahlberechtigte(self, stichtag: datetime) -> list[Meldeeintrag]:
        return list(self.eintraege)
