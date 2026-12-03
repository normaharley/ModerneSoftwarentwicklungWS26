"""Aggregate Root ``Person`` und ihr internes Event ``PersonVerifiziert`` (Übung 3, Kap. 6)."""

from dataclasses import dataclass
from datetime import datetime
from typing import Self

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    _NICHT_LEER,
    Adresse,
    EmailAdresse,
    MeldeId,
    PasswortHash,
    Rolle,
    _mit_zeitzone,
    _pruefe,
)
from modernesoftwarentwicklungws26.shared.events import DomainEvent
from modernesoftwarentwicklungws26.shared.ids import PersonId


@dataclass(frozen=True)
class PersonVerifiziert(DomainEvent):
    """Internes Event ohne Empfänger: Die Stimmabgabe fragt ``WahlberechtigungPruefer``."""

    person_id: PersonId


class Person:
    """Aggregate Root. Ein Admin kann nie abstimmen, ein Bürger erst nach der Verifizierung."""

    def __init__(
        self,
        person_id: PersonId,
        name: str,
        email: EmailAdresse,
        passwort_hash: PasswortHash,
        adresse: Adresse | None,
        rolle: Rolle,
    ) -> None:
        self._id = person_id
        self._name = name
        self._email = email
        self._passwort_hash = passwort_hash
        self._adresse = adresse
        self._rolle = rolle
        self._verifiziert = False
        self._melde_id: MeldeId | None = None
        self._ereignisse: list[DomainEvent] = []

    @classmethod
    def registrieren(cls, name: str, email: EmailAdresse, passwort: str, adresse: Adresse) -> Self:
        _pruefe(_NICHT_LEER, name, "Name")
        return cls(
            PersonId.neu(), name, email, PasswortHash.aus_klartext(passwort), adresse, Rolle.BUERGER
        )

    @classmethod
    def als_admin_anlegen(cls, name: str, email: EmailAdresse, passwort: str) -> Self:
        _pruefe(_NICHT_LEER, name, "Name")
        admin = cls(
            PersonId.neu(), name, email, PasswortHash.aus_klartext(passwort), None, Rolle.ADMIN
        )
        admin._verifiziert = True
        return admin

    def verifizieren(self, melde_id: MeldeId, jetzt: datetime) -> None:
        _mit_zeitzone(jetzt)
        if self._rolle is Rolle.ADMIN:
            raise ValueError("Ein Admin wird nicht über einen Einladungscode verifiziert")
        if self._melde_id is not None and self._melde_id != melde_id:
            raise ValueError("Die Person ist bereits einem anderen Meldeeintrag zugeordnet")
        self._melde_id = melde_id
        self._verifiziert = True
        self._ereignisse.append(PersonVerifiziert(jetzt, self._id))

    def passwort_pruefen(self, klartext: str) -> bool:
        return self._passwort_hash.passt_zu(klartext)

    def darf_abstimmen(self) -> bool:
        return self._rolle is Rolle.BUERGER and self._verifiziert

    def ereignisse_abholen(self) -> list[DomainEvent]:
        ereignisse, self._ereignisse = self._ereignisse, []
        return ereignisse

    @property
    def id(self) -> PersonId:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def email(self) -> EmailAdresse:
        return self._email

    @property
    def adresse(self) -> Adresse | None:
        return self._adresse

    @property
    def melde_id(self) -> MeldeId | None:
        return self._melde_id
