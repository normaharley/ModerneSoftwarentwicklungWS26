# Branches

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Statuswerte und Begriffe: [README](README.md#statuswerte).

**Vergleichsregel:** Branches immer mit drei Punkten vergleichen: `git diff main...origin/<branch>` (Änderungen seit dem gemeinsamen Vorfahren). Mit zwei Punkten sähe es so aus, als lösche `uebung5` den gesamten Domänencode, weil `uebung5` vor der Übung-4-Implementierung abgezweigt ist (gemeinsamer Vorfahre [`e8d9005`][c-e8d9005]).

Testzahlen und Prüfergebnisse: [Implementierung, Prüfläufe](Implementierung.md#prüfläufe).

## main

**Stand:** [`6bf46b3`][c-main] (2026-11-24). Enthält `shared`, die Value Objects von `identity` und den Core `stimmabgabe` (Übung 4, Aufgaben 1 bis 4), die Dokumente Übung 2, 3, 4 und `Requirements.md` sowie CI und Werkzeuge ohne mypy und import-linter.

**Änderungen gegenüber main:** entfällt.

**Verlauf (Merges und wichtige Commits):**

| Commit | Datum | Inhalt |
|---|---|---|
| [`0d59090`][c-init] | 2026-09-23 | Erster Commit |
| [`23b32c1`][c-pr2], [`b61bceb`][c-pr1] | 2026-10-19 | PR #2 und #1: Git-Handout, Anforderungen in der README |
| [`8e97ba6`][c-django] | 2026-10-20 | PR #3: Django-Setup mit CI (später zurückgenommen, [E3](Entscheidungen.md#e3--rücknahme-des-django-setups)) |
| [`f3c7897`][c-pr4] | 2026-10-23 | PR #4: kleine Änderung an `.gitignore` und Übung 2 |
| [`6437af2`][c-revert] | 2026-10-23 | Rücknahme von PR #3 |
| [`1e3b451`][c-pr5] | 2026-11-04 | PR #5: minimales Python-Setup mit CI |
| [`e8d9005`][c-e8d9005] | 2026-11-24 | PR #6: Übung 3 (Architektur) |
| [`6bf46b3`][c-main] | 2026-11-24 | PR #7: Übung 4, Aufgaben 1 bis 4 (Code und Tests) |

Die Commits der Übung 4 selbst (2026-11-17/18, u. a. [`145eb67`][c-core] Core `stimmabgabe` und Refactoring) kamen mit PR #7 auf `main`. Zwei ältere Remote-Branches sind vollständig in `main` enthalten und hier nicht aufgeführt.

**Offene Aufgaben:**

- Übung 4, Aufgaben 5 und 6 sind in [Uebung4.md](../Uebung4.md#5-modularität-und-testbarkeit-via-cicd-sicherstellen) nicht abgehakt; die Bearbeitung liegt nur auf `uebung4`.
- Übung 4, Aufgabe 3: Das Kontrollkästchen „Kritische Qualitätsprüfung“ ist nicht abgehakt (auch auf `uebung4` nicht).
- [OffenePunkte](OffenePunkte.md) führt offene Entscheidungen, Schwächen und Widersprüche.

**Was ein Merge bewirkt:** entfällt.

## uebung4

**Stand:** [`4a67b44`][c-ue4] (2026-11-25), 2 Commits vor und 2 hinter `main`. Gemeinsamer Vorfahre [`5b29a49`][c-base]. Die zwei Commits hinter `main` sind Merge-Commits, deren Inhalt auf `uebung4` schon vorhanden ist: Der Baum von `main` `6bf46b3` ist identisch mit dem des Vorfahren `5b29a49`.

**Commits:**

| Commit | Datum | Inhalt |
|---|---|---|
| [`b399d34`][c-t5] | 2026-11-25 | Übung 4, Aufgabe 5: mypy, import-linter, CI, typisierte Tests |
| [`4a67b44`][c-ue4] | 2026-11-25 | Übung 4, Aufgabe 6: Reflexion (Text) |

**Änderungen gegenüber main** (`git diff main...origin/uebung4`; `src/` unverändert):

| Datei | Änderung |
|---|---|
| [`.github/workflows/ci.yml`][u4-ci] | Job `lint`: Schritte für mypy und import-linter |
| [`Makefile`][u4-make] | `make check` um mypy und import-linter erweitert |
| [`pyproject.toml`][u4-py] | Abhängigkeiten `mypy`, `import-linter`; Konfiguration `[tool.mypy]` (strict) und 4 import-linter-Verträge |
| `uv.lock` | neue Abhängigkeiten |
| [`.gitignore`][u4-ign] | `.mypy_cache/`, `.import_linter_cache/` |
| [`README.md`][u4-readme] | Beschreibung von `make check` |
| [`documentation/Uebung4.md`][u4-doc] | Bearbeitung von Aufgabe 5 und 6, Kontrollkästchen abgehakt |
| [`tests/shared/test_ids.py`][u4-ids], [`tests/test_main.py`][u4-main] | Typannotationen für `mypy --strict` |

**Offene Aufgaben:**

- Das Kästchen „Kritische Qualitätsprüfung“ (Aufgabe 3) ist auch hier offen.
- Aufgabe 5a behauptet Schichten `application` in jedem Context, die es nicht gibt ([W1](OffenePunkte.md#widersprüche)).
- Die zwei Commits seit `5b29a49` sind noch nicht nach `main` gemergt.

**Was ein Merge nach `main` brächte:** mypy `--strict` und import-linter in CI und `make check` sowie die Bearbeitung von Aufgabe 5 und 6. Keine Änderung an `src/`, damit keine fachliche Änderung. Da der Baum von `main` mit dem gemeinsamen Vorfahren übereinstimmt, besteht der Merge inhaltlich genau aus den oben aufgeführten Dateien. Ein Merge wurde nicht ausgeführt. Danach gelten alle Punkte mit `umgesetzt (nur uebung4)` als `umgesetzt (main)` (siehe [Pflege](README.md#pflege)).

## uebung5

**Stand:** [`d3547d3`][c-ue5] (2026-11-27), 2 Commits vor und 14 hinter `main`. Gemeinsamer Vorfahre [`e8d9005`][c-e8d9005], also vor der Übung-4-Implementierung; `src/` besteht dort nur aus `main()`.

**Commits:**

| Commit | Datum | Inhalt |
|---|---|---|
| [`cd30d4a`][c-sheet] | 2026-11-24 | Aufgabenblatt Übung 5 |
| [`d3547d3`][c-ue5] | 2026-11-27 | Zwei HTML-Prototypen |

**Änderungen gegenüber main** (`git diff main...origin/uebung5`): drei neue Dateien, alle unter `documentation/`:

| Datei | Inhalt |
|---|---|
| [`documentation/Uebung5.md`][u5-sheet] | Aufgabenblatt: Metriken, Test Coverage, technische Schulden, Oberfläche, Reflexion |
| [`documentation/HTML Prototypes/ÜbersichtAbstimmungen+Login.html`][u5-ueb] | Übersicht mit Suche, Statusfilter und Login-Dialog, Demo-Daten im HTML |
| [`documentation/HTML Prototypes/Abstimmung.html`][u5-abst] | Detailseite mit Stimmabgabe (Ja, Nein, Enthaltung), Demo-Daten im JavaScript |

Die Prototypen haben keine Verbindung zum Code: Es gibt keine HTTP-Schnittstelle, und die drei `fetch`-Aufrufe in `Abstimmung.html` (Z. 770, 785, 1032) sind auskommentiert. Login und Stimmabgabe sind simuliert, die Anmeldung prüft keine Zugangsdaten. Abweichungen vom Domänenmodell: [W6](OffenePunkte.md#widersprüche).

**Offene Aufgaben (Übung 5):**

| Aufgabe | Stand auf `uebung5` |
|---|---|
| 1 Metriken | keine Bearbeitung auf dem Branch; keine Metrikergebnisse, `src/` und `tests/` seit dem Vorfahren unverändert |
| 2 Test Coverage | keine Bearbeitung auf dem Branch |
| 3 Technische Schulden | keine Bearbeitung auf dem Branch |
| 4 Oberfläche | nur Prototypen ohne Backend-Anbindung |
| 5 Reflexion | keine Bearbeitung auf dem Branch |

**Was ein Merge nach `main` brächte:** nur die drei Dateien; `src/`, `tests/` und Werkzeuge bleiben unverändert. Ein Merge wurde nicht ausgeführt. Ein Merge macht die Prototypen nicht zu `umgesetzt (main)`, weil die Anbindung fehlt. Welchen Status sie dann tragen, ist offen ([F14](OffenePunkte.md#offene-entscheidungen)). Permalinks auf die drei Dateien werden durch relative Links ersetzt.

[c-init]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/0d59090bce604e380bc0ff2f11325bf7c0cbbd29
[c-pr1]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/b61bceba5f8cb00a1f197af8884cab7564f8839c
[c-pr2]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/23b32c1b7d02219710d977e90c21e9f9384b324b
[c-pr4]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/f3c78977b06670bb1245f5a69c0a4e90447e0ff5
[c-pr5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/1e3b4515a07327d3b6c3f50c07e8deb5e1d6af5d
[c-django]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/8e97ba62bb3b59fff9a44d4dbbf58e9f506b5360
[c-revert]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6437af2832c4f6a2c9b9650b126cdd7b5787f704
[c-e8d9005]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/e8d90053e453b06255d628b04f9777520eec799d
[c-main]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6bf46b353c9e1f5d9c9bb6015dcdf60c73bad0d1
[c-core]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/145eb67c9b94b91bc3f2331e79d09141cd13a0e4
[c-base]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/5b29a49d1323a84d363ec78cd96294385f9a5227
[c-t5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/b399d344c65d0a5fa5d6152e80bd11012a743065
[c-ue4]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/4a67b445d899c81fc182a36162fed16e9234419d
[c-sheet]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/cd30d4a3b5286ac38b0a352676d0e76001fcb84d
[c-ue5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/d3547d328983de7d8d21188239cd2b8e78a61346
[u4-ci]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/.github/workflows/ci.yml#L20-L24
[u4-make]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/Makefile
[u4-py]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/pyproject.toml#L18-L87
[u4-ign]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/.gitignore
[u4-readme]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/README.md
[u4-doc]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/documentation/Uebung4.md#L369-L420
[u4-ids]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/tests/shared/test_ids.py
[u4-main]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/tests/test_main.py
[u5-sheet]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/Uebung5.md
[u5-ueb]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/%C3%9CbersichtAbstimmungen%2BLogin.html
[u5-abst]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/Abstimmung.html
