# Implementierung

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Begriffe erklärt die [README](README.md#begriffe).

Der Code liegt unter [src/modernesoftwarentwicklungws26/](../../src/modernesoftwarentwicklungws26/), die Tests spiegeln diese Struktur unter [tests/](../../tests/). Auf `main` und `uebung4` ist `src/` identisch, auf `uebung5` gibt es dort nur `main()`.

Wo geprüft wird, gilt: Ein ungültiger Wert ergibt einen `ValueError`, ein falscher Typ einen `TypeError`. Value Objects, IDs und Events lassen sich nach dem Erzeugen nicht mehr ändern.

## shared

Hier liegt nur, was mehrere Contexts brauchen: typsichere IDs und die Basisklasse der Events.

| Klasse | Öffentlich | Was sie sicherstellt |
|---|---|---|
| `EntitaetsId` | `wert`, `neu()` | Der Wert ist eine UUID. IDs verschiedener Typen sind nie gleich, auch bei gleicher UUID. |
| `PersonId` | erbt von `EntitaetsId` | wie oben |
| `AbstimmungId` | erbt von `EntitaetsId` | wie oben |
| `OptionId` | erbt von `EntitaetsId` | wie oben |
| `DomainEvent` | `zeitpunkt` | Kein weiteres Feld. Ein Test verhindert, dass jemand Personenbezug ergänzt. |

Code: [ids.py](../../src/modernesoftwarentwicklungws26/shared/ids.py), [events.py](../../src/modernesoftwarentwicklungws26/shared/events.py). Tests: [test_ids.py](../../tests/shared/test_ids.py), [test_events.py](../../tests/shared/test_events.py).

## identity

Gebaut sind nur die Value Objects. Personen, Einladungscodes als Aggregate und das Wählerverzeichnis [fehlen noch](OffenePunkte.md#was-noch-nicht-gebaut-ist).

| Klasse | Öffentlich | Was sie sicherstellt |
|---|---|---|
| `EmailAdresse` | `wert` | Gültiges Format in ASCII, wird klein geschrieben gespeichert. |
| `Adresse` | `strasse`, `hausnummer`, `plz`, `ort` | Kein Feld ist leer, die PLZ hat genau fünf Ziffern. |
| `EinladungscodeWert` | `wert`, `neu()` | Zwölf Zeichen Crockford-Base32. `neu()` erzeugt einen zufälligen Code. |
| `MeldeId` | `wert` | Nicht leer. Das Format bestimmt das Melderegister. |

Code: [value_objects.py](../../src/modernesoftwarentwicklungws26/identity/domain/model/value_objects.py). Tests: [test_value_objects.py](../../tests/identity/domain/model/test_value_objects.py), darunter auch ungewöhnliche Fälle wie das Kelvin-Zeichen in einer E-Mail-Adresse oder arabische Ziffern in der PLZ.

## stimmabgabe

Das Herzstück. Hier entsteht der Stimmzettel, und hier stehen die Regeln, die eine faire Abstimmung ausmachen. Den Ablauf zeigt [Der Weg einer Stimme](Architektur.md#der-weg-einer-stimme).

| Klasse | Öffentlich | Was sie sicherstellt |
|---|---|---|
| `StimmzettelId` | erbt von `EntitaetsId` | Bleibt im Context, deshalb nicht in `shared`. |
| `Stimme` | `ausgewaehlte_option` | Zeigt auf genau eine `OptionId`. |
| `WaehlerToken` | `wert` | 64 kleine Hex-Zeichen. |
| `StimmeAbgegeben` | `stimmzettel_id`, `abstimmung_id` | Event ohne Person, Token und Option. |
| `Stimmzettel` | `id`, `abstimmung_id`, `waehler_token`, `abgegeben_am`, `stimme`, `geaendert_am`, `abgeben()`, `aendern()`, `ereignisse_abholen()` | Kennt keine `PersonId`. Zeitpunkte brauchen eine Zeitzone, eine Änderung liegt nie vor der Abgabe. |
| `StimmzettelRepository` (`Protocol`) | `speichern()`, `finde_nach_teilnahme()`, `finde_alle_zu_abstimmung()` | Port zum Speichern. |
| `WahlberechtigungPruefer` (`Protocol`) | `darf_abstimmen()` | Port zu `identity`, antwortet nur mit ja oder nein. |
| `AbstimmungsInfo` (`Protocol`) | `ist_offen()`, `option_ids()` | Port zu `abstimmung`. |
| `StimmabgabeService` | `stimme_abgeben()`, `stimme_aendern()`, `hat_teilgenommen()`, `zaehle_stimmen()` | Nur Berechtigte, nur in offenen Abstimmungen, nur gültige Optionen, höchstens eine Stimme. Ändern geht erst nach dem Abgeben. |
| `WaehlerTokenService` | `erzeuge_token()` | Gleiche Person und Abstimmung ergeben immer dasselbe Token. Das Geheimnis hat mindestens 32 Bytes (`MINDESTLAENGE_GEHEIMNIS`) und taucht nicht im `repr` auf. |
| `InMemoryStimmzettelRepository` | `speichern()`, `finde_nach_teilnahme()`, `finde_alle_zu_abstimmung()` | Speichert nur im Arbeitsspeicher. |

Code: [Modell](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/model/), [Repository](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/repository/), [Services](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/), [Infrastruktur](../../src/modernesoftwarentwicklungws26/stimmabgabe/infrastructure/).

Tests: [Value Objects](../../tests/stimmabgabe/domain/model/test_value_objects.py), [Stimmzettel](../../tests/stimmabgabe/domain/model/test_stimmzettel.py), [StimmabgabeService](../../tests/stimmabgabe/domain/service/test_stimmabgabe_service.py), [WaehlerTokenService](../../tests/stimmabgabe/domain/service/test_waehler_token_service.py). Diese vier Tests sollte man kennen:

- `test_gespeicherter_stimmzettel_kennt_die_person_nicht`: das Wahlgeheimnis
- `test_zweite_stimme_wird_abgelehnt`: höchstens eine Stimme
- `test_berechtigung_wird_pro_abstimmung_geprueft`: das Wählerverzeichnis gilt pro Abstimmung
- `test_bekannter_wert`: friert das Token-Format ein, sonst fände niemand seinen Stimmzettel wieder

Das In-Memory-Repository hat keine eigenen Tests, es läuft in denen des Service mit. Die Ports zu den anderen Contexts erfüllen bisher nur Test-Doubles.

## Startfunktion

`main()` im [Wurzel-Package](../../src/modernesoftwarentwicklungws26/__init__.py) stammt aus der Projektvorlage und gibt nur eine Begrüßung aus ([R4](Entscheidungen.md#r4-main-aus-der-projektvorlage)). Getestet in [test_main.py](../../tests/test_main.py).

## Werkzeuge und CI

Alle drei Branches nutzen Python ab 3.12, uv mit `uv.lock`, Ruff und pytest mit Coverage. Auf `uebung4` kommen mypy im strengen Modus und import-linter dazu. Die Konfiguration steht auf `main` in [pyproject.toml](../../pyproject.toml), [Makefile](../../Makefile) und [ci.yml](../../.github/workflows/ci.yml).

Die CI läuft auf GitHub Actions bei jedem Push und bei Pull Requests auf `main`. Sie hat zwei Jobs, die nacheinander laufen:

| Job | `main` und `uebung5` | zusätzlich auf `uebung4` |
|---|---|---|
| `lint` | Ruff prüft Code und Formatierung | mypy und import-linter ([ci.yml](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/.github/workflows/ci.yml#L21-L24)) |
| `test` | pytest, danach Upload von `coverage.xml` | – |

`make check` macht lokal dasselbe, `make fix` repariert Lint und Formatierung.

## Prüfläufe

Gemessen am 2026-12-01 mit `uv sync --locked` und `make check`, jeder Branch in einem eigenen Verzeichnis außerhalb des Repositorys (Python 3.12.7, uv 0.13.9, macOS). Die Läufe auf GitHub haben wir nicht ausgewertet.

| | `main` | `uebung4` | `uebung5` |
|---|---|---|---|
| Ruff | ohne Befund | ohne Befund | ohne Befund |
| mypy | nicht eingerichtet | 28 Dateien ohne Fehler | nicht eingerichtet |
| import-linter | nicht eingerichtet | 4 Verträge eingehalten | nicht eingerichtet |
| pytest | 220 bestanden | 220 bestanden | 1 bestanden |
| Coverage | 100 % | 100 % | 100 %, aber nur zwei Anweisungen |

So verteilen sich die Tests auf `main` und `uebung4`:

| Testdatei | Tests |
|---|---|
| `tests/identity/domain/model/test_value_objects.py` | 139 |
| `tests/shared/test_ids.py` | 22 |
| `tests/stimmabgabe/domain/model/test_value_objects.py` | 20 |
| `tests/stimmabgabe/domain/service/test_stimmabgabe_service.py` | 14 |
| `tests/stimmabgabe/domain/service/test_waehler_token_service.py` | 11 |
| `tests/stimmabgabe/domain/model/test_stimmzettel.py` | 9 |
| `tests/shared/test_events.py` | 4 |
| `tests/test_main.py` | 1 |
| **Summe** | **220** |
