"""Anwendungsservice der Ergebnisverwaltung (Übung 3, Kap. 5)."""

from dataclasses import replace

from modernesoftwarentwicklungws26.auswertung.domain.model.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.auswertung.domain.repository.ergebnis_repository import (
    ErgebnisRepository,
)
from modernesoftwarentwicklungws26.auswertung.domain.repository.stimmen_abfrage import (
    StimmenAbfrage,
)
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class AuswertungsService:
    """Policy auf ``AbstimmungBeendet``. Pro Abstimmung entsteht höchstens ein Ergebnis."""

    def __init__(self, stimmen: StimmenAbfrage, ergebnisse: ErgebnisRepository) -> None:
        self._stimmen = stimmen
        self._ergebnisse = ergebnisse

    def werte_aus(self, event: AbstimmungBeendet) -> AbstimmungId:
        if self._ergebnisse.finde_nach_abstimmung(event.abstimmung_id) is not None:
            return event.abstimmung_id
        zaehlung = self._stimmen.zaehle_stimmen(event.abstimmung_id)
        if not set(zaehlung) <= {option_id for option_id, _ in event.optionen}:
            raise ValueError("Es gibt Stimmen für eine Option, die nicht zur Abstimmung gehört")
        verteilung = {option_id: zaehlung.get(option_id, 0) for option_id, _ in event.optionen}
        ergebnis = Ergebnis(
            event.abstimmung_id,
            event.titel,
            event.optionen,
            verteilung,
            sum(verteilung.values()),
            event.zeitpunkt,
        )
        self._ergebnisse.speichern(ergebnis)
        return event.abstimmung_id

    def veroeffentliche(self, abstimmung_id: AbstimmungId) -> None:
        ergebnis = self._ergebnisse.finde_nach_abstimmung(abstimmung_id)
        if ergebnis is None:
            raise ValueError("Für diese Abstimmung gibt es noch kein Ergebnis")
        self._ergebnisse.speichern(replace(ergebnis, veroeffentlicht=True))
