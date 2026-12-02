"""ereignisse, die mehrere kontexte kennen und austauschen können."""

from dataclasses import dataclass
from datetime import datetime

from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


@dataclass(frozen=True)
class DomainEvent:
    """Basis aller Domain-Events.

    Trägt bewusst nur den ``zeitpunkt``: Metadaten wie ``ausgeloest_von`` wurden
    abgelehnt (Übung 4, V4), weil ein ``StimmeAbgegeben`` mit Personenbezug das
    Wahlgeheimnis aufheben würde.
    """

    zeitpunkt: datetime


@dataclass(frozen=True)
class AbstimmungBeendet(DomainEvent):
    """überträgt die angaben für eine spätere ergebnisermittlung."""

    abstimmung_id: AbstimmungId
    titel: str
    optionen: tuple[tuple[OptionId, str], ...]
