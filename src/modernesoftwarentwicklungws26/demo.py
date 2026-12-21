"""Startet eine Beispielabstimmung im Terminal. Alle Daten liegen nur im Arbeitsspeicher.

Verdrahtung und Menü sind getrennt, damit keine Funktion alles auf einmal macht (Übung 5, M1).
"""

import secrets
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from modernesoftwarentwicklungws26.abstimmung.application.abstimmung_service import (
    AbstimmungService,
)
from modernesoftwarentwicklungws26.abstimmung.application.abstimmungs_info_adapter import (
    AbstimmungsInfoAdapter,
)
from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import Abstimmung
from modernesoftwarentwicklungws26.abstimmung.domain.repository.abstimmung_repository import (
    AbstimmungRepository,
)
from modernesoftwarentwicklungws26.abstimmung.infrastructure.in_memory_abstimmung_repository import (  # noqa: E501
    InMemoryAbstimmungRepository,
)
from modernesoftwarentwicklungws26.auswertung.application.auswertungs_service import (
    AuswertungsService,
)
from modernesoftwarentwicklungws26.auswertung.domain.repository.ergebnis_repository import (
    ErgebnisRepository,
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
from modernesoftwarentwicklungws26.identity.domain.repository.einladungscode_repository import (
    EinladungscodeRepository,
)
from modernesoftwarentwicklungws26.identity.domain.repository.melderegister import Melderegister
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
from modernesoftwarentwicklungws26.shared.ids import OptionId, PersonId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    StimmabgabeService,
)
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.waehler_token_service import (
    WaehlerTokenService,
)
from modernesoftwarentwicklungws26.stimmabgabe.infrastructure.in_memory_stimmzettel_repository import (  # noqa: E501
    InMemoryStimmzettelRepository,
)

_MENUE = (
    "\n1: Registrieren  2: Anmelden  3: Verifizieren  4: Abstimmung anzeigen\n"
    "5: Stimme abgeben  6: Stimme ändern  7: Abmelden\n"
    "8: Abstimmung beenden und Ergebnis anzeigen  9: Programm beenden"
)


@dataclass(frozen=True)
class Anwendung:
    """Die Services und Repositories, die das Menü aus der Verdrahtung braucht."""

    abstimmungen: AbstimmungRepository
    abstimmung_service: AbstimmungService
    codes: EinladungscodeRepository
    registrierung: RegistrierungsService
    anmeldung: PersonService
    stimmen: StimmabgabeService
    auswertung: AuswertungsService
    ergebnisse: ErgebnisRepository


def verdrahte(melderegister: Melderegister, codes_gueltig_bis: datetime) -> Anwendung:
    """Erzeugt Repositories, Services und Adapter und abonniert die Handler beim Publisher."""
    publisher = InProcessPublisher()

    abstimmungen = InMemoryAbstimmungRepository()
    abstimmung_service = AbstimmungService(abstimmungen, publisher)

    personen = InMemoryPersonRepository()
    codes = InMemoryEinladungscodeRepository()
    verzeichnisse = InMemoryWaehlerverzeichnisRepository()
    verzeichnis_service = WaehlerverzeichnisService(melderegister, verzeichnisse, publisher)
    einladungscode_service = EinladungscodeService(melderegister, verzeichnisse, personen, codes)
    publisher.abonniere(StichtagErreicht, verzeichnis_service.erstelle_verzeichnis)
    publisher.abonniere(
        WaehlerverzeichnisErstellt,
        lambda event: einladungscode_service.generiere_codes_fuer_neue(event, codes_gueltig_bis),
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

    return Anwendung(
        abstimmungen=abstimmungen,
        abstimmung_service=abstimmung_service,
        codes=codes,
        registrierung=RegistrierungsService(personen, codes),
        anmeldung=PersonService(personen),
        stimmen=stimmen,
        auswertung=auswertung,
        ergebnisse=ergebnisse,
    )


class Menue:
    """Das Terminal-Menü zu einer Abstimmung. Es merkt sich, wer gerade angemeldet ist."""

    def __init__(self, app: Anwendung, abstimmung: Abstimmung) -> None:
        self._app = app
        self._abstimmung = abstimmung
        self._person_id: PersonId | None = None
        self._beendet = False
        self._aktionen: dict[str, Callable[[], None]] = {
            "1": self._registrieren,
            "2": self._anmelden,
            "3": self._nur_angemeldet(self._verifizieren),
            "4": self._abstimmung_anzeigen,
            "5": self._nur_angemeldet(self._mit_option(self._stimme_abgeben)),
            "6": self._nur_angemeldet(self._mit_option(self._stimme_aendern)),
            "7": self._abmelden,
            "8": self._beenden_und_auswerten,
            "9": self._beenden,
        }

    @property
    def beendet(self) -> bool:
        return self._beendet

    def waehle(self, auswahl: str) -> None:
        aktion = self._aktionen.get(auswahl)
        if aktion is None:
            print("Bitte eine Zahl von 1 bis 9 eingeben.")
        else:
            aktion()

    def _nur_angemeldet(self, aktion: Callable[[PersonId], None]) -> Callable[[], None]:
        def ausfuehren() -> None:
            if self._person_id is None:
                print("Bitte zuerst anmelden.")
            else:
                aktion(self._person_id)

        return ausfuehren

    def _mit_option(
        self, aktion: Callable[[PersonId, OptionId], None]
    ) -> Callable[[PersonId], None]:
        def ausfuehren(person_id: PersonId) -> None:
            antwort = input("1: Ja, 2: Nein > ").strip()
            if antwort not in ("1", "2"):
                print("Bitte 1 oder 2 eingeben.")
            else:
                aktion(person_id, self._abstimmung.optionen[int(antwort) - 1].id)

        return ausfuehren

    def _registrieren(self) -> None:
        name = input("Name: ")
        email = EmailAdresse(input("E-Mail: "))
        passwort = input("Testpasswort: ")
        adresse = Adresse(input("Straße: "), input("Hausnummer: "), input("PLZ: "), input("Ort: "))
        self._app.registrierung.registriere(name, email, passwort, adresse)
        print("Konto erstellt. Bitte anmelden und anschließend verifizieren.")

    def _anmelden(self) -> None:
        email = EmailAdresse(input("E-Mail: "))
        self._person_id = self._app.anmeldung.melde_an(email, input("Testpasswort: "))
        print("Angemeldet.")

    def _verifizieren(self, person_id: PersonId) -> None:
        code_wert = EinladungscodeWert(input("Einladungscode: ").strip())
        self._app.registrierung.verifiziere(person_id, code_wert, datetime.now(UTC))
        print("Konto verifiziert.")

    def _abstimmung_anzeigen(self) -> None:
        print(self._abstimmung.titel)
        for nummer, option in enumerate(self._abstimmung.optionen, 1):
            print(f"{nummer}: {option.bezeichnung}")

    def _stimme_abgeben(self, person_id: PersonId, option_id: OptionId) -> None:
        jetzt = datetime.now(UTC)
        self._app.stimmen.stimme_abgeben(person_id, self._abstimmung.id, option_id, jetzt)
        print("Deine Stimme wurde gespeichert.")

    def _stimme_aendern(self, person_id: PersonId, option_id: OptionId) -> None:
        jetzt = datetime.now(UTC)
        self._app.stimmen.stimme_aendern(person_id, self._abstimmung.id, option_id, jetzt)
        print("Deine Stimme wurde geändert.")

    def _abmelden(self) -> None:
        self._person_id = None
        print("Abgemeldet.")

    def _beenden_und_auswerten(self) -> None:
        # Springt zur Endzeit, damit das Beispiel nicht einen Tag warten muss.
        self._app.abstimmung_service.pruefe_zeitplan(self._abstimmung.endzeit)
        self._app.auswertung.veroeffentliche(self._abstimmung.id)
        ergebnis = self._app.ergebnisse.finde_nach_abstimmung(self._abstimmung.id)
        # veroeffentliche() wirft ohne Ergebnis, ein None ist hier also unmöglich.
        assert ergebnis is not None
        print(f"Ergebnis (Beteiligung: {ergebnis.beteiligung}):")
        for option_id, bezeichnung in ergebnis.optionen:
            print(f"{bezeichnung}: {ergebnis.stimmenverteilung[option_id]}")
        print("Das Beispiel ist abgeschlossen.")
        self._beendet = True

    def _beenden(self) -> None:
        self._beendet = True


def main() -> None:
    jetzt = datetime.now(UTC)
    stichtag = jetzt - timedelta(days=1)
    start = jetzt - timedelta(minutes=1)
    ende = jetzt + timedelta(days=1)
    melde_id = MeldeId("W-000123")
    melderegister = FakeMelderegister(
        [Meldeeintrag(melde_id, "Beispielperson", Adresse("Rathausstraße", "1", "26789", "Leer"))]
    )
    app = verdrahte(melderegister, codes_gueltig_bis=ende)

    abstimmung_id = app.abstimmung_service.erstelle_abstimmung(
        "Soll ein neuer Park entstehen?", "Beispiel", ["Ja", "Nein"], stichtag, start, ende
    )
    app.abstimmung_service.pruefe_zeitplan(jetzt)
    abstimmung = app.abstimmungen.finde_nach_id(abstimmung_id)
    assert abstimmung is not None
    (einladung,) = app.codes.finde_nach_melde_id(melde_id)

    print("Beispiel: Alle Daten gehen beim Beenden verloren.")
    print(f"Einladungscode aus dem Brief: {einladung.code.wert} (einmal verwendbar)")
    print("Bitte nur ein Testpasswort verwenden, die Eingabe ist sichtbar.")
    menue = Menue(app, abstimmung)
    while not menue.beendet:
        print(_MENUE)
        try:
            menue.waehle(input("> ").strip())
        except ValueError as fehler:
            print(f"Nicht möglich: {fehler}")
        except EOFError:
            print("\nEingabe beendet.")
            break


if __name__ == "__main__":
    main()
