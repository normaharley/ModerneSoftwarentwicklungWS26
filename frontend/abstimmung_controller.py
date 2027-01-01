from datetime import UTC, datetime

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import (
    Abstimmung,
    Abstimmungsstatus,
)
from modernesoftwarentwicklungws26.auswertung.domain.model.ergebnis import Ergebnis
from modernesoftwarentwicklungws26.demo import Anwendung
from modernesoftwarentwicklungws26.shared.ids import (
    AbstimmungId,
    OptionId,
    PersonId,
)


def stimme_abgeben(
    app: Anwendung,
    person_id: PersonId,
    abstimmung_id: AbstimmungId,
    option_id: OptionId,
) -> None:
    """Gibt eine Stimme für die ausgewählte Option ab."""

    app.stimmen.stimme_abgeben(
        person_id,
        abstimmung_id,
        option_id,
        datetime.now(UTC),
    )


def stimme_aendern(
    app: Anwendung,
    person_id: PersonId,
    abstimmung_id: AbstimmungId,
    option_id: OptionId,
) -> None:
    """Ändert die abgegebene Stimme auf die ausgewählte Option."""

    app.stimmen.stimme_aendern(
        person_id,
        abstimmung_id,
        option_id,
        datetime.now(UTC),
    )


def hat_teilgenommen(
    app: Anwendung,
    person_id: PersonId,
    abstimmung_id: AbstimmungId,
) -> bool:
    """Überprüft, ob die Person bereits abgestimmt hat."""

    return app.stimmen.hat_teilgenommen(person_id, abstimmung_id)


def abstimmung_abrufen(
    app: Anwendung,
    abstimmung_id: AbstimmungId,
) -> Abstimmung | None:
    """Ruft eine Abstimmung anhand ihrer ID ab."""

    return app.abstimmungen.finde_nach_id(abstimmung_id)


def ergebnis_abrufen(
    app: Anwendung,
    abstimmung_id: AbstimmungId,
) -> Ergebnis | None:
    """Ruft ein veröffentlichtes Abstimmungsergebnis ab."""

    abstimmung = abstimmung_abrufen(app, abstimmung_id)

    if abstimmung is None:
        return None

    if abstimmung.status != Abstimmungsstatus.BEENDET:
        return None

    ergebnis = app.ergebnisse.finde_nach_abstimmung(abstimmung_id)

    if ergebnis is None or not ergebnis.veroeffentlicht:
        return None

    return ergebnis
