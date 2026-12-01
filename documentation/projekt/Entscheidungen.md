# Entscheidungen

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Statuswerte und Begriffe: [README](README.md#statuswerte).

Die IDs V1–V8, A1–A17, R1–R4 und V-A bis V-C stammen aus [Übung 4](../Uebung4.md). Entscheidungen ohne ID heißen hier E1 ff. Buchstaben (a, b, …) teilen Entscheidungen, die nur zum Teil gebaut sind. „Branch“ nennt, wo der Stand belegt ist; „–“ heißt auf keinem der drei Branches im Code. Maßgeblich für den Status ist nur diese Tabelle (samt den Tabellen der Abweichungen und kleineren Festlegungen); die Abschnitte begründen ihn.

## Index

| ID | Entscheidung | Status | Branch | Quelle |
|---|---|---|---|---|
| V1a | Package-Namen gelten im Code | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V1b | Dieselben Namen in Texten und Tabellen der Übungen | `offen` | – | [Übung 4][u4v] |
| V2a | Events als unveränderliche Klassen, von der Root erzeugt und gesammelt | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V2b | Service holt Events ab und veröffentlicht sie | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V3a | Interne Events ohne Publisher (`StimmeAbgegeben`) | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V3b | Integration-Events `StichtagErreicht`, `AbstimmungBeendet` mit In-Process-Publisher | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V4a | Event-Metadaten mit `ausgeloest_von` | `verworfen` | – | [Übung 4][u4v] |
| V4b | `DomainEvent` trägt nur `zeitpunkt` | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V5a | Verifizierung per Policy auf zwei Transaktionen verteilen | `verworfen` | – | [Übung 4][u4v] |
| V5b | `verifiziere()` als dokumentierte Ausnahme von „ein Aggregate pro Transaktion“ | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V6a | Core direkt nach den Value Objects, mit Test-Doubles | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V6b | Echte Adapter aus `identity` und `abstimmung` danach | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V7a | Stimmabgabe fragt den Zeitraum über `ist_offen(…, jetzt)` ab | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V7b | `Abstimmung.ist_offen`, Zeitsteuerung über `pruefe_zeitplan(jetzt)` | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V8 | `StichtagErreicht` einmalig über `stichtag_melden(jetzt)` | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| A1–A17 | Abweichungen von der Vorgabe | siehe [Tabelle](#abweichungen-a1a17) | | |
| R1 | Zwischenergebnisse während der Abstimmung | `offen` | main | [Übung 4][u4r] |
| R2 | Zeitpunkte nur mit Zeitzone | `umgesetzt (main)` | main | [Übung 4][u4r] |
| R3 | Einladungscode-Regex aus Konstanten | `umgesetzt (main)` | main | [Übung 4][u4r] |
| R4 | `main()` aus der Projektvorlage | `offen` | main | [Übung 4][u4r] |
| V-A | Prüfung in jeder Klasse einzeln | `überholt` | – | [Übung 4][u4va] |
| V-B | Basisklasse `RegexValueObject` | `verworfen` | – | [Übung 4][u4va] |
| V-C | Hilfsfunktion `_pruefe` | `umgesetzt (main)` | main | [Übung 4][u4va] |
| E1 | Python statt Java | `umgesetzt (main)` | main | [Übung 4][u4py] |
| E2 | GitHub Actions als CI-Plattform | `umgesetzt (main)` | main | [Übung 2][u2ci] |
| E3a | Django-Setup mit App `polls` und Migrations-Check | `überholt` | – | Commit [`8e97ba6`][c-django] |
| E3b | Rücknahme des Django-Setups | `umgesetzt (main)` | main | Commit [`6437af2`][c-revert] |
| E4 | Werkzeugkette uv, Ruff, pytest, pytest-cov | `umgesetzt (main)` | main | [pyproject.toml](../../pyproject.toml) |
| E5a | `WaehlerToken` per HMAC-SHA256 über Person und Abstimmung | `umgesetzt (main)` | main | [Übung 4][u4zyk] |
| E5b | Ein Geheimnis pro Abstimmung | `entworfen, nicht gebaut` | – | [Übung 3][u3tok] |
| E5c | Blinde Signaturen | `verworfen` | – | [Übung 3][u3tok] |
| E5d | Herkunft des Geheimnisses zur Laufzeit | `offen` | – | [Übung 4][u4s7] |
| E6a | `MeldeId` als Value Object | `umgesetzt (main)` | main | [Übung 4, Nachtrag][u4meld] |
| E6b | Einladungscode und Konto an die `MeldeId` binden | `entworfen, nicht gebaut` | – | [Übung 3][u3bes] |
| E7a | Wahlberechtigung wird pro Abstimmung geprüft | `umgesetzt (main)` | main | [Übung 3][u3bes] |
| E7b | Wählerverzeichnis zum Stichtag aus dem Melderegister | `entworfen, nicht gebaut` | – | [Übung 3][u3bes] |
| E8 | Trennung von `PersonId` und `Stimmzettel` | `umgesetzt (main)` | main | [Übung 3][u3bes] |
| E9 | mypy `--strict` und import-linter | `umgesetzt (nur uebung4)` | uebung4 | [Übung 4 auf uebung4][u4-5] |
| E10a | Bounded Contexts als eigene Packages, Ports in der Domäne des Aufrufers | `umgesetzt (main)` | main | [Übung 3][u3vor] |
| E10b | Packages `abstimmung` und `auswertung` | `entworfen, nicht gebaut` | – | [Übung 3][u3pak] |
| E11 | Zeit als Parameter `jetzt` | `umgesetzt (main)` | main | [Übung 3][u3vor] |
| E12 | Kleiner Shared Kernel | `umgesetzt (main)` | main | [Übung 3][u3cm] |
| E13a | Zuerst In-Memory-Repositories | `umgesetzt (main)` | main | [Übung 3][u3rep] |
| E13b | Datenbank mit Unique-Constraints | `entworfen, nicht gebaut` | – | [Übung 3][u3rep] |
| E14 | Einladungscode mit 12 Zeichen Crockford-Base32 | `umgesetzt (main)` | main | [Übung 4, Aufgabe 2][u4t2] |
| E15 | HTML-Prototypen für die Oberfläche | `Prototyp (nur uebung5)` | uebung5 | [Übung 5][u5sheet] |
| E16 | Datensparsamkeit beim Melderegister | `entworfen, nicht gebaut` | – | [Übung 3][u3ifc] |
| E17 | Deployment-Plattform | `offen` | – | [Übung 2][u2dep] |
| E18–E26 | Kleinere Festlegungen | siehe [Tabelle](#kleinere-festlegungen-e18e26) | | |

## V1–V8: Vorschläge aus dem LLM-Review

Kontext und Wortlaut aller acht Vorschläge: [Übung 4, Aufgabe 1][u4v]. Sie reagieren auf die Schwächen S1–S8 ([OffenePunkte](OffenePunkte.md#schwächen-s1s8)).

### V1 – Ein Name pro Context und Event

- **Kontext:** Contexts und Events hießen je nach Tabelle verschieden (Schwäche S1).
- **Entscheidung:** Die Package-Namen `identity`, `abstimmung`, `stimmabgabe`, `auswertung` gelten auch in Text und Tabellen; die Events stehen in einem Katalog.
- **Begründung:** Kostet fast nichts und vermeidet, dass Tests und Code je nach Kapitel anders heißen.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** Im Code gilt V1a (Packages `identity` und `stimmabgabe`). V1b ist nicht erledigt: Übung 3 benutzt weiter beide Namensreihen.
- **Quelle:** [Übung 4][u4v], Schwäche S1 in [Übung 4][u4s]

### V2 – Events als unveränderliche Klassen

- **Kontext:** Events gab es nur in Diagrammen (S2).
- **Entscheidung:** `@dataclass(frozen=True)`-Events; die Aggregate Root erzeugt und sammelt sie, der Service holt sie nach dem Speichern ab und veröffentlicht sie.
- **Begründung:** Das Event entsteht dort, wo die Invariante geprüft wird, und lässt sich im Unit-Test direkt prüfen.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** V2a ist für `Stimmzettel` gebaut (`StimmeAbgegeben`, `ereignisse_abholen()`). V2b fehlt: `StimmabgabeService` ruft `ereignisse_abholen()` nicht auf, es gibt keinen Publisher ([A15](#abweichungen-a1a17)).
- **Quelle:** [Übung 4][u4v], [stimmzettel.py](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/model/stimmzettel.py)

### V3 – Interne Events und Integration-Events

- **Kontext:** Unklar, welche Events Contexts überqueren (S5).
- **Entscheidung:** Nur `StichtagErreicht` (`abstimmung` nach `identity`) und `AbstimmungBeendet` (`abstimmung` nach `auswertung`) sind Integration-Events. Ein einfacher In-Process-Publisher reicht, kein Message Broker.
- **Begründung:** Berechtigung und Zeitraum fragt die Stimmabgabe synchron ab, deshalb stoßen nur diese zwei Events einen anderen Context an.
- **Verworfene Alternativen:** Message Broker
- **Folgen:** V3a ist gebaut (kein Publisher für `StimmeAbgegeben` nötig). Für V3b fehlen Publisher, beide Event-Klassen und der Context `abstimmung`. Tabelle 2 in Übung 3 zeigt noch die alte Sicht ([W13](OffenePunkte.md#widersprüche)).
- **Quelle:** [Übung 4][u4v], Event-Katalog in [Übung 4][u4ev]

### V4 – Event-Metadaten mit Personenbezug

- **Kontext:** Vorschlag einer Basisklasse mit `ausgeloest_von` und Korrelations-ID für einen Audit-Trail.
- **Entscheidung:** Verworfen (V4a). Die Basisklasse bekommt nur `zeitpunkt` (V4b).
- **Begründung:** Ein `StimmeAbgegeben` mit Personenbezug würde Stimme und Person verknüpfen und das Wahlgeheimnis aufheben.
- **Verworfene Alternativen:** Metadaten auf allen Events (der Vorschlag selbst)
- **Folgen:** Ein Test schreibt das fest (`test_domain_event_traegt_nur_den_zeitpunkt`).
- **Quelle:** [Übung 4][u4v], [events.py](../../src/modernesoftwarentwicklungws26/shared/events.py)

### V5 – Verifizierung über zwei Transaktionen

- **Kontext:** `RegistrierungsService.verifiziere()` ändert `Einladungscode` und `Person`, die Regel „ein Aggregate pro Transaktion“ gilt aber (S3).
- **Entscheidung:** Vorschlag abgelehnt (V5a). `verifiziere()` ist eine dokumentierte Ausnahme (V5b).
- **Begründung:** Ein Code ist nur einmal einlösbar. Scheitert der zweite Schritt, ist der Code verbraucht, die Person aber nicht verifiziert.
- **Verworfene Alternativen:** Policy `CodeEingeloest` → Person verifizieren (Eventual Consistency)
- **Folgen:** Nicht gebaut: Es gibt weder `RegistrierungsService` noch `Einladungscode` noch `Person`.
- **Quelle:** [Übung 4][u4v]

### V6 – Core vor den anderen Contexts

- **Kontext:** Übung 3 begründete die Reihenfolge damit, dass der Core die anderen Contexts voraussetzt (S4).
- **Entscheidung:** Nach den Value Objects wird `stimmabgabe` mit Test-Doubles für `WahlberechtigungPruefer` und `AbstimmungsInfo` gebaut; echte Adapter folgen.
- **Begründung:** Das größte fachliche Risiko (Einmaligkeit, Anonymität) wird zuerst getestet; die Ports liegen im Core und lassen sich durch Doubles ersetzen.
- **Verworfene Alternativen:** Reihenfolge aus Übung 3 (erst `identity` und `abstimmung`)
- **Folgen:** V6a ist gebaut. V6b (Adapter) fehlt. Die Anpassung bei der Überarbeitung von Übung 3 betraf nur eine Zeile im Service und das Test-Double. Übung 3, Kap. 6, nennt noch die alte Reihenfolge ([W8](OffenePunkte.md#widersprüche)).
- **Quelle:** [Übung 4][u4v], [Angepasste Entwicklungsreihenfolge][u4seq]

### V7 – „Offen“ an einer Stelle

- **Kontext:** Die Abstimmung hatte zwei Quellen für „offen“, für Start- und Endzeit fehlte ein Auslöser (S6).
- **Entscheidung:** `ist_offen(jetzt)` gilt bei Status `AKTIV` und `jetzt` im Zeitraum. `AbstimmungService.pruefe_zeitplan(jetzt)` meldet den Stichtag und startet bzw. beendet Abstimmungen.
- **Begründung:** Ein echter Zeitgeber folgt erst mit der Oberfläche.
- **Verworfene Alternativen:** Scheduler
- **Folgen:** V7a: Der Port `AbstimmungsInfo.ist_offen` existiert, `StimmabgabeService` fragt ihn ab. V7b: `abstimmung` ist nicht gebaut, die Definition von „offen“ also auch nicht.
- **Quelle:** [Übung 4][u4v], Schwäche S6 in [Übung 4][u4s]

### V8 – `StichtagErreicht` nur einmal melden

- **Kontext:** Nichts merkt sich, dass der Stichtag schon gemeldet wurde (S8).
- **Entscheidung:** Die `Abstimmung` erzeugt das Event in `stichtag_melden(jetzt)` und merkt sich das.
- **Begründung:** Folgt aus V2: Die Root erzeugt ihre Events, „einmalig“ wird zur Invariante.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** Nicht gebaut. Laut Übung 4 ist die Methode in Übung 3, Kap. 4 noch zu ergänzen.
- **Quelle:** [Übung 4][u4v]

## Abweichungen A1–A17

Wortlaut und Begründung jeder Abweichung: [Übung 4, Abweichungen von der Vorgabe][u4a]. Auf `uebung4` unverändert.

| ID | Kurzfassung | Status | Branch | Quelle |
|---|---|---|---|---|
| A1 | pytest und Python-Entsprechungen statt JUnit und Java-Techniken | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A2 | Vorkompilierte Regex-Muster statt `re.fullmatch` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A3 | Adressfelder in einer Schleife über `fields(self)` prüfen | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A4 | Falscher Typ ergibt `TypeError`, ungültiger Wert `ValueError` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A5 | Factory `EinladungscodeWert.neu()` mit `secrets` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A6 | Alphabet steht doppelt im Code | `überholt` (durch R3) | main | [Übung 4][u4a] |
| A7 | Factory-Tests erst in Aufgabe 3, aber vor dem Code | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A8 | `StimmzettelId` in `stimmabgabe` statt im Shared Kernel | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A9 | Gemeinsame Basisklasse `EntitaetsId` mit `neu()` als Klassenmethode | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A10 | `[0-9]{5}` statt `\d{5}` für die PLZ | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A11 | Paketstruktur nach Übung 3, `PersonId` in `shared/ids.py`, Package `shared` statt `shared_kernel` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A12 | `--import-mode=importlib` für pytest | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A13 | `EntitaetsId` und `Stimme` prüfen den Typ explizit | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A14 | Geheimnis muss `bytes` sein und mindestens 32 Bytes haben | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A15a | `findeNachId` und `StimmeGeaendert` weggelassen | `entworfen, nicht gebaut` | – | [Übung 4][u4a] |
| A15b | Service veröffentlicht Events nicht | `entworfen, nicht gebaut` | – | [Übung 4][u4a] |
| A16 | `jetzt` als Parameter von `abgeben`, Zeitzone Pflicht | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A17 | `MeldeId` prüft mit `_pruefe` statt `strip()` | `umgesetzt (main)` | main | [Übung 4][u4a] |

## R1–R4: Befunde aus dem Refactoring

Kontext: [Übung 4, Aufgabe 4][u4r].

### R1 – Zwischenergebnisse während der Abstimmung

- **Kontext:** `zaehle_stimmen` liefert auch während einer offenen Abstimmung einen Zwischenstand. Der Hotspot „Zwischenergebnisse sichtbar?“ in Übung 3 ist ebenfalls offen.
- **Entscheidung:** keine, zurückgestellt als fachliche Entscheidung des Teams.
- **Begründung:** Würde einen Parameter `jetzt` brauchen und die Schnittstelle `StimmenAbfrage` ändern; als Risiko für Wahlgeheimnis und Beeinflussung eingestuft.
- **Verworfene Alternativen:** keine
- **Folgen:** offene Frage an das Team ([OffenePunkte](OffenePunkte.md#offene-entscheidungen))
- **Quelle:** [Übung 4][u4r], [stimmabgabe_service.py](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/stimmabgabe_service.py)

### R2 – Zeitpunkte nur mit Zeitzone

- **Kontext:** `Stimmzettel.aendern` stürzte beim Mischen naiver und zeitzonenbehafteter Zeitpunkte mit `TypeError` ab.
- **Entscheidung:** `_mit_zeitzone()` lehnt Zeitpunkte ohne Zeitzone mit `ValueError` ab.
- **Begründung:** Im Refactoring als Bug bestätigt: Ohne Prüfung stürzt `aendern` ab, sobald naive und zeitzonenbehaftete Zeitpunkte verglichen werden (siehe auch [A16](#abweichungen-a1a17)).
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** Belegt durch die Tests `test_abgeben_ohne_zeitzone_wirft_value_error` und `test_aendern_ohne_zeitzone_wirft_value_error`.
- **Quelle:** [Übung 4][u4r], [stimmzettel.py](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/model/stimmzettel.py)

### R3 – Einladungscode-Regex aus Konstanten

- **Kontext:** Alphabet und Länge standen doppelt (Konstante und Regex).
- **Entscheidung:** Die Regex wird aus `_EINLADUNGSCODE_ALPHABET` und `_EINLADUNGSCODE_LAENGE` gebaut. Damit ist A6 aufgelöst.
- **Begründung:** Eine Stelle statt zwei.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** A6 ist damit überholt.
- **Quelle:** [Übung 4][u4r], [value_objects.py](../../src/modernesoftwarentwicklungws26/identity/domain/model/value_objects.py)

### R4 – `main()` aus der Projektvorlage

- **Kontext:** `main()` gibt nur „Hello from …“ aus.
- **Entscheidung:** keine, zurückgestellt, weil es README, `pyproject.toml` und `test_main.py` betrifft.
- **Begründung:** Entscheidung des Teams nötig.
- **Verworfene Alternativen:** keine
- **Folgen:** Der Schnellstartbefehl `uv run modernesoftwarentwicklungws26` gibt nur die Begrüßung aus. Auch die Beschreibung in `pyproject.toml` ist noch der Platzhalter „Add your description here“.
- **Quelle:** [Übung 4][u4r], [`__init__.py`](../../src/modernesoftwarentwicklungws26/__init__.py)

## V-A bis V-C: Varianten der Validierung

- **Kontext:** Wie Value Objects ihre Werte prüfen (Übung 4, Aufgabe 3). Alle Varianten bestanden dieselben Tests.
- **Entscheidung:** V-C: Hilfsfunktion `_pruefe(muster, wert, bezeichnung)`, die Klassen in `__post_init__` aufrufen.
- **Begründung:** Jede Prüfung ist eine Zeile, Fehlermeldungen sind einheitlich, keine Vererbungshierarchie.
- **Verworfene Alternativen:** V-A (Prüfung in jeder Klasse einzeln: dreimal dasselbe `if`/`raise`), V-B (Basisklasse `RegexValueObject`: passt nur zu Klassen mit einem Feld).
- **Folgen:** Umgesetzt in [value_objects.py](../../src/modernesoftwarentwicklungws26/identity/domain/model/value_objects.py). `stimmabgabe` nutzt `_pruefe` nicht, `WaehlerToken` prüft selbst.
- **Quelle:** [Übung 4][u4va]

## E1–E17: Entscheidungen ohne eigene ID in den Übungen

### E1 – Python statt Java

- **Kontext:** Das Aufgabenblatt von Übung 4 ist auf Java ausgelegt. Das Projekt läuft in Python (`requires-python >=3.12`, `.python-version` 3.12). Schon das erste Setup war Python ([`a5fb2ae`][c-py], 2026-10-19).
- **Entscheidung:** Python; Java-Werkzeuge werden durch Python-Entsprechungen ersetzt ([A1](#abweichungen-a1a17)).
- **Begründung:** Begründung nicht dokumentiert. Übung 4 kündigt einen Satz dazu an („warum das Projekt in Python umgesetzt wird“), er steht weder auf `main` noch auf `uebung4`.
- **Verworfene Alternativen:** Übung 2 stellt die Frage nach Dart/Flutter; eine Entscheidung dazu ist nicht dokumentiert.
- **Folgen:** Zuordnung der Werkzeuge in [Übung 4][u4py]; Werkzeugkette siehe E4.
- **Quelle:** [Übung 4][u4py], [Übung 2, Fragen](../Uebung2.md#fragen-die-noch-gelärt-werden-müssen), [pyproject.toml](../../pyproject.toml)

### E2 – GitHub Actions als CI-Plattform

- **Kontext:** Übung 2 verlangt eine CI-Pipeline und eine begründete Wahl der Plattform.
- **Entscheidung:** GitHub Actions mit zwei Jobs: `lint`, danach `test`. Läuft bei jedem Push und bei Pull Requests auf `main`, Installation mit `uv sync --locked`.
- **Begründung:** Das Repository liegt schon auf GitHub, kein zusätzliches Konto oder Server nötig, Konfiguration als YAML im Repository, Ergebnisse im Pull Request.
- **Verworfene Alternativen:** Jenkins (müsste selbst gehostet werden), GitLab CI (Umzug des Repositorys)
- **Folgen:** Auf `uebung4` um mypy und import-linter erweitert (E9).
- **Quelle:** [Übung 2][u2ci], [ci.yml](../../.github/workflows/ci.yml)

### E3 – Rücknahme des Django-Setups

- **Kontext:** PR #3 (Merge [`8e97ba6`][c-django], 2026-10-20) brachte ein Django-Setup mit App `polls`, Migrations- und Systemcheck in die CI.
- **Entscheidung:** Das Setup wurde mit [`6437af2`][c-revert] (2026-10-23) zurückgenommen, einschließlich `django`, `pytest-django` und der CI-Schritte. Kurz darauf folgte ein minimales Python-Setup mit CI ([`4fe272c`][c-min], auf `main` über PR #5).
- **Begründung:** Begründung nicht dokumentiert (die Commit-Nachricht nennt nur die zurückgenommenen Commits).
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** `pyproject.toml` hat keine Laufzeitabhängigkeiten. [Übung 2](../Uebung2.md) beschreibt weiter das zurückgenommene Setup ([W3](OffenePunkte.md#widersprüche)).
- **Quelle:** Commits [`8e97ba6`][c-django], [`6437af2`][c-revert], [`4fe272c`][c-min]

### E4 – Werkzeugkette uv, Ruff, pytest, pytest-cov

- **Kontext:** Werkzeuge für Abhängigkeiten, Lint, Format, Tests und Coverage.
- **Entscheidung:** uv (mit `uv.lock`, `uv_build`), Ruff, pytest, pytest-cov; `make check` führt lokal dieselben Prüfungen aus wie die CI.
- **Begründung:** Für die Locked-Installation: gleiche Umgebung wie in der CI, kein „auf meinem Rechner funktioniert es“. Für Ruff: Formatierung muss nicht mehr im Review geprüft werden. Für die Wahl der einzelnen Werkzeuge: Begründung nicht dokumentiert.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** Details in [Implementierung](Implementierung.md#werkzeuge-und-ci).
- **Quelle:** [pyproject.toml](../../pyproject.toml), [Übung 2][u2ci]

### E5 – WaehlerToken per HMAC

- **Kontext:** Hotspot „Stimme ändern vs. Anonymität“: höchstens eine Stimme pro Person, änderbar, ohne Bezug zur Person.
- **Entscheidung:** Das Token entsteht als `HMAC-SHA256(geheimnis, person_id.bytes + abstimmung_id.bytes)` (hexadezimal, 64 Zeichen). Das Geheimnis kommt per Konstruktor, muss `bytes` sein und mindestens 32 Bytes haben.
- **Begründung:** Deterministisch, damit die Person ihren Stimmzettel wiederfindet, und ohne Geheimnis nicht umkehrbar.
- **Verworfene Alternativen:** Blinde Signaturen (E5c): übersteigt laut Übung 3 den Rahmen der Übung.
- **Folgen:** Das Format darf sich nicht ändern. E5b (Geheimnis pro Abstimmung, wie Übung 3 es formuliert) ist nicht gebaut: Ein `WaehlerTokenService` nutzt ein Geheimnis für alle Abstimmungen ([W2](OffenePunkte.md#widersprüche)). E5d (woher das Geheimnis zur Laufzeit kommt) ist offen. Risiken: [Restrisiken des Token-Entwurfs](OffenePunkte.md#restrisiken-des-token-entwurfs).
- **Quelle:** [Übung 3][u3tok], [Übung 4][u4zyk], [waehler_token_service.py](../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/waehler_token_service.py)

### E6 – Bindung über die MeldeId

- **Kontext:** Wäre der Einladungscode nur an die Adresse gebunden, könnte jede Person im Haushalt jeden Code dieser Adresse einlösen.
- **Entscheidung:** Einladungscode und verifiziertes Konto sind an die `MeldeId` aus dem Melderegister gebunden, höchstens ein verifiziertes Konto pro `MeldeId`.
- **Begründung:** Die Adresse bestimmt nur den Haushalt, ein Abgleich über den Namen ist fehleranfällig. Die `MeldeId` bleibt bei Umzug innerhalb des Gebiets gleich.
- **Verworfene Alternativen:** Bindung an die Adresse, Abgleich über Name und Adresse
- **Folgen:** E6a: Value Object gebaut, prüft nur „nicht leer“, weil das Format vom Melderegister kommt. E6b: nicht gebaut. Restrisiko: Wer den Brief einer anderen Person an sich nimmt, kann deren Code einlösen (laut Übung 3 wie bei der Briefwahl).
- **Quelle:** [Übung 3][u3bes], [Übung 4, Nachtrag][u4meld]

### E7 – Wählerverzeichnis zum Stichtag

- **Kontext:** Wer bei einer Abstimmung wahlberechtigt ist, muss pro Abstimmung feststehen, ohne dass Personen sich erneut verifizieren.
- **Entscheidung:** Verifizierung einmalig pro Konto; die Wahlberechtigung wird pro Abstimmung zum Stichtag aus dem Melderegister als `Waehlerverzeichnis` ermittelt.
- **Begründung:** Wer wegzieht, steht beim nächsten Stichtag nicht mehr im Verzeichnis, ohne dass jemand etwas tun muss; wer innerhalb des Gebiets umzieht, behält seine `MeldeId`.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** E7a: Der Port `WahlberechtigungPruefer.darf_abstimmen(person_id, abstimmung_id)` prüft pro Abstimmung, Test `test_berechtigung_wird_pro_abstimmung_geprueft`. E7b: `Waehlerverzeichnis`, `WaehlerverzeichnisService` und `Melderegister` sind nicht gebaut.
- **Quelle:** [Übung 3, Grundidee](../Uebung3.md#1-event-storming-evote), [Übung 3, Besonderheiten][u3bes]

### E8 – Trennung von PersonId und Stimmzettel

- **Kontext:** Das Wahlgeheimnis verlangt, dass eine Stimme nicht mit einer Person verknüpft ist.
- **Entscheidung:** Der `Stimmzettel` enthält keine `PersonId`, nur das `WaehlerToken`. Der Core bekommt nie Namen oder `MeldeId`.
- **Begründung:** Die Trennung setzt das Wahlgeheimnis architektonisch durch.
- **Verworfene Alternativen:** Verknüpfung der Person mit dem Stimmzettel (in Übung 3 bewusst nicht modelliert)
- **Folgen:** Belegt durch die Tests `test_stimmzettel_enthaelt_keine_person_id` und `test_gespeicherter_stimmzettel_kennt_die_person_nicht`. Dass `stimmabgabe` nie `identity` (und damit `MeldeId`) importiert, wird erst auf `uebung4` geprüft (E9). Grenzen: [Restrisiken](OffenePunkte.md#restrisiken-des-token-entwurfs).
- **Quelle:** [Übung 3][u3bes], [Übung 3, Bounded Contexts](../Uebung3.md#3-bounded-contexts-identifizieren)

### E9 – mypy und import-linter

- **Kontext:** Auf `main` hält der Code die Regeln ein, aber nichts erzwingt sie.
- **Entscheidung:** `mypy --strict` für `src` und `tests`, vier import-linter-Verträge, beides in CI und `make check`. Dafür bekamen Tests Typannotationen.
- **Begründung:** Ein `import MeldeId` in `stimmabgabe` wäre durch jede Prüfung gekommen; mypy prüft, dass jede Implementierung und jedes Test-Double zum `Protocol` passt.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** `src/` bleibt unverändert. Laut Übung 4 auf `uebung4` haben fünf absichtlich eingebaute Verstöße die Prüfung scheitern lassen; im Repository ist das nicht als Test belegt.
- **Quelle:** [Übung 4 auf uebung4, Z. 378–389][u4-5], [pyproject.toml auf uebung4][u4-pyproject]

### E10 – Bounded Contexts als Packages mit Ports

- **Kontext:** Contexts sollen unabhängig entwickelbar und testbar sein.
- **Entscheidung:** Jeder Context ist ein Python-Package; was ein Context von außen braucht, steht als `Protocol` in seiner eigenen Domäne und wird per Konstruktor übergeben.
- **Begründung:** Die Domäne kommt ohne Framework aus und lässt sich mit Test-Doubles testen; über die Schnittstelle erfährt die Stimmabgabe nur ja oder nein.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** E10a: gebaut für `identity` und `stimmabgabe` (Ports `WahlberechtigungPruefer`, `AbstimmungsInfo`, `StimmzettelRepository`). E10b: `abstimmung` und `auswertung` fehlen. Die Schichten sind nicht wie geplant angelegt ([W1](OffenePunkte.md#widersprüche)).
- **Quelle:** [Übung 3, Vorgehen][u3vor], [Übung 3, Paketstruktur][u3pak], [Übung 3, Schnittstellen][u3ifc]

### E11 – Zeit als Parameter

- **Kontext:** Fristen müssen testbar sein.
- **Entscheidung:** Zeit kommt als Parameter `jetzt` herein, das Aggregate liest die Uhr nicht selbst.
- **Begründung:** „Sonst ließen sich Fristen nicht testen“ (Übung 3).
- **Verworfene Alternativen:** Aggregate liest die Uhr selbst
- **Folgen:** Umgesetzt in `Stimmzettel` und `StimmabgabeService`; `jetzt` braucht eine Zeitzone ([A16](#abweichungen-a1a17), R2).
- **Quelle:** [Übung 3, Vorgehen][u3vor]

### E12 – Kleiner Shared Kernel

- **Kontext:** IDs und Event-Basis werden von mehreren Contexts gebraucht, `identity` und `abstimmung` sollen sich nicht gegenseitig importieren.
- **Entscheidung:** Package `shared` mit IDs und `DomainEvent`. In `shared` liegen nur IDs, die eine Context-Grenze überqueren, und die Events, die zwischen Contexts ausgetauscht werden.
- **Begründung:** Vermeidet zyklische Abhängigkeiten; was nur ein Context nutzt, gehört dorthin ([A8](#abweichungen-a1a17)).
- **Verworfene Alternativen:** `StimmzettelId` in `shared` (A8)
- **Folgen:** Die Integration-Events fehlen noch ([V3b](#v3--interne-events-und-integration-events)).
- **Quelle:** [Übung 3, Context Map][u3cm], [Übung 4, Entwicklungsreihenfolge][u4seq]

### E13 – Zuerst In-Memory-Repositories

- **Kontext:** Persistenz wird in späteren Übungen behandelt.
- **Entscheidung:** Das Repository ist ein Port (`Protocol`), die erste Umsetzung liegt im Speicher.
- **Begründung:** Aus Sicht der Domäne ist ein Repository eine Sammlung von Aggregates; ob eine Datenbank dahintersteckt, weiß sie nicht. Übung 5 (Hinweise) verlangt weiterhin ein In-Memory-Repository.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** E13a: `InMemoryStimmzettelRepository` gebaut, lineare Suche, ohne Unique-Constraint, Daten bleiben nur im Prozess erhalten. E13b: Datenbank mit `UNIQUE(abstimmung_id, waehler_token)` und weiteren Constraints nicht gebaut; solange sind parallele Doppelabgaben möglich (Race Condition zwischen Prüfen und Speichern, im Code als Grenze markiert).
- **Quelle:** [Übung 3, Repositories][u3rep], [Übung 5, Hinweise][u5sheet], [Adapter-Code](../../src/modernesoftwarentwicklungws26/stimmabgabe/infrastructure/in_memory_stimmzettel_repository.py)

### E14 – Einladungscode mit 12 Zeichen Crockford-Base32

- **Kontext:** Übung 3 fordert „feste Länge, zufällig erzeugt“, ohne Länge und Zeichensatz festzulegen.
- **Entscheidung:** 12 Zeichen aus Crockford-Base32 (ohne I, L, O, U), erzeugt mit `secrets`.
- **Begründung:** 32¹² ≈ 1,15 · 10¹⁸ Kombinationen, keine verwechselbaren Zeichen; `random` wäre vorhersagbar.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** Umgesetzt als `EinladungscodeWert`; ein `Einladungscode`-Aggregate mit Ablaufdatum gibt es nicht.
- **Quelle:** [Übung 4, Aufgabe 2][u4t2], [value_objects.py](../../src/modernesoftwarentwicklungws26/identity/domain/model/value_objects.py)

### E15 – HTML-Prototypen für die Oberfläche

- **Kontext:** Übung 5, Aufgabe 4 verlangt eine einfache Oberfläche mit Anbindung der Backend-Funktionen.
- **Entscheidung:** Zwei statische HTML-Seiten (Übersicht mit Login, Abstimmungsdetails) ohne Framework.
- **Begründung:** Begründung nicht dokumentiert.
- **Verworfene Alternativen:** nicht dokumentiert
- **Folgen:** Keine Anbindung: Die drei `fetch`-Aufrufe in `Abstimmung.html` sind auskommentiert, die Daten sind Demo-Daten. Abweichungen vom Domänenmodell: [W6](OffenePunkte.md#widersprüche).
- **Quelle:** [Übung 5 auf uebung5][u5sheet], [Abstimmung.html][u5-abst], [ÜbersichtAbstimmungen+Login.html][u5-ueb]

### E16 – Datensparsamkeit beim Melderegister

- **Kontext:** Hotspot „Welche Meldedaten speichern wir?“
- **Entscheidung:** Dauerhaft gespeichert werden nur `MeldeId`s im Wählerverzeichnis. Name und Adresse werden nur für den Druck der Einladungsbriefe weitergegeben.
- **Begründung:** Datensparsamkeit (Übung 3).
- **Verworfene Alternativen:** nicht dokumentiert (Name und Adresse werden laut Entwurf nicht gespeichert)
- **Folgen:** Vom Entwurf abhängig sind `Waehlerverzeichnis` und `Melderegister`, beide fehlen.
- **Quelle:** [Übung 3, Schnittstellen][u3ifc]

### E17 – Deployment-Plattform

- **Kontext:** Übung 2 verlangt Überlegungen, wo die Anwendung künftig laufen könnte.
- **Entscheidung:** Keine. Übung 2 vergleicht PaaS (Render, Railway, PythonAnywhere, Fly.io), VPS (z. B. Hetzner, IONOS) mit Docker und Self-Hosting; GitHub Pages wurde ausgeschlossen, weil es nur statische Inhalte ausliefert.
- **Begründung:** Der Ausschluss von GitHub Pages ist dokumentiert; eine Entscheidung zwischen den übrigen Optionen nicht.
- **Verworfene Alternativen:** GitHub Pages (für die Anwendung)
- **Folgen:** Die Überlegungen beziehen sich teils auf das zurückgenommene Django-Setup (E3).
- **Quelle:** [Übung 2, Deployment-Konzepte][u2dep]

## Kleinere Festlegungen E18–E26

| ID | Festlegung | Begründung | Status | Branch | Quelle |
|---|---|---|---|---|---|
| E18 | Testverzeichnisse spiegeln die Struktur von `src` | Begründung nicht dokumentiert | `umgesetzt (main)` | main | Commit [`d24d8a6`][c-tests] |
| E19 | Fachregeln melden `ValueError`, keine eigenen Exception-Klassen | Jeder Negativtest schaltet genau eine Bedingung ab, daher reicht `ValueError` | `umgesetzt (main)` | main | [Übung 4, Zyklus 6][u4zyk] |
| E20 | Einladungscode wird im Code nicht per Test auf `secrets` geprüft | Test wäre an die Implementierung gekoppelt, gehört ins Review | `umgesetzt (main)` | main | [Übung 4, Zyklus 6][u4zyk] |
| E21 | `Abstimmungsoption` ist Entity, `Ergebnis` ist ein Read Model | Stimmzettel verweisen dauerhaft auf die Option; `Ergebnis` schützt keine Regeln | `entworfen, nicht gebaut` | – | [Übung 3, Aggregates](../Uebung3.md#aggregates) |
| E22 | Admins stimmen nie ab und brauchen keinen Einladungscode | Begründung nicht dokumentiert | `entworfen, nicht gebaut` | – | [Übung 3, Aggregates](../Uebung3.md#aggregates) |
| E23 | `MeldeId` wird ohne eigenes Formatmuster geprüft | Format bestimmt ein externes System; ein erfundenes Muster könnte echte Einträge ablehnen | `umgesetzt (main)` | main | [Übung 4, Nachtrag][u4meld] |
| E24 | Feature-Branches und Pull Requests nach `main` (PR #1 bis #7 in der Historie) | Pipeline läuft bei jedem Push und PR, das Ergebnis steht im PR | `umgesetzt (main)` | main | [Übung 2, Kap. 5][u2pr] |
| E25 | Test vor Code (TDD). Die Historie belegt es für die ersten Value Objects von `identity` ([`6aef3fb`][c-tdd1] vor [`38ff58b`][c-tdd2]); bei `stimmabgabe` liegen Tests und Code in denselben Commits | Jede Invariante soll mindestens einen Test des verbotenen Falls haben (Übung 3) | `umgesetzt (main)` | main | [Übung 3, Vorgehen][u3vor], [Übung 4][u4zyk] |
| E26 | Deutsche Fachbegriffe als Bezeichner ohne Umlaute, Methoden in snake_case | snake_case folgt PEP 8; sonst Begründung nicht dokumentiert | `umgesetzt (main)` | main | [Übung 3, Services](../Uebung3.md#services), [Übung 3, Kap. 6](../Uebung3.md#das-domänenmodell-im-code) |

[u2ci]: ../Uebung2.md#1-einführung-in-cicd
[u2pr]: ../Uebung2.md#5-branching-und-pull-requests-in-verbindung-mit-cicd
[u2dep]: ../Uebung2.md#4-deployment-konzepte
[u3bes]: ../Uebung3.md#besonderheiten
[u3cm]: ../Uebung3.md#context-map
[u3ifc]: ../Uebung3.md#schnittstellen-zwischen-den-contexts
[u3pak]: ../Uebung3.md#paketstruktur-beispiel-benutzerverwaltung
[u3rep]: ../Uebung3.md#repositories
[u3tok]: ../Uebung3.md#offener-punkt-erzeugung-des-waehlertoken
[u3vor]: ../Uebung3.md#vorgehen
[u4a]: ../Uebung4.md#abweichungen-von-der-vorgabe
[u4ev]: ../Uebung4.md#die-wichtigsten-domain-events
[u4meld]: ../Uebung4.md#nachtrag-meldeid
[u4py]: ../Uebung4.md#anpassung-auf-python
[u4r]: ../Uebung4.md#4-tests-erweiterung-und-refaktorisierung-tdd-schritt-3
[u4s]: ../Uebung4.md#a-schwachstellen-die-das-llm-gefunden-hat
[u4s7]: ../Uebung4.md#b-c-verbesserungsvorschläge-des-llm-und-unsere-bewertung
[u4seq]: ../Uebung4.md#angepasste-entwicklungsreihenfolge
[u4t2]: ../Uebung4.md#vom-llm-vorgeschlagene-testfälle-auszug
[u4v]: ../Uebung4.md#b-c-verbesserungsvorschläge-des-llm-und-unsere-bewertung
[u4va]: ../Uebung4.md#implementierungsvarianten
[u4zyk]: ../Uebung4.md#tdd-zyklen
[u4-5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/documentation/Uebung4.md#L378-L389
[u4-pyproject]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/pyproject.toml#L38-L87
[u5sheet]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/Uebung5.md
[u5-abst]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/Abstimmung.html
[u5-ueb]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/%C3%9CbersichtAbstimmungen%2BLogin.html
[c-py]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/a5fb2ae3f71e348e9d4fc4bf0a4cb07178a31ddf
[c-django]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/8e97ba62bb3b59fff9a44d4dbbf58e9f506b5360
[c-revert]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6437af2832c4f6a2c9b9650b126cdd7b5787f704
[c-min]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/4fe272c30f8c7ae3daf1f094398d2505e7ec34b8
[c-tdd1]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6aef3fb3877af356c3a488e4db3811453b56d393
[c-tdd2]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/38ff58be702c9cf2b2d36fe7083c9839a1ce1709
[c-tests]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/d24d8a6a6ba3b52e56676f584412f24cb256c666
