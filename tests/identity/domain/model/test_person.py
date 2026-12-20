"""TDD-Tests für den Aggregate ``Person`` (Übung 3, Kap. 6: „Erster Test“)."""

from datetime import UTC, datetime

import pytest

from modernesoftwarentwicklungws26.identity.domain.model.person import Person, PersonVerifiziert
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    EmailAdresse,
    MeldeId,
    PasswortHash,
    Rolle,
)
from modernesoftwarentwicklungws26.shared.ids import PersonId

JETZT = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
HASH = PasswortHash.aus_klartext("geheim123")


class TestPerson:
    adresse = Adresse("Musterstraße", "12", "10115", "Berlin")
    email = EmailAdresse("anna@beispiel.de")

    def test_registriert_gueltigen_buerger(self) -> None:
        person = Person.registrieren("Anna Beispiel", self.email, "geheim123", self.adresse)
        assert person.darf_abstimmen() is False

    def test_verifizierter_buerger_darf_abstimmen(self) -> None:
        person = Person.registrieren("Anna Beispiel", self.email, "geheim123", self.adresse)
        person.verifizieren(MeldeId("W-000123"), JETZT)
        assert person.darf_abstimmen() is True

    def test_admin_darf_nie_abstimmen(self) -> None:
        admin = Person.als_admin_anlegen("Admin", EmailAdresse("admin@evote.de"), "geheim123")
        assert admin.darf_abstimmen() is False

    def test_admin_kann_nicht_ueber_code_verifiziert_werden(self) -> None:
        admin = Person.als_admin_anlegen("Admin", EmailAdresse("admin@evote.de"), "geheim123")
        with pytest.raises(ValueError, match="Admin"):
            admin.verifizieren(MeldeId("W-000123"), JETZT)

    def test_lehnt_leeren_namen_ab(self) -> None:
        with pytest.raises(ValueError, match="Name"):
            Person.registrieren("  ", self.email, "geheim123", self.adresse)

    def test_lehnt_adresse_ohne_hausnummer_ab(self) -> None:
        with pytest.raises(ValueError, match="hausnummer ist ungültig"):
            Adresse("Musterstraße", "", "10115", "Berlin")


def buergerin() -> Person:
    return Person(
        PersonId.neu(),
        "Anna Beispiel",
        EmailAdresse("anna@beispiel.de"),
        HASH,
        Adresse("Musterstraße", "12", "10115", "Berlin"),
        Rolle.BUERGER,
    )


def test_registrieren_uebernimmt_die_angaben_und_haelt_das_passwort_nur_als_hash() -> None:
    adresse = Adresse("Musterstraße", "12", "10115", "Berlin")
    person = Person.registrieren(
        "Anna Beispiel", EmailAdresse("anna@beispiel.de"), "geheim123", adresse
    )
    assert (person.name, person.email, person.adresse) == (
        "Anna Beispiel",
        EmailAdresse("anna@beispiel.de"),
        adresse,
    )
    assert person.melde_id is None
    assert "geheim123" not in repr(vars(person))
    assert person.passwort_pruefen("geheim123") is True
    assert person.passwort_pruefen("falsch") is False


def test_verifizieren_uebernimmt_die_melde_id_und_erzeugt_person_verifiziert() -> None:
    person = buergerin()
    person.verifizieren(MeldeId("W-000123"), JETZT)
    assert person.melde_id == MeldeId("W-000123")
    assert person.ereignisse_abholen() == [PersonVerifiziert(JETZT, person.id)]
    assert person.ereignisse_abholen() == []


def test_verifizierte_person_bleibt_bei_ihrem_meldeeintrag() -> None:
    person = buergerin()
    person.verifizieren(MeldeId("W-000123"), JETZT)
    with pytest.raises(ValueError, match="Meldeeintrag"):
        person.verifizieren(MeldeId("W-000124"), JETZT)
    assert person.melde_id == MeldeId("W-000123")


def test_admin_braucht_weder_adresse_noch_einladungscode() -> None:
    admin = Person.als_admin_anlegen("Admin", EmailAdresse("admin@evote.de"), "geheim123")
    assert admin.adresse is None
    assert admin.melde_id is None


def test_admin_anlegen_uebernimmt_name_email_und_passwort() -> None:
    # Gefunden mit Mutationstests (Übung 5): Bisher prüfte kein Test diese Werte.
    admin = Person.als_admin_anlegen("Admin", EmailAdresse("admin@evote.de"), "geheim123")
    assert isinstance(admin.id, PersonId)
    assert (admin.name, admin.email) == ("Admin", EmailAdresse("admin@evote.de"))
    assert admin.passwort_pruefen("geheim123") is True


def test_admin_mit_leerem_namen_wird_abgelehnt() -> None:
    with pytest.raises(ValueError, match="Name"):
        Person.als_admin_anlegen("  ", EmailAdresse("admin@evote.de"), "geheim123")
