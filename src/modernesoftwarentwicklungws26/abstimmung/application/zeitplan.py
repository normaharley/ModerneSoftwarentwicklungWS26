"""prüft die zeitpunkte einer abstimmung und stößt die vorgesehenen schritte an."""

from collections.abc import Callable
from datetime import datetime

from modernesoftwarentwicklungws26.abstimmung.application.abschluss import abstimmung_beenden
from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info import (
    AbstimmungRepository,
)
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import Abstimmungsstatus
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class Zeitplan:
    """koordiniert die zeitpunkte, wenn eine externe zeitsteuerung ihn regelmäßig aufruft."""

    def __init__(
        self,
        abstimmungen: AbstimmungRepository,
        verzeichnis_erstellen: Callable[[AbstimmungId, datetime, datetime], None],
        auswerten: Callable[[AbstimmungBeendet, datetime], None],
    ) -> None:
        """nimmt speicher und rückruffunktionen für die anderen kontexte entgegen."""
        self._abstimmungen = abstimmungen
        self._verzeichnis_erstellen = verzeichnis_erstellen
        self._auswerten = auswerten
        self._stichtage: set[AbstimmungId] = set()
        self._offene_ereignisse: dict[AbstimmungId, AbstimmungBeendet] = {}

    def pruefen(self, abstimmung_id: AbstimmungId, jetzt: datetime) -> None:
        """holt fällige schritte nach und wiederholt eine fehlgeschlagene auswertung."""
        if jetzt.utcoffset() is None:
            raise ValueError("der zeitpunkt muss eine zeitzone enthalten")
        abstimmung = self._abstimmungen.finde_nach_id(abstimmung_id)
        if abstimmung is None:
            raise ValueError("abstimmung nicht gefunden")
        if jetzt >= abstimmung.stichtag and abstimmung_id not in self._stichtage:
            self._verzeichnis_erstellen(abstimmung_id, abstimmung.stichtag, jetzt)
            self._stichtage.add(abstimmung_id)
        if abstimmung.status is Abstimmungsstatus.ENTWURF and jetzt >= abstimmung.startzeit:
            abstimmung.starten(jetzt)
            self._abstimmungen.speichern(abstimmung)
        if abstimmung.status is Abstimmungsstatus.AKTIV and jetzt >= abstimmung.endzeit:
            self._offene_ereignisse[abstimmung_id] = abstimmung_beenden(
                self._abstimmungen, abstimmung_id, jetzt
            )
        event = self._offene_ereignisse.get(abstimmung_id)
        if event is not None:
            self._auswerten(event, jetzt)
            del self._offene_ereignisse[abstimmung_id]
