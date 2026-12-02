"""startet eine lokale beispielabstimmung im terminal."""

import secrets
from datetime import UTC, datetime, timedelta

from modernesoftwarentwicklungws26.abstimmung.application.abschluss import abstimmung_beenden
from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info import AbstimmungsInfo
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsoption,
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
from modernesoftwarentwicklungws26.identity.application.registrierung import (
    Einladung,
    Registrierung,
)
from modernesoftwarentwicklungws26.identity.application.wahlberechtigung import Wahlberechtigung
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    EinladungscodeWert,
    EmailAdresse,
    MeldeId,
)
from modernesoftwarentwicklungws26.identity.domain.model.wahlberechtigung import (
    Waehlerverzeichnis,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory import (
    InMemoryVerzeichnisse,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId, PersonId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    StimmabgabeService,
)
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.waehler_token_service import (
    WaehlerTokenService,
)
from modernesoftwarentwicklungws26.stimmabgabe.infrastructure import (
    in_memory_stimmzettel_repository,
)


def main() -> None:
    """erstellt eine beispielabstimmung und nimmt eingaben über das terminal entgegen."""
    jetzt = datetime.now(UTC)
    start = jetzt - timedelta(minutes=1)
    ende = jetzt + timedelta(days=1)
    optionen = (Abstimmungsoption(OptionId.neu(), "ja"), Abstimmungsoption(OptionId.neu(), "nein"))
    abstimmung = Abstimmung(
        AbstimmungId.neu(),
        "soll ein neuer park entstehen?",
        "beispiel",
        start - timedelta(days=1),
        start,
        ende,
        optionen,
    )
    abstimmungen = InMemoryAbstimmungRepository()
    abstimmungen.speichern(abstimmung)
    abstimmung.starten(jetzt)
    personen, verzeichnisse = Registrierung(), InMemoryVerzeichnisse()
    melde_id = MeldeId("beispielperson")
    code = EinladungscodeWert.neu()
    personen.einladung_hinterlegen(Einladung(code, melde_id, ende))
    person_id: PersonId | None = None
    verzeichnisse.speichern(
        Waehlerverzeichnis(abstimmung.id, abstimmung.stichtag, jetzt, frozenset({melde_id}))
    )
    stimmen = StimmabgabeService(
        in_memory_stimmzettel_repository.InMemoryStimmzettelRepository(),
        WaehlerTokenService(secrets.token_bytes(32)),
        Wahlberechtigung(personen, verzeichnisse),
        AbstimmungsInfo(abstimmungen),
    )
    ergebnisse = InMemoryErgebnisRepository()
    auswertung = AuswertungsService(stimmen, ergebnisse)
    freigabe = ErgebnisVeroeffentlichung(ergebnisse)
    print("beispiel: alle daten gehen beim beenden verloren.")
    print(f"test-einladungscode: {code.wert} (einmal verwendbar)")
    print("bitte nur ein testpasswort verwenden; die eingabe ist sichtbar.")
    while True:
        print("\n1: registrieren  2: anmelden  3: verifizieren  4: abstimmung anzeigen")
        print("5: stimme abgeben  6: stimme ändern  7: abmelden")
        print("8: abstimmung beenden und ergebnis anzeigen  9: programm beenden")
        try:
            auswahl = input("> ").strip()
            if auswahl == "1":
                name = input("name: ")
                email = EmailAdresse(input("e-mail: "))
                passwort = input("testpasswort: ")
                personen.registrieren(name, email, passwort)
                print("konto erstellt. bitte anmelden und anschließend verifizieren.")
            elif auswahl == "2":
                email = EmailAdresse(input("e-mail: "))
                passwort = input("testpasswort: ")
                person_id = personen.anmelden(email, passwort)
                print("angemeldet." if person_id else "anmeldung fehlgeschlagen.")
            elif auswahl == "3":
                if person_id is None:
                    print("bitte zuerst anmelden.")
                    continue
                eingegebener_code = EinladungscodeWert(input("einladungscode: ").strip())
                personen.verifizieren(person_id, eingegebener_code, datetime.now(UTC))
                print("konto verifiziert.")
            elif auswahl == "4":
                print(abstimmung.titel)
                for nummer, option in enumerate(optionen, 1):
                    print(f"{nummer}: {option.bezeichnung}")
            elif auswahl in ("5", "6"):
                if person_id is None:
                    print("bitte zuerst anmelden.")
                    continue
                antwort = input("1: ja, 2: nein > ").strip()
                if antwort not in ("1", "2"):
                    print("bitte 1 oder 2 eingeben.")
                    continue
                option_id = optionen[int(antwort) - 1].id
                if auswahl == "5":
                    stimmen.stimme_abgeben(person_id, abstimmung.id, option_id, datetime.now(UTC))
                    print("deine stimme wurde gespeichert.")
                else:
                    stimmen.stimme_aendern(person_id, abstimmung.id, option_id, datetime.now(UTC))
                    print("deine stimme wurde geändert.")
            elif auswahl == "7":
                person_id = None
                print("abgemeldet.")
            elif auswahl == "8":
                # für die vorführung wird der zeitpunkt des abstimmungsendes simuliert.
                event = abstimmung_beenden(abstimmungen, abstimmung.id, ende)
                auswertung.werte_aus(event, ende)
                freigabe.veroeffentlichen(abstimmung.id)
                ergebnis = freigabe.anzeigen(abstimmung.id)
                if ergebnis is not None:
                    print("ergebnis:")
                    for _, name, anzahl in ergebnis.stimmen:
                        print(f"{name}: {anzahl}")
                print("das beispiel ist abgeschlossen.")
                break
            elif auswahl == "9":
                break
            else:
                print("bitte eine zahl von 1 bis 9 eingeben.")
        except ValueError as fehler:
            print(f"nicht möglich: {fehler}")
        except EOFError:
            print("\neingabe beendet.")
            break


if __name__ == "__main__":
    main()
