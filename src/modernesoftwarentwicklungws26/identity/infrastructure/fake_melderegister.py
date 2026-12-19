"""Ersetzt das externe Melderegister in Tests und in der Demo (Übung 3, Kap. 5)."""

from collections.abc import Iterable
from datetime import datetime

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import Meldeeintrag


class FakeMelderegister:
    def __init__(self, eintraege: Iterable[Meldeeintrag] = ()) -> None:
        self.eintraege = list(eintraege)
        # Damit Tests sehen, zu welchem Stichtag gefragt wurde (Übung 5, Mutationstests).
        self.abgefragte_stichtage: list[datetime] = []

    def wahlberechtigte(self, stichtag: datetime) -> list[Meldeeintrag]:
        self.abgefragte_stichtage.append(stichtag)
        return list(self.eintraege)
