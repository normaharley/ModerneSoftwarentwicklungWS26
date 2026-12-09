"""Anwendungsservice der Abstimmungsverwaltung (Übung 3, Kap. 5)."""

from collections.abc import Callable
from datetime import datetime

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.abstimmung.domain.repository.abstimmung_repository import (
    AbstimmungRepository,
)
from modernesoftwarentwicklungws26.shared.events import Publisher
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class AbstimmungService:
    """Erstellt Abstimmungen. ``pruefe_zeitplan`` übernimmt die Rolle der Zeitsteuerung (V7)."""

    def __init__(self, abstimmungen: AbstimmungRepository, publisher: Publisher) -> None:
        self._abstimmungen = abstimmungen
        self._publisher = publisher

    def erstelle_abstimmung(
        self,
        titel: str,
        beschreibung: str,
        optionen: list[str],
        stichtag: datetime,
        startzeit: datetime,
        endzeit: datetime,
    ) -> AbstimmungId:
        abstimmung = Abstimmung.erstellen(
            titel, beschreibung, optionen, stichtag, startzeit, endzeit
        )
        self._abstimmungen.speichern(abstimmung)
        return abstimmung.id

    def pruefe_zeitplan(self, jetzt: datetime) -> None:
        if jetzt.tzinfo is None:
            raise ValueError("Der Zeitpunkt braucht eine Zeitzone, z. B. datetime.now(UTC)")
        for abstimmung in self._abstimmungen.finde_nach_status(Abstimmungsstatus.ENTWURF):
            if not abstimmung.stichtag_gemeldet and jetzt >= abstimmung.stichtag:
                self._ausfuehren(abstimmung, abstimmung.stichtag_melden, jetzt)
            if jetzt >= abstimmung.startzeit:
                self._ausfuehren(abstimmung, abstimmung.starten, jetzt)
        for abstimmung in self._abstimmungen.finde_nach_status(Abstimmungsstatus.AKTIV):
            if jetzt >= abstimmung.endzeit:
                self._ausfuehren(abstimmung, abstimmung.beenden, jetzt)

    def _ausfuehren(
        self, abstimmung: Abstimmung, schritt: Callable[[datetime], None], jetzt: datetime
    ) -> None:
        schritt(jetzt)
        self._abstimmungen.speichern(abstimmung)
        for event in abstimmung.ereignisse_abholen():
            self._publisher.veroeffentliche(event)
