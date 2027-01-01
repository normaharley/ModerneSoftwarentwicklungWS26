from datetime import UTC, datetime

from modernesoftwarentwicklungws26.demo import Anwendung
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EinladungscodeWert,
    EmailAdresse,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId


def anmelden(
    app: Anwendung,
    email: str,
    passwort: str,
) -> PersonId:
    """Meldet eine Person mit E-Mail-Adresse und Passwort an."""

    email_adresse = EmailAdresse(email.strip())
    person_id = app.anmeldung.melde_an(email_adresse, passwort)

    return person_id


def registrieren(
    app: Anwendung,
    name: str,
    email: str,
    passwort: str,
    strasse: str,
    hausnummer: str,
    plz: str,
    ort: str,
) -> PersonId:
    """Registriert eine neue Person mit ihren persönlichen Angaben."""

    email_adresse = EmailAdresse(email.strip())

    adresse = Adresse(
        strasse.strip(),
        hausnummer.strip(),
        plz.strip(),
        ort.strip(),
    )

    person_id = app.registrierung.registriere(
        name.strip(),
        email_adresse,
        passwort,
        adresse,
    )

    return person_id


def verifizieren(
    app: Anwendung,
    person_id: PersonId,
    code: str,
) -> None:
    """Verifiziert eine Person anhand ihres Einladungscodes."""

    einladungscode = EinladungscodeWert(code.strip())

    app.registrierung.verifiziere(
        person_id,
        einladungscode,
        datetime.now(UTC),
    )
