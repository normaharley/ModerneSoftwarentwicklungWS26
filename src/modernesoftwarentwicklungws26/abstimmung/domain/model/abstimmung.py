"""verwaltet abstimmungen, ihre optionen und erlaubte zustandswechsel."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


class Abstimmungsstatus(Enum):
    """beschreibt die möglichen phasen einer abstimmung."""

    ENTWURF = "entwurf"
    AKTIV = "aktiv"
    BEENDET = "beendet"


@dataclass(frozen=True)
class Abstimmungsoption:
    """beschreibt eine auswählbare antwort mit eigener kennung."""

    id: OptionId
    bezeichnung: str

    def __post_init__(self) -> None:
        """lehnt eine leere bezeichnung ab."""
        if not self.bezeichnung.strip():
            raise ValueError("Die Bezeichnung darf nicht leer sein")


@dataclass
class Abstimmung:
    """hält die abstimmung und prüft ihre fachlichen regeln."""

    id: AbstimmungId
    titel: str
    beschreibung: str
    stichtag: datetime
    startzeit: datetime
    endzeit: datetime
    optionen: tuple[Abstimmungsoption, ...]
    status: Abstimmungsstatus = field(default=Abstimmungsstatus.ENTWURF, init=False)

    def __post_init__(self) -> None:
        """prüft zeitpunkte und inhalt beim erstellen."""
        # zeitzonen verhindern mehrdeutige vergleiche der zeitpunkte.
        if any(x.utcoffset() is None for x in (self.stichtag, self.startzeit, self.endzeit)):
            raise ValueError("Zeitpunkte müssen eine Zeitzone enthalten")
        if not self.stichtag < self.startzeit < self.endzeit:
            raise ValueError("Stichtag, Start und Ende müssen aufeinander folgen")
        self._pruefe_inhalt(self.titel, self.optionen)

    @staticmethod
    def _pruefe_inhalt(titel: str, optionen: tuple[Abstimmungsoption, ...]) -> None:
        """prüft titel und antwortmöglichkeiten auf gültigkeit und eindeutigkeit."""
        if not titel.strip():
            raise ValueError("Der Titel darf nicht leer sein")
        if len(optionen) < 2:
            raise ValueError("Mindestens zwei Optionen sind erforderlich")
        if len({o.bezeichnung for o in optionen}) != len(optionen):
            raise ValueError("Optionen dürfen nicht doppelt vorkommen")
        if len({o.id for o in optionen}) != len(optionen):
            raise ValueError("Optionen müssen verschiedene IDs haben")

    def bearbeiten(
        self, titel: str, beschreibung: str, optionen: tuple[Abstimmungsoption, ...]
    ) -> None:
        """ändert die inhalte eines noch nicht gestarteten entwurfs."""
        # nach dem start müssen die antwortmöglichkeiten unverändert bleiben.
        if self.status is not Abstimmungsstatus.ENTWURF:
            raise ValueError("Nur ein Entwurf darf bearbeitet werden")
        self._pruefe_inhalt(titel, optionen)
        self.titel, self.beschreibung, self.optionen = titel, beschreibung, optionen

    def starten(self, jetzt: datetime) -> None:
        """startet den entwurf frühestens zur vorgesehenen startzeit."""
        if self.status is not Abstimmungsstatus.ENTWURF or jetzt < self.startzeit:
            raise ValueError("Die Abstimmung kann noch nicht gestartet werden")
        self.status = Abstimmungsstatus.AKTIV

    def beenden(self, jetzt: datetime) -> None:
        """beendet eine aktive abstimmung frühestens zur vorgesehenen endzeit."""
        if self.status is not Abstimmungsstatus.AKTIV or jetzt < self.endzeit:
            raise ValueError("Die Abstimmung kann noch nicht beendet werden")
        self.status = Abstimmungsstatus.BEENDET

    def ist_offen(self, jetzt: datetime) -> bool:
        """gibt an, ob zum angegebenen zeitpunkt abgestimmt werden darf."""
        # die startzeit zählt dazu, die endzeit bereits nicht mehr.
        return self.status is Abstimmungsstatus.AKTIV and self.startzeit <= jetzt < self.endzeit
