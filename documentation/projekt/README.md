# Projektdokumentation eVote

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01

## Zweck

eVote ist ein Online-Abstimmungssystem für Bürgerbefragungen (Anforderungen: [README des Projekts](../../README.md#funktionale-anforderungen)). Diese Dokumentation beschreibt, was davon gebaut ist, welche Entscheidungen warum getroffen wurden und wie sich `main`, `uebung4` und `uebung5` unterscheiden. Sie richtet sich an das Team und die Lehrperson. Die Übungsdokumente ([Übung 2](../Uebung2.md), [3](../Uebung3.md), [4](../Uebung4.md)) bleiben die Quelle für Herleitungen; hier wird verlinkt statt kopiert.

Es gilt:

- Dokumentiert wird nur, was Code, Dokumente oder Git-Historie belegen. Fehlt ein Grund, steht dort „Begründung nicht dokumentiert“.
- Angenommen heißt nicht gebaut. Jede Funktion und jede Entscheidung trägt genau einen [Statuswert](#statuswerte); teilweise gebaute Entscheidungen sind in Teile (a, b, …) zerlegt.
- Jeder Fakt hat einen Ort (siehe [Pflege](#pflege)).

## Lesereihenfolge

| # | Datei | Beantwortet |
|---|---|---|
| 1 | README.md (diese Datei) | Worum geht es, welcher Stand gilt, wie pflegen wir die Dokumentation? |
| 2 | [Architektur.md](Architektur.md) | Wie ist das System geschnitten, und welchen Weg nimmt eine Stimme? |
| 3 | [Implementierung.md](Implementierung.md) | Welche Klassen gibt es, was sichern sie zu, welche Tests belegen es? |
| 4 | [Entscheidungen.md](Entscheidungen.md) | Was wurde warum entschieden, und ist es gebaut? |
| 5 | [Branches.md](Branches.md) | Was liegt auf welchem Branch, und was brächte ein Merge? |
| 6 | [OffenePunkte.md](OffenePunkte.md) | Was ist offen, widersprüchlich oder riskant? |

Für einen schnellen Überblick reichen 1, 2 und 6.

## Stand der Branches

| Branch | Commit | Datum | Gegenüber `main` | Inhalt | Details |
|---|---|---|---|---|---|
| `main` | `6bf46b3` | 2026-11-24 | – | Shared Kernel, Value Objects von `identity`, Core `stimmabgabe`; Übung 4, Aufgaben 1–4 | [main](Branches.md#main) |
| `uebung4` | `4a67b44` | 2026-11-25 | 2 voraus, 2 zurück | Übung 4, Aufgaben 5 und 6: mypy, import-linter, CI, typisierte Tests, Reflexion; `src/` unverändert | [uebung4](Branches.md#uebung4) |
| `uebung5` | `d3547d3` | 2026-11-27 | 2 voraus, 14 zurück | Aufgabenblatt Übung 5 und zwei HTML-Prototypen; kein Code | [uebung5](Branches.md#uebung5) |

Testzahlen und Prüfergebnisse je Branch: [Implementierung, Prüfläufe](Implementierung.md#prüfläufe).

## Schnellstart

Voraussetzung ist [uv](https://docs.astral.sh/uv/). Alle Befehle: [README des Projekts](../../README.md#schnellstart).

```bash
uv sync         # Abhängigkeiten installieren
uv run pytest   # Tests ausführen
make check      # alle Prüfungen der CI
```

`uv run modernesoftwarentwicklungws26` gibt bisher nur eine Begrüßung aus (offener Punkt [R4](Entscheidungen.md#r4--main-aus-der-projektvorlage)). Eine Oberfläche oder HTTP-Schnittstelle gibt es nicht.

Dateien anderer Branches lassen sich ohne Branchwechsel lesen:

```bash
git show origin/uebung5:documentation/Uebung5.md
git diff main...origin/uebung4
```

## Begriffe

| Begriff | Bedeutung im Projekt |
|---|---|
| Bounded Context | Fachlich abgegrenzter Bereich mit eigenem Modell; bei uns ein Python-Package |
| Core / Supporting / Generic | Art der Subdomain: Kern des Nutzens / nötig, aber einfach / Standardproblem |
| Context Map | Übersicht, welche Contexts voneinander abhängen; U (Upstream) liefert, D (Downstream) nutzt |
| Shared Kernel | Kleiner, gemeinsam genutzter Teil (`shared`) |
| Value Object | Unveränderliches Objekt ohne Identität, das sich beim Erzeugen selbst prüft |
| Aggregate, Aggregate Root | Objekte, die gemeinsam geladen und gespeichert werden; nur die Root wird von außen angesprochen und schützt die Invarianten |
| Invariante | Regel, die immer gelten muss |
| Domain Service | Fachlogik, die zu keinem einzelnen Aggregate gehört |
| Repository | Speichert und lädt Aggregates |
| Port / Adapter | Schnittstelle in der Domäne / ihre technische Umsetzung |
| `Protocol` | Python-Schnittstelle (`typing.Protocol`); eine Klasse erfüllt sie ohne Vererbung, allein durch passende Methoden |
| ACL (Anti-Corruption Layer) | Schicht, die ein fremdes Modell vom eigenen fernhält |
| Open Host Service, Published Language | Öffentlich angebotene Schnittstelle bzw. gemeinsame Sprache zwischen Contexts |
| Domain-Event | Fachliches Ereignis. *Intern* bleibt im Context, ein *Integration-Event* stößt einen anderen Context an |
| Stichtag, Wählerverzeichnis | Zeitpunkt, zu dem feststeht, wer bei einer Abstimmung wahlberechtigt ist / die dazu erstellte Liste |
| `MeldeId` | Kennung eines Eintrags im Melderegister |
| Einladungscode | Per Post versandter Code, mit dem sich eine Person einmalig verifiziert |
| `WaehlerToken` | Pseudonym einer Person für genau eine Abstimmung, abgeleitet per HMAC |
| HMAC | Prüfsumme über eine Nachricht mit geheimem Schlüssel; ohne Schlüssel nicht nachrechenbar |
| TDD, Test-Double | Test vor Code / Ersatzobjekt für eine fremde Abhängigkeit im Test |

## Statuswerte

| Status | Bedeutung |
|---|---|
| `umgesetzt (main)` | Im Code oder in der Konfiguration von `main` vorhanden |
| `umgesetzt (nur uebung4)` | Nur auf `uebung4` vorhanden |
| `Prototyp (nur uebung5)` | Anschauungsmaterial auf `uebung5`, ohne Anbindung an den Code |
| `entworfen, nicht gebaut` | In einem Dokument festgelegt, auf keinem Branch im Code |
| `offen` | Noch nicht entschieden, oder beschlossene Nacharbeit fehlt |
| `verworfen` | Vorschlag wurde abgelehnt |
| `überholt` | Galt früher, wurde durch etwas anderes ersetzt |

## Pflege

**Ein Fakt, ein Ort.** Andere Dateien verlinken darauf:

| Fakt | Ort |
|---|---|
| Commit und Datum der Branches | [Statustabelle](#stand-der-branches) |
| Commits, Änderungen und offene Aufgaben je Branch | [Branches.md](Branches.md) |
| Testzahlen, Prüfergebnisse, Werkzeuge, CI | [Implementierung.md](Implementierung.md) |
| Contexts, Abhängigkeiten, Events, Schnittstellen | [Architektur.md](Architektur.md) |
| Entscheidungen, Begründungen, Status | [Entscheidungen.md](Entscheidungen.md) |
| Schwächen, Widersprüche, Risiken, Fragen | [OffenePunkte.md](OffenePunkte.md) |

**Was ändere ich wo?**

| Änderung | Anpassen |
|---|---|
| Neue oder geänderte Klasse | Implementierung (Paket, Invarianten, Tests); bei neuer Schnittstelle oder neuem Event auch Architektur |
| Neuer Context | Architektur (Context Map, Tabelle), Implementierung, Eintrag unter „Nicht gebaute Contexts“ in OffenePunkte entfernen |
| Neue Entscheidung | Entscheidungen: Indexzeile und Abschnitt mit nächster freier E-Nummer. IDs werden nie wiederverwendet |
| Entscheidung gebaut oder verworfen | Status in der Indexzeile ändern, Folgen im Abschnitt anpassen; nur teilweise gebaut heißt aufteilen |
| Neuer Commit auf einem Branch | Branches und Statustabelle |
| Neue oder geklärte Lücke, Widerspruch, Risiko | OffenePunkte; Geklärtes mit Commit als erledigt markieren |
| Neues Übungsblatt | Lesereihenfolge nicht ändern; Fakten in die passenden Dateien, Blatt verlinken |

Personennamen und E-Mail-Adressen gehören nicht in diese Dateien.

**Links:** Dateien, die auf `main` liegen und dort gleich sind, werden relativ verlinkt. Dateien, die nur auf einem anderen Branch liegen oder dort anders aussehen, bekommen einen GitHub-Permalink mit vollem Commit-SHA; ein relativer Link würde auf `main` ins Leere zeigen.

**Nach einem Merge nach `main`:**

1. `git fetch` ausführen und die neuen SHAs der Branches notieren.
2. Prüfen, und zwar außerhalb des Arbeitsverzeichnisses, damit keine Dateien im Repository entstehen:

   ```bash
   mkdir /pfad/ausserhalb/main
   git archive <sha> | tar -x -C /pfad/ausserhalb/main
   cd /pfad/ausserhalb/main && uv sync --locked && make check
   ```

3. Die Zeile „Stand“ am Anfang aller sechs Dateien aktualisieren.
4. Statustabelle (hier) und [Prüfläufe](Implementierung.md#prüfläufe) mit den neuen Ergebnissen aktualisieren.
5. In Entscheidungen und Architektur `umgesetzt (nur uebung4)` auf `umgesetzt (main)` setzen, soweit der Merge das belegt, und Permalinks auf Dateien, die jetzt auf `main` liegen, durch relative Links ersetzen.
6. In Branches den Abschnitt des gemergten Branches auf den Merge-Commit kürzen.
7. In OffenePunkte Erledigtes markieren und neue Widersprüche aufnehmen.
8. Alle Links und IDs prüfen; bei Permalinks zusätzlich `git cat-file -e <sha>:<pfad>`.
