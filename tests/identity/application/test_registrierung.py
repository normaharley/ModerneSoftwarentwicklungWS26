"""prüft registrierung, anmeldung und einmalige verifizierung."""

from datetime import UTC, datetime, timedelta

import pytest

from modernesoftwarentwicklungws26.identity.application.registrierung import (
    Einladung,
    Registrierung,
)
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    EinladungscodeWert,
    EmailAdresse,
    MeldeId,
)


def test_registrierung_und_verifizierung() -> None:
    """ein konto wird erst nach dem einlösen eines gültigen codes wahlberechtigt."""
    service = Registrierung()
    email = EmailAdresse("test@example.org")
    person = service.registrieren("test", email, "geheim")
    assert service.anmelden(email, "falsch") is None
    assert service.anmelden(email, "geheim") == person
    assert not service.finde_nach_id(person).darf_abstimmen()  # type: ignore[union-attr]
    with pytest.raises(ValueError):
        service.registrieren("andere", email, "geheim")
    jetzt = datetime(2026, 1, 1, tzinfo=UTC)
    code = EinladungscodeWert.neu()
    service.einladung_hinterlegen(Einladung(code, MeldeId("123"), jetzt + timedelta(days=1)))
    service.verifizieren(person, code, jetzt)
    assert service.finde_nach_id(person).darf_abstimmen()  # type: ignore[union-attr]
    with pytest.raises(ValueError):
        service.verifizieren(person, code, jetzt)


def test_abgelaufener_code() -> None:
    """ein code ist ab seinem ablaufzeitpunkt nicht mehr gültig."""
    service = Registrierung()
    person = service.registrieren("test", EmailAdresse("test@example.org"), "geheim")
    jetzt = datetime(2026, 1, 1, tzinfo=UTC)
    code = EinladungscodeWert.neu()
    service.einladung_hinterlegen(Einladung(code, MeldeId("123"), jetzt))
    with pytest.raises(ValueError):
        service.verifizieren(person, code, jetzt)
