"""registriert konten und verknüpft sie über einen einladungscode mit einer melde-id."""

import hashlib
import hmac
import secrets
from dataclasses import dataclass, replace
from datetime import datetime

from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    EinladungscodeWert,
    EmailAdresse,
    MeldeId,
)
from modernesoftwarentwicklungws26.identity.domain.model.wahlberechtigung import (
    Rolle,
    WahlberechtigtePerson,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId


@dataclass(frozen=True)
class Konto:
    """speichert die kontodaten ohne das passwort im klartext."""

    id: PersonId
    name: str
    email: EmailAdresse
    salt: bytes
    passwort_hash: bytes
    melde_id: MeldeId | None = None


@dataclass(frozen=True)
class Einladung:
    """bindet einen einmal verwendbaren code an einen meldeeintrag."""

    code: EinladungscodeWert
    melde_id: MeldeId
    ablauf: datetime
    eingeloest: bool = False


class Registrierung:
    """verwaltet konten und codes im arbeitsspeicher für einen einzelnen prozess."""

    def __init__(self) -> None:
        """legt leere speicher für konten und einladungen an."""
        self._konten: dict[PersonId, Konto] = {}
        self._einladungen: dict[EinladungscodeWert, Einladung] = {}

    def registrieren(self, name: str, email: EmailAdresse, passwort: str) -> PersonId:
        """erstellt ein noch nicht verifiziertes konto mit einem gesalzenen passwort-hash."""
        if not name.strip() or not passwort:
            raise ValueError("name und passwort dürfen nicht leer sein")
        if any(k.email == email for k in self._konten.values()):
            raise ValueError("die e-mail-adresse wird bereits verwendet")
        salt = secrets.token_bytes(16)
        passwort_hash = hashlib.pbkdf2_hmac("sha256", passwort.encode(), salt, 600_000)
        konto = Konto(PersonId.neu(), name, email, salt, passwort_hash)
        self._konten[konto.id] = konto
        return konto.id

    def anmelden(self, email: EmailAdresse, passwort: str) -> PersonId | None:
        """prüft die anmeldedaten und liefert bei erfolg die personen-id."""
        konto = next((k for k in self._konten.values() if k.email == email), None)
        if konto is None:
            return None
        pruefwert = hashlib.pbkdf2_hmac("sha256", passwort.encode(), konto.salt, 600_000)
        return konto.id if hmac.compare_digest(konto.passwort_hash, pruefwert) else None

    def einladung_hinterlegen(self, einladung: Einladung) -> None:
        """hinterlegt einen code, der außerhalb dieser klasse ausgegeben werden muss."""
        if einladung.ablauf.utcoffset() is None:
            raise ValueError("der ablaufzeitpunkt muss eine zeitzone enthalten")
        if einladung.code in self._einladungen:
            raise ValueError("der code existiert bereits")
        self._einladungen[einladung.code] = einladung

    def verifizieren(self, person_id: PersonId, code: EinladungscodeWert, jetzt: datetime) -> None:
        """verknüpft ein konto einmalig mit der melde-id eines gültigen codes."""
        konto = self._konten.get(person_id)
        einladung = self._einladungen.get(code)
        if jetzt.utcoffset() is None:
            raise ValueError("der zeitpunkt muss eine zeitzone enthalten")
        if konto is None or konto.melde_id is not None or einladung is None:
            raise ValueError("konto oder einladung ist ungültig")
        if einladung.eingeloest or jetzt >= einladung.ablauf:
            raise ValueError("der code wurde bereits eingelöst oder ist abgelaufen")
        if any(k.melde_id == einladung.melde_id for k in self._konten.values()):
            raise ValueError("zu dieser melde-id existiert bereits ein konto")
        self._konten[person_id] = replace(konto, melde_id=einladung.melde_id)
        self._einladungen[code] = replace(einladung, eingeloest=True)

    def finde_nach_id(self, person_id: PersonId) -> WahlberechtigtePerson | None:
        """gibt nur die für die wahlberechtigung benötigten daten zurück."""
        konto = self._konten.get(person_id)
        if konto is None:
            return None
        return WahlberechtigtePerson(konto.id, Rolle.BUERGER, konto.melde_id)
