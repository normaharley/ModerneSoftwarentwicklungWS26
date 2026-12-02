"""erstellt ein wählerverzeichnis aus den angaben eines melderegisters."""

from datetime import datetime
from typing import Protocol

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import MeldeId
from modernesoftwarentwicklungws26.identity.domain.model.wahlberechtigung import Waehlerverzeichnis
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId


class Melderegister(Protocol):
    """beschreibt den zugang zu den zum stichtag wahlberechtigten meldeeinträgen."""

    def wahlberechtigte(self, stichtag: datetime) -> set[MeldeId]: ...


class VerzeichnisSpeicher(Protocol):
    """beschreibt den speicher für wählerverzeichnisse."""

    def speichern(self, verzeichnis: Waehlerverzeichnis) -> None: ...

    def finde_nach_abstimmung(self, abstimmung_id: AbstimmungId) -> Waehlerverzeichnis | None: ...


class VerzeichnisService:
    """verknüpft das melderegister mit dem speicher für wählerverzeichnisse."""

    def __init__(self, register: Melderegister, verzeichnisse: VerzeichnisSpeicher) -> None:
        """merkt sich die benötigten schnittstellen."""
        self._register = register
        self._verzeichnisse = verzeichnisse

    def erstellen(self, abstimmung_id: AbstimmungId, stichtag: datetime, jetzt: datetime) -> None:
        """erstellt höchstens ein verzeichnis und speichert nur die melde-ids."""
        if self._verzeichnisse.finde_nach_abstimmung(abstimmung_id) is not None:
            return
        if stichtag.utcoffset() is None or jetzt.utcoffset() is None or jetzt < stichtag:
            raise ValueError("ein verzeichnis darf erst ab dem stichtag erstellt werden")
        ids = self._register.wahlberechtigte(stichtag)
        self._verzeichnisse.speichern(
            Waehlerverzeichnis(abstimmung_id, stichtag, jetzt, frozenset(ids))
        )
