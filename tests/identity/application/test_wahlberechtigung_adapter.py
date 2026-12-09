"""TDD-Tests für den ``WahlberechtigungAdapter`` (ACL zur Stimmabgabe, Übung 3, Kap. 5 und 6)."""

from datetime import UTC, datetime

import pytest

from modernesoftwarentwicklungws26.identity.application.wahlberechtigung_adapter import (
    WahlberechtigungAdapter,
)
from modernesoftwarentwicklungws26.identity.domain.model.person import Person
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EmailAdresse,
    MeldeId,
    PasswortHash,
    Rolle,
)
from modernesoftwarentwicklungws26.identity.domain.model.waehlerverzeichnis import (
    Waehlerverzeichnis,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_person_repository import (
    InMemoryPersonRepository,
)
from modernesoftwarentwicklungws26.identity.infrastructure.in_memory_waehlerverzeichnis_repository import (  # noqa: E501
    InMemoryWaehlerverzeichnisRepository,
)
from modernesoftwarentwicklungws26.shared.ids import AbstimmungId, PersonId
from modernesoftwarentwicklungws26.stimmabgabe.domain.service.stimmabgabe_service import (
    WahlberechtigungPruefer,
)

STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)
MELDE_ID = MeldeId("W-000123")
HASH = PasswortHash.aus_klartext("geheim123")


class Umgebung:
    def __init__(self) -> None:
        self.personen = InMemoryPersonRepository()
        self.verzeichnisse = InMemoryWaehlerverzeichnisRepository()
        self.pruefer: WahlberechtigungPruefer = WahlberechtigungAdapter(
            self.personen, self.verzeichnisse
        )

    def buerger(self, verifiziert: bool = True) -> Person:
        person = Person(
            PersonId.neu(),
            "Anna",
            EmailAdresse("anna@beispiel.de"),
            HASH,
            Adresse("Musterstraße", "12", "10115", "Berlin"),
            Rolle.BUERGER,
        )
        if verifiziert:
            person.verifizieren(MELDE_ID, STICHTAG)
        self.personen.speichern(person)
        return person

    def abstimmung_mit(self, *melde_ids: MeldeId) -> AbstimmungId:
        abstimmung_id = AbstimmungId.neu()
        self.verzeichnisse.speichern(
            Waehlerverzeichnis.erstellen(abstimmung_id, STICHTAG, melde_ids, STICHTAG)
        )
        return abstimmung_id


@pytest.fixture
def umgebung() -> Umgebung:
    return Umgebung()


def test_verifizierter_buerger_im_verzeichnis_darf_abstimmen(umgebung: Umgebung) -> None:
    anna = umgebung.buerger()
    assert umgebung.pruefer.darf_abstimmen(anna.id, umgebung.abstimmung_mit(MELDE_ID)) is True


def test_nicht_verifizierte_person_darf_nicht_abstimmen(umgebung: Umgebung) -> None:
    anna = umgebung.buerger(verifiziert=False)
    assert umgebung.pruefer.darf_abstimmen(anna.id, umgebung.abstimmung_mit(MELDE_ID)) is False


def test_admin_darf_nie_abstimmen(umgebung: Umgebung) -> None:
    admin = Person.als_admin_anlegen("Admin", EmailAdresse("admin@evote.de"), "geheim123")
    umgebung.personen.speichern(admin)
    assert umgebung.pruefer.darf_abstimmen(admin.id, umgebung.abstimmung_mit(MELDE_ID)) is False


def test_unbekannte_person_darf_nicht_abstimmen(umgebung: Umgebung) -> None:
    abstimmung_id = umgebung.abstimmung_mit(MELDE_ID)
    assert umgebung.pruefer.darf_abstimmen(PersonId.neu(), abstimmung_id) is False


def test_ohne_waehlerverzeichnis_darf_niemand_abstimmen(umgebung: Umgebung) -> None:
    anna = umgebung.buerger()
    assert umgebung.pruefer.darf_abstimmen(anna.id, AbstimmungId.neu()) is False


def test_nach_einem_umzug_entscheidet_das_verzeichnis_der_naechsten_abstimmung(
    umgebung: Umgebung,
) -> None:
    anna = umgebung.buerger()
    vor_dem_umzug = umgebung.abstimmung_mit(MELDE_ID)
    nach_dem_umzug = umgebung.abstimmung_mit(MeldeId("W-000999"))
    assert umgebung.pruefer.darf_abstimmen(anna.id, vor_dem_umzug) is True
    assert umgebung.pruefer.darf_abstimmen(anna.id, nach_dem_umzug) is False
    assert anna.darf_abstimmen() is True
