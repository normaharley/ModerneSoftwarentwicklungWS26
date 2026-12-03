"""Value Objects des Bounded Context ``identity``.

Alle Value Objects sind unveränderlich und validieren sich beim Erzeugen selbst.
Ungültige Eingaben führen zu einem ``ValueError``.
"""

import hashlib
import hmac
import re
import secrets
from dataclasses import dataclass, field, fields
from datetime import datetime
from enum import Enum, auto
from typing import Self

from modernesoftwarentwicklungws26.shared.ids import EntitaetsId

# Nur ASCII-Zeichenklassen, kein re.IGNORECASE: Mit IGNORECASE würde [a-z] auch das
# Kelvin-Zeichen (U+212A) akzeptieren, das .lower() anschließend zu "k" macht.
_EMAIL = re.compile(
    r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}"
)
_NICHT_LEER = re.compile(r"(?s).*\S.*")
# [0-9] statt \d: \d akzeptiert auch Unicode-Ziffern wie "٢٦٧٢١".
_PLZ = re.compile(r"[0-9]{5}")
# Crockford-Base32 ohne die verwechselbaren Buchstaben I, L, O, U.
_EINLADUNGSCODE_ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
_EINLADUNGSCODE_LAENGE = 12
_EINLADUNGSCODE = re.compile(f"[{_EINLADUNGSCODE_ALPHABET}]{{{_EINLADUNGSCODE_LAENGE}}}")
_PASSWORT_HASH = re.compile(r"pbkdf2_sha256\$[1-9][0-9]*\$[0-9a-f]{32}\$[0-9a-f]{64}")
_PBKDF2_ITERATIONEN = 600_000


def _pruefe(muster: re.Pattern[str], wert: str, bezeichnung: str) -> None:
    """Wirft ``ValueError``, wenn ``wert`` nicht vollständig auf ``muster`` passt.

    Ein Nicht-``str`` löst bewusst ``TypeError`` aus (siehe Übung 4, A4).
    """
    if not muster.fullmatch(wert):
        raise ValueError(f"{bezeichnung} ist ungültig: {wert!r}")


def _mit_zeitzone(zeitpunkt: datetime) -> datetime:
    if zeitpunkt.tzinfo is None:
        raise ValueError("Der Zeitpunkt braucht eine Zeitzone, z. B. datetime.now(UTC)")
    return zeitpunkt


@dataclass(frozen=True)
class EmailAdresse:
    """E-Mail-Adresse einer Person, wird klein geschrieben gespeichert."""

    wert: str

    def __post_init__(self) -> None:
        # Erst auf der Roheingabe prüfen, dann normalisieren (siehe Kommentar bei _EMAIL).
        _pruefe(_EMAIL, self.wert, "E-Mail-Adresse")
        object.__setattr__(self, "wert", self.wert.lower())


@dataclass(frozen=True)
class Adresse:
    """Postanschrift in Deutschland."""

    strasse: str
    hausnummer: str
    plz: str
    ort: str

    def __post_init__(self) -> None:
        for feld in fields(self):
            _pruefe(_NICHT_LEER, getattr(self, feld.name), feld.name)
        _pruefe(_PLZ, self.plz, "plz")


@dataclass(frozen=True)
class EinladungscodeWert:
    """Einladungscode aus 12 Zeichen Crockford-Base32."""

    wert: str

    def __post_init__(self) -> None:
        _pruefe(_EINLADUNGSCODE, self.wert, "Einladungscode")

    @classmethod
    def neu(cls) -> Self:
        """Erzeugt einen zufälligen Code (2^60 Möglichkeiten).

        ``secrets`` statt ``random``: Codes aus ``random`` wären vorhersagbar.
        """
        zeichen = (secrets.choice(_EINLADUNGSCODE_ALPHABET) for _ in range(_EINLADUNGSCODE_LAENGE))
        return cls("".join(zeichen))


@dataclass(frozen=True)
class MeldeId:
    """Kennung eines Meldeeintrags, unverändert aus dem Melderegister übernommen.

    Bindet Einladungscode und verifiziertes Konto an genau einen Meldeeintrag und bleibt
    bei einem Umzug innerhalb des Gebiets gleich. Das Format bestimmt das externe
    Melderegister, deshalb wird nur „nicht leer“ geprüft (Übung 3, Kap. 6).
    Verlässt nie den Context ``identity``.
    """

    wert: str

    def __post_init__(self) -> None:
        _pruefe(_NICHT_LEER, self.wert, "MeldeId")


@dataclass(frozen=True)
class PasswortHash:
    """Gesalzener PBKDF2-SHA256-Hash, gespeichert als ``pbkdf2_sha256$iterationen$salt$hash``."""

    wert: str = field(repr=False)

    def __post_init__(self) -> None:
        if not _PASSWORT_HASH.fullmatch(self.wert):
            raise ValueError("Der Passwort-Hash hat ein ungültiges Format")

    @classmethod
    def aus_klartext(cls, klartext: str) -> Self:
        if not klartext:
            raise ValueError("Das Passwort darf nicht leer sein")
        salt = secrets.token_bytes(16)
        hash_wert = _pbkdf2(klartext, salt, _PBKDF2_ITERATIONEN)
        return cls(f"pbkdf2_sha256${_PBKDF2_ITERATIONEN}${salt.hex()}${hash_wert.hex()}")

    def passt_zu(self, klartext: str) -> bool:
        _, iterationen, salt, erwartet = self.wert.split("$")
        berechnet = _pbkdf2(klartext, bytes.fromhex(salt), int(iterationen))
        return hmac.compare_digest(berechnet, bytes.fromhex(erwartet))


@dataclass(frozen=True)
class Meldeeintrag:
    """Eintrag des externen Melderegisters, kommt nur über die ACL ``Melderegister`` herein."""

    melde_id: MeldeId
    name: str
    adresse: Adresse


def _pbkdf2(klartext: str, salt: bytes, iterationen: int) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", klartext.encode(), salt, iterationen)


class EinladungscodeId(EntitaetsId):
    """ID eines Einladungscodes. Bleibt in ``identity`` (Übung 4, A8)."""


class WaehlerverzeichnisId(EntitaetsId):
    """ID eines Wählerverzeichnisses. Bleibt in ``identity`` (Übung 4, A8)."""


class Rolle(Enum):
    BUERGER = auto()
    ADMIN = auto()
