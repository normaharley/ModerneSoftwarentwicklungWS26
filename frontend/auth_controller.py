from modernesoftwarentwicklungws26.identity.domain.model.value_objects import EmailAdresse
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import Adresse, EinladungscodeWert
from datetime import UTC, datetime
def anmelden(app, email: str, passwort: str):
    email_adresse = EmailAdresse(email.strip())
    person_id = app.anmeldung.melde_an(email_adresse, passwort)

    return person_id

def registrieren(
    app,
    name: str,
    email: str,
    passwort: str,
    strasse: str,
    hausnummer: str,
    plz: str,
    ort: str,
): 
    email_adresse = EmailAdresse(email.strip())
    adresse = Adresse(
        strasse.strip(),
        hausnummer.strip(),
        plz.strip(),
        ort.strip(),
    )

    person_id = app.registrierung.registriere(
        name.strip(), email_adresse, passwort, adresse
    )

    return person_id

def verifizieren(app, person_id, code: str) -> None:
    einladungscode = EinladungscodeWert(code.strip())

    app.registrierung.verifiziere(
        person_id, einladungscode, datetime.now(UTC)
    )