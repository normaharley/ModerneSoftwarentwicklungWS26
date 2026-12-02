"""ermittelt ein ergebnis anhand der übergebenen abgeschlossenen abstimmung."""

from datetime import datetime
from typing import Protocol

from modernesoftwarentwicklungws26.auswertung.domain.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


class StimmenAbfrage(Protocol):
    """beschreibt die abfrage der zusammengezählten stimmen."""

    def zaehle_stimmen(self, abstimmung_id: AbstimmungId) -> dict[OptionId, int]: ...


class ErgebnisRepository(Protocol):
    """beschreibt das speichern und suchen von ergebnissen."""

    def speichern(self, ergebnis: Ergebnis) -> None: ...

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Ergebnis | None: ...


class AuswertungsService:
    """ermittelt einmalig ein ergebnis für eine beendete abstimmung."""

    def __init__(self, stimmen: StimmenAbfrage, ergebnisse: ErgebnisRepository) -> None:
        """merkt sich stimmenabfrage und ergebnisspeicher."""
        self._stimmen = stimmen
        self._ergebnisse = ergebnisse

    def werte_aus(self, event: AbstimmungBeendet, jetzt: datetime) -> Ergebnis:
        """zählt stimmen und speichert das ergebnis oder liefert das vorhandene."""
        # bei einer erneuten zustellung bleibt das erste ergebnis unverändert.
        vorhanden = self._ergebnisse.finde_nach_abstimmung(event.abstimmung_id)
        if vorhanden is not None:
            return vorhanden
        zaehler = self._stimmen.zaehle_stimmen(event.abstimmung_id)
        ids = {option_id for option_id, _ in event.optionen}
        if set(zaehler) - ids or any(anzahl < 0 for anzahl in zaehler.values()):
            raise ValueError("ungültige stimmen für diese abstimmung")
        ergebnis = Ergebnis(
            event.abstimmung_id,
            event.titel,
            tuple(
                (option_id, name, zaehler.get(option_id, 0)) for option_id, name in event.optionen
            ),
            jetzt,
        )
        self._ergebnisse.speichern(ergebnis)
        return ergebnis


class ErgebnisVeroeffentlichung:
    """gibt ermittelte ergebnisse ausdrücklich für die öffentliche ansicht frei."""

    def __init__(self, ergebnisse: ErgebnisRepository) -> None:
        """merkt sich den ergebnisspeicher und beginnt ohne freigegebene ergebnisse."""
        self._ergebnisse = ergebnisse
        self._freigegeben: set[AbstimmungId] = set()

    def veroeffentlichen(self, abstimmung_id: AbstimmungId) -> None:
        """gibt ein bereits ermitteltes ergebnis frei."""
        if self._ergebnisse.finde_nach_abstimmung(abstimmung_id) is None:
            raise ValueError("es gibt noch kein ergebnis")
        self._freigegeben.add(abstimmung_id)

    def anzeigen(self, abstimmung_id: AbstimmungId) -> Ergebnis | None:
        """liefert nur ein veröffentlichtes ergebnis."""
        if abstimmung_id not in self._freigegeben:
            return None
        return self._ergebnisse.finde_nach_abstimmung(abstimmung_id)
