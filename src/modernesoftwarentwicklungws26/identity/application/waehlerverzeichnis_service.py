"""Anwendungsservice, der zum Stichtag das Wählerverzeichnis erstellt (Übung 3, Kap. 5)."""

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import WaehlerverzeichnisId
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    Waehlerverzeichnis,
)
from modernesoftwarentwicklungws26.identity.domain.repository.melderegister import Melderegister
from modernesoftwarentwicklungws26.identity.domain.repository.waehlerverzeichnis_repository import (
    WaehlerverzeichnisRepository,
)
from modernesoftwarentwicklungws26.shared.events import Publisher, StichtagErreicht


class WaehlerverzeichnisService:
    """Policy auf ``StichtagErreicht``. Speichert nur die ``MeldeId``s, keine Namen."""

    def __init__(
        self,
        melderegister: Melderegister,
        verzeichnisse: WaehlerverzeichnisRepository,
        publisher: Publisher,
    ) -> None:
        self._melderegister = melderegister
        self._verzeichnisse = verzeichnisse
        self._publisher = publisher

    def erstelle_verzeichnis(self, event: StichtagErreicht) -> WaehlerverzeichnisId:
        vorhanden = self._verzeichnisse.finde_nach_abstimmung(event.abstimmung_id)
        if vorhanden is not None:
            return vorhanden.id
        eintraege = self._melderegister.wahlberechtigte(event.stichtag)
        verzeichnis = Waehlerverzeichnis.erstellen(
            event.abstimmung_id,
            event.stichtag,
            (eintrag.melde_id for eintrag in eintraege),
            event.zeitpunkt,
        )
        self._verzeichnisse.speichern(verzeichnis)
        for ereignis in verzeichnis.ereignisse_abholen():
            self._publisher.veroeffentliche(ereignis)
        return verzeichnis.id
