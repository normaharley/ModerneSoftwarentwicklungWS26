"""beendet eine abstimmung und erstellt das ereignis für die auswertung."""

from datetime import datetime

from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info import (
    AbstimmungRepository,
)
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


def abstimmung_beenden(
    repository: AbstimmungRepository, abstimmung_id: AbstimmungId, jetzt: datetime
) -> AbstimmungBeendet:
    """beendet die abstimmung und liefert ihre daten als ereignis zurück."""
    abstimmung = repository.finde_nach_id(abstimmung_id)
    if abstimmung is None:
        raise ValueError("abstimmung nicht gefunden")
    abstimmung.beenden(jetzt)
    repository.speichern(abstimmung)
    # das ereignis enthält keine personenbezogenen daten oder einzelnen stimmen.
    return AbstimmungBeendet(
        zeitpunkt=jetzt,
        abstimmung_id=abstimmung.id,
        titel=abstimmung.titel,
        optionen=tuple((option.id, option.bezeichnung) for option in abstimmung.optionen),
    )
