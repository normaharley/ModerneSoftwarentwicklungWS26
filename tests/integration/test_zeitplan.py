"""prüft die zeitgesteuerte erstellung und auswertung einer abstimmung."""

from datetime import UTC, datetime, timedelta

from modernesoftwarentwicklungws26.abstimmung.application.zeitplan import Zeitplan
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsoption,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory import (
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.auswertung.application.auswertungs_service import (
    AuswertungsService,
    ErgebnisVeroeffentlichung,
)
from modernesoftwarentwicklungws26.auswertung.infrastructure.in_memory import (
    InMemoryErgebnisRepository,
)
from modernesoftwarentwicklungws26.identity.application.verzeichnis_service import (
    VerzeichnisService,
)
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import MeldeId
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory import InMemoryVerzeichnisse
from modernesoftwarentwicklungws26.shared.events import AbstimmungBeendet
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId


class Register:
    """liefert für den test einen festen meldeeintrag."""

    def wahlberechtigte(self, stichtag: datetime) -> set[MeldeId]:
        """liefert die bekannten melde-ids zum angefragten stichtag."""
        return {MeldeId("123")}


class Stimmen:
    """stellt für den test eine abstimmung ohne stimmen bereit."""

    def zaehle_stimmen(self, abstimmung_id: AbstimmungId) -> dict[OptionId, int]:
        """liefert ein leeres zählergebnis."""
        return {}


def test_zeitplan_und_veroeffentlichung() -> None:
    """holt fällige schritte nach und zeigt ein ergebnis erst nach freigabe."""
    start = datetime(2026, 1, 2, tzinfo=UTC)
    ende = start + timedelta(days=1)
    optionen = (Abstimmungsoption(OptionId.neu(), "ja"), Abstimmungsoption(OptionId.neu(), "nein"))
    abstimmung = Abstimmung(
        AbstimmungId.neu(), "frage", "", start - timedelta(days=1), start, ende, optionen
    )
    repo = InMemoryAbstimmungRepository()
    repo.speichern(abstimmung)
    verzeichnisse = InMemoryVerzeichnisse()
    verzeichnis_service = VerzeichnisService(Register(), verzeichnisse)
    ergebnisse = InMemoryErgebnisRepository()
    auswertung = AuswertungsService(Stimmen(), ergebnisse)
    freigabe = ErgebnisVeroeffentlichung(ergebnisse)

    def auswerten(event: AbstimmungBeendet, jetzt: datetime) -> None:
        """leitet das ende einer abstimmung an die auswertung weiter."""
        auswertung.werte_aus(event, jetzt)

    zeitplan = Zeitplan(repo, verzeichnis_service.erstellen, auswerten)
    zeitplan.pruefen(abstimmung.id, ende)
    zeitplan.pruefen(abstimmung.id, ende)
    assert abstimmung.status is Abstimmungsstatus.BEENDET
    assert verzeichnisse.finde_nach_abstimmung(abstimmung.id) is not None
    assert freigabe.anzeigen(abstimmung.id) is None
    freigabe.veroeffentlichen(abstimmung.id)
    assert freigabe.anzeigen(abstimmung.id) is not None
