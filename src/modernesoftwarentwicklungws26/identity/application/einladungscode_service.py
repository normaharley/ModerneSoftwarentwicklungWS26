"""Anwendungsservice, der neuen Wahlberechtigten einen Einladungscode erzeugt (Übung 3, Kap. 5)."""

from datetime import datetime

from modernesoftwarentwicklungws26.identity.domain.model.einladungscode import Einladungscode
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    EinladungscodeId,
    MeldeId,
)
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    WaehlerverzeichnisErstellt,
)
from modernesoftwarentwicklungws26.identity.domain.repository.einladungscode_repository import (
    EinladungscodeRepository,
)
from modernesoftwarentwicklungws26.identity.domain.repository.melderegister import Melderegister
from modernesoftwarentwicklungws26.identity.domain.repository.person_repository import (
    PersonRepository,
)
from modernesoftwarentwicklungws26.identity.domain.repository.waehlerverzeichnis_repository import (
    WaehlerverzeichnisRepository,
)


class EinladungscodeService:
    """Policy auf ``WaehlerverzeichnisErstellt``: Codes nur für Gemeldete ohne Konto und Code."""

    def __init__(
        self,
        melderegister: Melderegister,
        verzeichnisse: WaehlerverzeichnisRepository,
        personen: PersonRepository,
        codes: EinladungscodeRepository,
    ) -> None:
        self._melderegister = melderegister
        self._verzeichnisse = verzeichnisse
        self._personen = personen
        self._codes = codes

    def generiere_codes_fuer_neue(
        self, event: WaehlerverzeichnisErstellt, ablaufdatum: datetime
    ) -> list[EinladungscodeId]:
        verzeichnis = self._verzeichnisse.finde_nach_abstimmung(event.abstimmung_id)
        if verzeichnis is None:
            raise ValueError("Wählerverzeichnis nicht gefunden")
        neue: list[EinladungscodeId] = []
        for eintrag in self._melderegister.wahlberechtigte(verzeichnis.stichtag):
            if not verzeichnis.enthaelt(eintrag.melde_id):
                continue
            if self._hat_konto_oder_gueltigen_code(eintrag.melde_id, event.zeitpunkt):
                continue
            code = Einladungscode.generieren(eintrag.melde_id, eintrag.adresse, ablaufdatum)
            self._codes.speichern(code)
            neue.append(code.id)
        return neue

    def _hat_konto_oder_gueltigen_code(self, melde_id: MeldeId, jetzt: datetime) -> bool:
        if self._personen.finde_nach_melde_id(melde_id) is not None:
            return True
        return any(
            not code.eingeloest and not code.ist_abgelaufen(jetzt)
            for code in self._codes.finde_nach_melde_id(melde_id)
        )
