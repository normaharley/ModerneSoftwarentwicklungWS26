"""ACL zum externen Melderegister (Übung 3, Kap. 5)."""

from datetime import datetime
from typing import Protocol

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import Meldeeintrag


class Melderegister(Protocol):
    def wahlberechtigte(self, stichtag: datetime) -> list[Meldeeintrag]: ...
