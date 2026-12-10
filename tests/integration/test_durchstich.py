"""Durchstich über alle Contexts mit den echten Adaptern (Übung 4, Aufgabe 1, Schritt 7)."""

from datetime import UTC, datetime, timedelta

import pytest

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
from modernesoftwarentwicklungws26.auswertung.domain.repository.stimmen_abfrage import (
    StimmenAbfrage,
)
from modernesoftwarentwicklungws26.auswertung.infrastructure.in_memory_ergebnis_repository import (
    InMemoryErgebnisRepository,
)
from modernesoftwarentwicklungws26.identity.application.einladungscode_service import (
    EinladungscodeService,
)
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
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, OptionId, PersonId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    StimmabgabeService,
)
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.waehler_token_service import (
    WaehlerTokenService,
)
from modernesoftwarentwicklungws26.stimmabgabe.infrastructure.in_memory_stimmzettel_repository import (  # noqa: E501
    InMemoryStimmzettelRepository,
)

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
START = datetime(2026, 12, 15, 8, 0, tzinfo=UTC)
ENDE = datetime(2026, 12, 22, 18, 0, tzinfo=UTC)
NAECHSTES_JAHR = timedelta(days=365)
ANNA = Meldeeintrag(MeldeId("W-000123"), "Anna", Adresse("Musterstraße", "12", "26789", "Leer"))
BEN = Meldeeintrag(MeldeId("W-000124"), "Ben", Adresse("Parkweg", "3", "26789", "Leer"))
CEM = Meldeeintrag(MeldeId("W-000125"), "Cem", Adresse("Hafenstraße", "8", "26789", "Leer"))


class System:
    """Verdrahtet alle Contexts über den ``InProcessPublisher``."""

    def __init__(self) -> None:
        publisher = InProcessPublisher()
        self.melderegister = FakeMelderegister([ANNA, BEN])
        self.abstimmungen = InMemoryAbstimmungRepository()
        self.abstimmung_service = AbstimmungService(self.abstimmungen, publisher)
        self.personen = InMemoryPersonRepository()
        self.codes = InMemoryEinladungscodeRepository()
        verzeichnisse = InMemoryWaehlerverzeichnisRepository()
        self.registrierung = RegistrierungsService(self.personen, self.codes)
        verzeichnis_service = WaehlerverzeichnisService(
            self.melderegister, verzeichnisse, publisher
        )
        einladungscodes = EinladungscodeService(
            self.melderegister, verzeichnisse, self.personen, self.codes
        )
        self.stimmabgabe = StimmabgabeService(
            InMemoryStimmzettelRepository(),
            WaehlerTokenService(b"k" * 32),
            WahlberechtigungAdapter(self.personen, verzeichnisse),
            AbstimmungsInfoAdapter(self.abstimmungen),
        )
        stimmen: StimmenAbfrage = self.stimmabgabe
        self.ergebnisse = InMemoryErgebnisRepository()
        self.auswertung = AuswertungsService(stimmen, self.ergebnisse)
        publisher.abonniere(StichtagErreicht, verzeichnis_service.erstelle_verzeichnis)
        publisher.abonniere(
            WaehlerverzeichnisErstellt,
            lambda event: einladungscodes.generiere_codes_fuer_neue(
                event, event.zeitpunkt + timedelta(days=30)
            ),
        )
        publisher.abonniere(AbstimmungBeendet, self.auswertung.werte_aus)

    def neue_abstimmung(self, verschiebung: timedelta = timedelta(0)) -> AbstimmungId:
        return self.abstimmung_service.erstelle_abstimmung(
            "Soll ein neuer Park entstehen?",
            "",
            ["Ja", "Nein"],
            STICHTAG + verschiebung,
            START + verschiebung,
            ENDE + verschiebung,
        )

    def optionen(self, abstimmung_id: AbstimmungId) -> tuple[OptionId, OptionId]:
        abstimmung = self.abstimmungen.finde_nach_id(abstimmung_id)
        assert abstimmung is not None
        ja, nein = abstimmung.optionen
        return ja.id, nein.id

    def offene_codes(self, eintrag: Meldeeintrag) -> list[EinladungscodeWert]:
        return [
            c.code for c in self.codes.finde_nach_melde_id(eintrag.melde_id) if not c.eingeloest
        ]

    def registriere_und_verifiziere(self, eintrag: Meldeeintrag, jetzt: datetime) -> PersonId:
        email = EmailAdresse(f"{eintrag.name.lower()}@beispiel.de")
        person_id = self.registrierung.registriere(
            eintrag.name, email, "geheim123", eintrag.adresse
        )
        (code,) = self.offene_codes(eintrag)
        self.registrierung.verifiziere(person_id, code, jetzt)
        return person_id


@pytest.fixture
def system() -> System:
    return System()


def test_vom_stichtag_bis_zum_veroeffentlichten_ergebnis(system: System) -> None:
    abstimmung_id = system.neue_abstimmung()
    system.abstimmung_service.pruefe_zeitplan(STICHTAG)
    assert len(system.offene_codes(ANNA)) == 1
    assert len(system.offene_codes(BEN)) == 1

    anna = system.registriere_und_verifiziere(ANNA, STICHTAG + timedelta(days=2))
    system.abstimmung_service.pruefe_zeitplan(START)
    ja, nein = system.optionen(abstimmung_id)
    system.stimmabgabe.stimme_abgeben(anna, abstimmung_id, nein, START)
    system.stimmabgabe.stimme_aendern(anna, abstimmung_id, ja, START + timedelta(hours=1))
    with pytest.raises(ValueError, match="bereits abgestimmt"):
        system.stimmabgabe.stimme_abgeben(anna, abstimmung_id, ja, START + timedelta(hours=2))

    system.abstimmung_service.pruefe_zeitplan(ENDE)
    system.auswertung.veroeffentliche(abstimmung_id)
    ergebnis = system.ergebnisse.finde_nach_abstimmung(abstimmung_id)
    assert ergebnis is not None
    assert ergebnis.stimmenverteilung == {ja: 1, nein: 0}
    assert ergebnis.beteiligung == 1
    assert ergebnis.veroeffentlicht is True


def test_nach_dem_wegzug_abgelehnt_ohne_aenderung_am_konto(system: System) -> None:
    erste = system.neue_abstimmung()
    system.abstimmung_service.pruefe_zeitplan(STICHTAG)
    anna = system.registriere_und_verifiziere(ANNA, STICHTAG + timedelta(days=2))

    system.melderegister.eintraege = [BEN, CEM]
    zweite = system.neue_abstimmung(NAECHSTES_JAHR)
    system.abstimmung_service.pruefe_zeitplan(STICHTAG + NAECHSTES_JAHR)
    assert len(system.offene_codes(CEM)) == 1
    erster_code_von_ben, neuer_code_von_ben = system.codes.finde_nach_melde_id(BEN.melde_id)
    assert erster_code_von_ben.ist_abgelaufen(STICHTAG + NAECHSTES_JAHR) is True
    assert neuer_code_von_ben.ist_abgelaufen(STICHTAG + NAECHSTES_JAHR) is False

    system.abstimmung_service.pruefe_zeitplan(START + NAECHSTES_JAHR)
    ja, _ = system.optionen(zweite)
    with pytest.raises(ValueError, match="nicht abstimmen"):
        system.stimmabgabe.stimme_abgeben(anna, zweite, ja, START + NAECHSTES_JAHR)
    person = system.personen.finde_nach_id(anna)
    assert person is not None
    assert (person.darf_abstimmen(), person.melde_id) == (True, ANNA.melde_id)
    assert system.offene_codes(ANNA) == []
    assert system.stimmabgabe.hat_teilgenommen(anna, erste) is False


def test_zeitpunkt_ohne_zeitzone_wird_ueber_den_echten_adapter_abgelehnt(system: System) -> None:
    abstimmung_id = system.neue_abstimmung()
    system.abstimmung_service.pruefe_zeitplan(STICHTAG)
    anna = system.registriere_und_verifiziere(ANNA, STICHTAG + timedelta(days=2))
    system.abstimmung_service.pruefe_zeitplan(START)
    ja, _ = system.optionen(abstimmung_id)
    with pytest.raises(ValueError, match="Zeitzone"):
        system.stimmabgabe.stimme_abgeben(anna, abstimmung_id, ja, START.replace(tzinfo=None))
