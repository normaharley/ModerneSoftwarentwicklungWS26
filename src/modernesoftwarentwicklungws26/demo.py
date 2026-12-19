"""Startet eine Beispielabstimmung im Terminal. Alle Daten liegen nur im Arbeitsspeicher."""

import secrets
from datetime import UTC, datetime, timedelta

from modernesoftwarentwicklungws26.abstimmung.application.abstimmung_service import (
    AbstimmungService,
)
from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info_adapter import (
    AbstimmungsInfoAdapter,
)
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory_abstimmung_repository import (  # noqa: E501
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.auswertung.application.auswertungs_service import (
    AuswertungsService,
)
from modernesoftwarentwicklungws26.auswertung.infrastructure.in_memory_ergebnis_repository import (
    InMemoryErgebnisRepository,
)
from modernesoftwarentwicklungws26.identity.application.einladungscode_service import (
    EinladungscodeService,
)
from modernesoftwarentwicklungws26.identity.application.person_service import PersonService
from modernesoftwarentwicklungws26.identity.application.waehlerverzeichnis_service import (
    WaehlerverzeichnisService,
)
from modernesoftwarentwicklungws26.identity.application.wahlberechtigung_adapter import (
    WahlberechtigungAdapter,
)
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EinladungscodeWert,
    EmailAdresse,
    Meldeeintrag,
    MeldeId,
)
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    WaehlerverzeichnisErstellt,
)
from modernesoftwarentwicklungws26.identity.domain.service.registrierungs_service import (
    RegistrierungsService,
)
from modernesoftwarentwicklungws26.identity.infrastructure.fake_melderegister import (
    FakeMelderegister,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_einladungscode_repository import (  # noqa: E501
    InMemoryEinladungscodeRepository,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_person_repository import (
    InMemoryPersonRepository,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_waehlerverzeichnis_repository import (  # noqa: E501
    InMemoryWaehlerverzeichnisRepository,
)
from modernesoftwarentwicklungws26.shared.events import (
    AbstimmungBeendet,
    InProcessPublisher,
    StichtagErreicht,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    StimmabgabeService,
)
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.waehler_token_service import (
    WaehlerTokenService,
)
from modernesoftwarentwicklungws26.stimmabgabe.infrastructure.in_memory_stimmzettel_repository import (  # noqa: E501
    InMemoryStimmzettelRepository,
)


def main() -> None:
    jetzt = datetime.now(UTC)
    stichtag = jetzt - timedelta(days=1)
    start = jetzt - timedelta(minutes=1)
    ende = jetzt + timedelta(days=1)
    publisher = InProcessPublisher()

    abstimmungen = InMemoryAbstimmungRepository()
    abstimmung_service = AbstimmungService(abstimmungen, publisher)

    melde_id = MeldeId("W-000123")
    melderegister = FakeMelderegister(
        [Meldeeintrag(melde_id, "Beispielperson", Adresse("Rathausstraße", "1", "26789", "Leer"))]
    )
    personen = InMemoryPersonRepository()
    codes = InMemoryEinladungscodeRepository()
    verzeichnisse = InMemoryWaehlerverzeichnisRepository()
    registrierung = RegistrierungsService(personen, codes)
    anmeldung = PersonService(personen)
    verzeichnis_service = WaehlerverzeichnisService(melderegister, verzeichnisse, publisher)
    einladungscode_service = EinladungscodeService(melderegister, verzeichnisse, personen, codes)
    publisher.abonniere(StichtagErreicht, verzeichnis_service.erstelle_verzeichnis)
    publisher.abonniere(
        WaehlerverzeichnisErstellt,
        lambda event: einladungscode_service.generiere_codes_fuer_neue(event, ende),
    )

    stimmen = StimmabgabeService(
        InMemoryStimmzettelRepository(),
        WaehlerTokenService(secrets.token_bytes(32)),
        WahlberechtigungAdapter(personen, verzeichnisse),
        AbstimmungsInfoAdapter(abstimmungen),
    )
    ergebnisse = InMemoryErgebnisRepository()
    auswertung = AuswertungsService(stimmen, ergebnisse)
    publisher.abonniere(AbstimmungBeendet, auswertung.werte_aus)

    abstimmung_id = abstimmung_service.erstelle_abstimmung(
        "Soll ein neuer Park entstehen?", "Beispiel", ["Ja", "Nein"], stichtag, start, ende
    )
    abstimmung_service.pruefe_zeitplan(jetzt)
    abstimmung = abstimmungen.finde_nach_id(abstimmung_id)
    assert abstimmung is not None
    (einladung,) = codes.finde_nach_melde_id(melde_id)

    print("Beispiel: Alle Daten gehen beim Beenden verloren.")
    print(f"Einladungscode aus dem Brief: {einladung.code.wert} (einmal verwendbar)")
    print("Bitte nur ein Testpasswort verwenden, die Eingabe ist sichtbar.")
    person_id: PersonId | None = None
    while True:
        print("\n1: Registrieren  2: Anmelden  3: Verifizieren  4: Abstimmung anzeigen")
        print("5: Stimme abgeben  6: Stimme ändern  7: Abmelden")
        print("8: Abstimmung beenden und Ergebnis anzeigen  9: Programm beenden")
        try:
            auswahl = input("> ").strip()
            if auswahl == "1":
                name = input("Name: ")
                email = EmailAdresse(input("E-Mail: "))
                passwort = input("Testpasswort: ")
                adresse = Adresse(
                    input("Straße: "), input("Hausnummer: "), input("PLZ: "), input("Ort: ")
                )
                registrierung.registriere(name, email, passwort, adresse)
                print("Konto erstellt. Bitte anmelden und anschließend verifizieren.")
            elif auswahl == "2":
                email = EmailAdresse(input("E-Mail: "))
                person_id = anmeldung.melde_an(email, input("Testpasswort: "))
                print("Angemeldet.")
            elif auswahl == "3":
                if person_id is None:
                    print("Bitte zuerst anmelden.")
                    continue
                code_wert = EinladungscodeWert(input("Einladungscode: ").strip())
                registrierung.verifiziere(person_id, code_wert, datetime.now(UTC))
                print("Konto verifiziert.")
            elif auswahl == "4":
                print(abstimmung.titel)
                for nummer, option in enumerate(abstimmung.optionen, 1):
                    print(f"{nummer}: {option.bezeichnung}")
            elif auswahl in ("5", "6"):
                if person_id is None:
                    print("Bitte zuerst anmelden.")
                    continue
                antwort = input("1: Ja, 2: Nein > ").strip()
                if antwort not in ("1", "2"):
                    print("Bitte 1 oder 2 eingeben.")
                    continue
                option_id = abstimmung.optionen[int(antwort) - 1].id
                if auswahl == "5":
                    stimmen.stimme_abgeben(person_id, abstimmung_id, option_id, datetime.now(UTC))
                    print("Deine Stimme wurde gespeichert.")
                else:
                    stimmen.stimme_aendern(person_id, abstimmung_id, option_id, datetime.now(UTC))
                    print("Deine Stimme wurde geändert.")
            elif auswahl == "7":
                person_id = None
                print("Abgemeldet.")
            elif auswahl == "8":
                abstimmung_service.pruefe_zeitplan(ende)
                auswertung.veroeffentliche(abstimmung_id)
                ergebnis = ergebnisse.finde_nach_abstimmung(abstimmung_id)
                # veroeffentliche() wirft ohne Ergebnis, ein None ist hier also unmöglich.
                assert ergebnis is not None
                print(f"Ergebnis (Beteiligung: {ergebnis.beteiligung}):")
                for option_id, bezeichnung in ergebnis.optionen:
                    print(f"{bezeichnung}: {ergebnis.stimmenverteilung[option_id]}")
                print("Das Beispiel ist abgeschlossen.")
                break
            elif auswahl == "9":
                break
            else:
                print("Bitte eine Zahl von 1 bis 9 eingeben.")
        except ValueError as fehler:
            print(f"Nicht möglich: {fehler}")
        except EOFError:
            print("\nEingabe beendet.")
            break


if __name__ == "__main__":
    main()
