# Implementierung

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Begriffe und Statuswerte: [README](README.md#begriffe).

Alle Pakete liegen unter [src/modernesoftwarentwicklungws26/](../../src/modernesoftwarentwicklungws26/), die Tests spiegeln die Struktur unter [tests/](../../tests/). `src/` ist auf `main` und `uebung4` identisch. Auf `uebung5` besteht `src/` nur aus `main()` (Stand vor Übung 4, siehe [Branches](Branches.md#uebung5)).

Öffentlich heißt hier: ohne führenden Unterstrich. Von Testhilfen abgesehen sind alle Klassen aus `src/` aufgeführt.

## Paket `modernesoftwarentwicklungws26`

**Zweck:** Wurzel-Package. Enthält nur die Startfunktion aus der Projektvorlage ([R4](Entscheidungen.md#r4--main-aus-der-projektvorlage)).

**Quelle:** [`__init__.py`](../../src/modernesoftwarentwicklungws26/__init__.py)

| Öffentlich | Beschreibung |
|---|---|
| `main()` | Gibt „Hello from modernesoftwarentwicklungws26!“ aus |

**Tests:** [tests/test_main.py](../../tests/test_main.py): `test_main_prints_greeting`.

## Paket `shared` (Shared Kernel)

**Zweck:** Typen, die mehrere Contexts teilen: IDs und die Basisklasse der Events ([E12](Entscheidungen.md#e12--kleiner-shared-kernel)).

**Quelle:** [`ids.py`](../../src/modernesoftwarentwicklungws26/shared/ids.py), [`events.py`](../../src/modernesoftwarentwicklungws26/shared/events.py)

| Klasse | Öffentlich | Beschreibung |
|---|---|---|
| `EntitaetsId` | `wert`, `neu()` | Basis aller IDs über einer UUID |
| `PersonId` | erbt von `EntitaetsId` | ID einer Person |
| `AbstimmungId` | erbt von `EntitaetsId` | ID einer Abstimmung |
| `OptionId` | erbt von `EntitaetsId` | ID einer Abstimmungsoption |
| `DomainEvent` | `zeitpunkt` | Unveränderliche Basis aller Events, bewusst ohne Metadaten |

| Invariante | Verhalten | Test |
|---|---|---|
| `wert` ist eine UUID | sonst `TypeError` | `test_wert_muss_uuid_sein` |
| IDs verschiedener Typen sind nie gleich | `PersonId(u) != AbstimmungId(u)` | `test_ids_verschiedener_typen_sind_nie_gleich` |
| IDs sind unveränderlich | Zuweisung ergibt `FrozenInstanceError` | `test_id_ist_unveraenderlich` |
| IDs sind nach Wert gleich | gleiche UUID, gleicher Typ | `test_gleichheit_und_hash_nach_wert` |
| `neu()` erzeugt eine neue ID des eigenen Typs | | `test_neu_erzeugt_id_vom_eigenen_typ`, `test_neu_erzeugt_unterschiedliche_ids` |
| `DomainEvent` hat genau das Feld `zeitpunkt` | Metadaten sind ausgeschlossen | `test_domain_event_traegt_nur_den_zeitpunkt` |
| Events sind unveränderlich und nach Wert gleich | | `test_event_ist_unveraenderlich`, `test_events_sind_gleich_nach_wert`, `test_event_traegt_zeitpunkt_und_nutzdaten` |

**Tests:** [tests/shared/test_ids.py](../../tests/shared/test_ids.py), [tests/shared/test_events.py](../../tests/shared/test_events.py).

## Paket `identity`

**Zweck:** Konten, Verifizierung, Einladungscodes und Wählerverzeichnis. Gebaut sind nur die Value Objects; Person, Einladungscode und Wählerverzeichnis fehlen ([nicht gebaute Contexts](OffenePunkte.md#nicht-gebaute-contexts-und-bausteine)). `identity` importiert `shared` bisher nicht.

**Quelle:** [`value_objects.py`](../../src/modernesoftwarentwicklungws26/identity/domain/model/value_objects.py)

| Klasse | Öffentlich | Beschreibung |
|---|---|---|
| `EmailAdresse` | `wert` | E-Mail-Adresse, wird klein geschrieben gespeichert |
| `Adresse` | `strasse`, `hausnummer`, `plz`, `ort` | Postanschrift in Deutschland |
| `EinladungscodeWert` | `wert`, `neu()` | Einladungscode: 12 Zeichen Crockford-Base32 |
| `MeldeId` | `wert` | Kennung eines Meldeeintrags, Format vom Melderegister bestimmt |

Alle Value Objects sind `@dataclass(frozen=True)`, prüfen in `__post_init__` und melden ungültige Werte mit `ValueError`, einen falschen Typ mit `TypeError` ([A4](Entscheidungen.md#abweichungen-a1a17)).

| Invariante | Verhalten | Test |
|---|---|---|
| E-Mail ist gültig (ASCII, Domain mit TLD) | sonst `ValueError` | `test_email_ungueltig_wirft_value_error` |
| E-Mail wird klein geschrieben, Gleichheit und Hash unabhängig von Groß-/Kleinschreibung | Prüfung auf der Roheingabe, danach klein | `test_email_wird_klein_geschrieben_gespeichert`, `test_email_gleich_und_gleicher_hash_unabhaengig_von_gross_klein` |
| Kein Adressfeld ist leer oder nur Leerraum | sonst `ValueError` | `test_adresse_leeres_feld_wirft_value_error` |
| PLZ hat genau 5 ASCII-Ziffern | sonst `ValueError`, bei `int` `TypeError` | `test_adresse_ungueltige_plz_wirft_value_error`, `test_adresse_plz_als_int_wirft_type_error` |
| Einladungscode besteht aus 12 Zeichen des Crockford-Alphabets | sonst `ValueError` | `test_einladungscode_ungueltig_wirft_value_error`, `test_einladungscode_verbotenes_zeichen_wirft_value_error`, `test_einladungscode_jedes_erlaubte_zeichen` |
| `EinladungscodeWert.neu()` nutzt das ganze Alphabet und erzeugt verschiedene Codes | Zufall aus `secrets` | `test_einladungscode_neu_erzeugt_gueltigen_code`, `test_einladungscode_neu_erzeugt_unterschiedliche_codes`, `test_einladungscode_neu_nutzt_das_ganze_alphabet` |
| `MeldeId` ist nicht leer, Wert bleibt unverändert | sonst `ValueError` | `test_melde_id_leer_wirft_value_error`, `test_melde_id_wird_unveraendert_uebernommen` |
| Value Objects sind unveränderlich und nach Wert gleich | | `test_email_ist_unveraenderlich`, `test_adresse_ist_unveraenderlich`, `test_einladungscode_ist_unveraenderlich`, `test_melde_id_ist_unveraenderlich`, `test_melde_id_gleich_und_gleicher_hash_nach_wert`, `test_adresse_gleichheit_nach_wert` |

Weitere Fälle (gültige Beispiele, Grenzfälle) in [tests/identity/domain/model/test_value_objects.py](../../tests/identity/domain/model/test_value_objects.py).

## Paket `stimmabgabe`

**Zweck:** Core der Anwendung: Stimmzettel abgeben und ändern, höchstens eine Stimme pro Person und Abstimmung, Wahlgeheimnis. Ablauf: [Der Weg einer Stimme](Architektur.md#der-weg-einer-stimme).

### `stimmabgabe.domain.model`

**Quelle:** [`value_objects.py`](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/model/value_objects.py), [`stimmzettel.py`](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/model/stimmzettel.py)

| Klasse | Öffentlich | Beschreibung |
|---|---|---|
| `StimmzettelId` | erbt von `EntitaetsId` | ID eines Stimmzettels; liegt bewusst nicht in `shared` ([A8](Entscheidungen.md#abweichungen-a1a17)) |
| `Stimme` | `ausgewaehlte_option` | Wahl genau einer Option |
| `WaehlerToken` | `wert` | Pseudonym: 64 Hex-Zeichen, klein |
| `StimmeAbgegeben` | `stimmzettel_id`, `abstimmung_id`, dazu `zeitpunkt` aus `DomainEvent` | Internes Event ohne Person, Token und Option |
| `Stimmzettel` | `id`, `abstimmung_id`, `waehler_token`, `abgegeben_am`, `stimme`, `geaendert_am`, `abgeben(…)` (Fabrikmethode), `aendern(…)`, `ereignisse_abholen()` | Aggregate Root |

| Invariante | Verhalten | Test |
|---|---|---|
| Eine Stimme verweist auf genau eine `OptionId` | sonst `TypeError` | `test_stimme_akzeptiert_nur_option_id`, `test_stimme_verweist_auf_genau_eine_option` |
| Eine Stimme ist unveränderlich und nach Wert gleich | | `test_stimme_ist_unveraenderlich`, `test_stimmen_sind_gleich_nach_option` |
| Ein Token hat genau 64 Hex-Zeichen (klein) | sonst `ValueError` | `test_waehler_token_ungueltig_wirft_value_error`, `test_waehler_token_gueltig` |
| Stimmzettel enthält statt einer `PersonId` nur das Token | | `test_stimmzettel_enthaelt_keine_person_id` |
| Zeitpunkte haben eine Zeitzone | sonst `ValueError` | `test_abgeben_ohne_zeitzone_wirft_value_error`, `test_aendern_ohne_zeitzone_wirft_value_error` |
| Eine Änderung liegt nicht vor der Abgabe | sonst `ValueError`, Zettel bleibt unverändert | `test_aendern_vor_der_abgabe_wirft_value_error` |
| Ändern ersetzt die Stimme und setzt `geaendert_am` | | `test_aendern_ersetzt_die_stimme` |
| Beim Abgeben entsteht genau ein `StimmeAbgegeben` ohne Personenbezug | | `test_abgeben_erzeugt_genau_ein_event_ohne_personenbezug`, `test_abgeben_legt_stimmzettel_an` |
| `ereignisse_abholen()` leert die Liste | | `test_ereignisse_abholen_leert_die_liste` |

**Tests:** [test_value_objects.py](../../tests/stimmabgabe/domain/model/test_value_objects.py), [test_stimmzettel.py](../../tests/stimmabgabe/domain/model/test_stimmzettel.py).

### `stimmabgabe.domain.repository`

**Quelle:** [`stimmzettel_repository.py`](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/repository/stimmzettel_repository.py)

| Klasse | Öffentlich | Beschreibung |
|---|---|---|
| `StimmzettelRepository` (`Protocol`) | `speichern(…)`, `finde_nach_teilnahme(…)`, `finde_alle_zu_abstimmung(…)` | Port für die Speicherung von Stimmzetteln |

### `stimmabgabe.domain.service`

**Quelle:** [`stimmabgabe_service.py`](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/stimmabgabe_service.py), [`waehler_token_service.py`](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/waehler_token_service.py)

| Klasse | Öffentlich | Beschreibung |
|---|---|---|
| `WahlberechtigungPruefer` (`Protocol`) | `darf_abstimmen(…)` | Port zu `identity` |
| `AbstimmungsInfo` (`Protocol`) | `ist_offen(…)`, `option_ids(…)` | Port zu `abstimmung` |
| `StimmabgabeService` | `stimme_abgeben(…)`, `stimme_aendern(…)`, `hat_teilgenommen(…)`, `zaehle_stimmen(…)` | Regeln, die kein Aggregate allein sichern kann |
| `WaehlerTokenService` | `erzeuge_token(…)` | Leitet `HMAC-SHA256(geheimnis, person_id.bytes + abstimmung_id.bytes)` ab ([E5](Entscheidungen.md#e5--waehlertoken-per-hmac)) |
| `MINDESTLAENGE_GEHEIMNIS` (Konstante) | – | 32 Bytes |

| Invariante | Verhalten | Test |
|---|---|---|
| Nur Berechtigte stimmen ab, geprüft pro Abstimmung | sonst `ValueError`, nichts gespeichert | `test_nicht_berechtigte_person_wird_abgelehnt`, `test_berechtigung_wird_pro_abstimmung_geprueft` |
| Nur in offenen Abstimmungen, beim Abgeben und beim Ändern | sonst `ValueError` | `test_geschlossene_abstimmung_wird_abgelehnt`, `test_aendern_nach_schluss_wird_abgelehnt` |
| Nur Optionen der Abstimmung | sonst `ValueError` | `test_fremde_option_wird_abgelehnt`, `test_aendern_auf_fremde_option_wird_abgelehnt` |
| Höchstens ein Stimmzettel pro Person und Abstimmung | sonst `ValueError` | `test_zweite_stimme_wird_abgelehnt`, `test_dieselbe_person_darf_in_einer_anderen_abstimmung_abstimmen` |
| Ändern nur nach Abgabe | sonst `ValueError` | `test_aendern_ohne_abgegebene_stimme_wird_abgelehnt` |
| Gespeicherter Zettel kennt die Person nicht | | `test_gespeicherter_stimmzettel_kennt_die_person_nicht` |
| Abgeben und Ändern ändern Teilnahme bzw. Auszählung | | `test_stimme_abgeben`, `test_stimme_aendern` |
| `zaehle_stimmen` zählt Stimmen pro Option | | `test_zaehle_stimmen_ueber_mehrere_personen`, `test_zaehle_stimmen_ohne_stimmen` |
| Geheimnis ist `bytes` mit mindestens 32 Bytes | `TypeError` bzw. `ValueError` | `test_geheimnis_als_text_wirft_type_error`, `test_zu_kurzes_geheimnis_wirft_value_error` |
| Geheimnis erscheint nicht in `repr` | | `test_geheimnis_erscheint_nicht_in_repr` |
| Gleiche Eingabe ergibt dasselbe Token, Format ist festgeschrieben | | `test_gleiche_eingabe_gleiches_token`, `test_bekannter_wert` |
| Andere Person, Abstimmung oder anderes Geheimnis ergibt ein anderes Token | | `test_andere_person_anderes_token`, `test_andere_abstimmung_anderes_token`, `test_anderes_geheimnis_anderes_token` |
| Token enthält die `PersonId` nicht | | `test_token_enthaelt_die_person_id_nicht` |
| Vertauschte Argumente werden erkannt | `TypeError` | `test_vertauschte_argumente_werfen_type_error` |

`hat_teilgenommen` und `zaehle_stimmen` prüfen nichts weiter; `zaehle_stimmen` liefert auch während einer offenen Abstimmung Zwischenstände ([R1](Entscheidungen.md#r1--zwischenergebnisse-während-der-abstimmung)).

**Tests:** [test_stimmabgabe_service.py](../../tests/stimmabgabe/domain/service/test_stimmabgabe_service.py) (mit den Test-Doubles `FakeBerechtigung` und `FakeAbstimmungen`), [test_waehler_token_service.py](../../tests/stimmabgabe/domain/service/test_waehler_token_service.py).

### `stimmabgabe.infrastructure`

**Quelle:** [`in_memory_stimmzettel_repository.py`](../../src/modernesoftwarentwicklungws26/stimmabgabe/infrastructure/in_memory_stimmzettel_repository.py)

| Klasse | Öffentlich | Beschreibung |
|---|---|---|
| `InMemoryStimmzettelRepository` | `speichern(…)`, `finde_nach_teilnahme(…)`, `finde_alle_zu_abstimmung(…)` | Erfüllt `StimmzettelRepository` im Speicher |

Bewusste Grenzen laut Code-Kommentar (`shortcut:`): lineare Suche, kein Unique-Constraint. Eigene Tests gibt es nicht; die Klasse wird über die Tests des `StimmabgabeService` ausgeführt.

## Werkzeuge und CI

| Werkzeug | main | uebung4 | uebung5 |
|---|---|---|---|
| Python | `.python-version` 3.12, `requires-python >=3.12` | wie main | wie main |
| uv mit `uv.lock`, Build-Backend `uv_build` | ja | ja | ja |
| pytest (`--import-mode=importlib`, Coverage für das Package) | ja | ja | pytest ohne `--import-mode=importlib`, nur `tests/test_main.py` |
| Ruff: `check` und `format --check`, Zeilenlänge 100, Regeln E, F, I, B, UP | ja | ja | ja |
| mypy (`strict`, für `tests.*` ist `comparison-overlap` abgeschaltet) | – | ja | – |
| import-linter, 4 Verträge | – | ja | – |

Konfiguration auf `main`: [pyproject.toml](../../pyproject.toml), [Makefile](../../Makefile), [ci.yml](../../.github/workflows/ci.yml). Auf `uebung4`: [pyproject.toml](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/pyproject.toml#L38-L87), [Makefile](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/Makefile), [ci.yml](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/.github/workflows/ci.yml).

Die CI (GitHub Actions, [E2](Entscheidungen.md#e2--github-actions-als-ci-plattform)) läuft bei jedem Push auf jedem Branch und bei Pull Requests auf `main`. Beide Jobs installieren mit `uv sync --locked` genau die Versionen aus `uv.lock`:

| Job | Schritte auf `main` | zusätzlich auf `uebung4` |
|---|---|---|
| `lint` | Ruff `check`, Ruff `format --check` | `mypy`, `lint-imports` |
| `test` (nach `lint`) | pytest mit Coverage, Upload von `coverage.xml` als Artefakt | – |

`make check` führt lokal dieselben Prüfungen aus, `make fix` behebt Lint- und Formatfehler.

## Prüfläufe

Alle Angaben aus lokalen Läufen am 2026-12-01: je Branch mit `git archive <sha>` in ein eigenes Verzeichnis außerhalb des Repositories exportiert, dann `uv sync --locked` und `make check` (Python 3.12.7, uv 0.13.9, macOS). Die CI auf GitHub wurde nicht ausgewertet.

| | `main` `6bf46b3` | `uebung4` `4a67b44` | `uebung5` `d3547d3` |
|---|---|---|---|
| `uv sync --locked` | erfolgreich | erfolgreich | erfolgreich |
| Ruff `check` / `format --check` | ohne Befund / 33 Dateien formatiert | ohne Befund / 33 Dateien formatiert | ohne Befund / 7 Dateien formatiert |
| mypy `strict` | nicht konfiguriert | 28 Quelldateien ohne Fehler | nicht konfiguriert |
| import-linter | nicht konfiguriert | 4 Verträge eingehalten, 0 verletzt | nicht konfiguriert |
| pytest | 220 bestanden | 220 bestanden | 1 bestanden |
| Coverage | 100 % (202 Statements) | 100 % (202 Statements) | 100 % (2 Statements) |
| `make check` | Exit-Code 0 | Exit-Code 0 | Exit-Code 0 |

Tests je Datei (`main` und `uebung4` identisch, gezählt mit `pytest --collect-only`):

| Testdatei | Tests | Paket |
|---|---|---|
| `tests/shared/test_ids.py` | 22 | `shared` |
| `tests/shared/test_events.py` | 4 | `shared` |
| `tests/identity/domain/model/test_value_objects.py` | 139 | `identity` |
| `tests/stimmabgabe/domain/model/test_value_objects.py` | 20 | `stimmabgabe` |
| `tests/stimmabgabe/domain/model/test_stimmzettel.py` | 9 | `stimmabgabe` |
| `tests/stimmabgabe/domain/service/test_stimmabgabe_service.py` | 14 | `stimmabgabe` |
| `tests/stimmabgabe/domain/service/test_waehler_token_service.py` | 11 | `stimmabgabe` |
| `tests/test_main.py` | 1 | Wurzel |
| **Summe** | **220** | shared 26, identity 139, stimmabgabe 54, Wurzel 1 |
