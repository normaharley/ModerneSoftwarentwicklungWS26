# Projektdokumentation eVote

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01

Mit eVote sollen Bürgerinnen und Bürger online über städtische Themen abstimmen können. Fertig ist davon bisher der Kern: eine Stimme abgeben und ändern, höchstens eine pro Person, ohne dass am Stimmzettel steht, von wem sie kommt. Drumherum fehlt noch viel, zum Beispiel die Verwaltung der Abstimmungen, die Auswertung und die Oberfläche.

Diese Dokumentation erklärt dem Team und der Lehrperson, was schon gebaut ist, warum wir es so gebaut haben und worin sich unsere Branches unterscheiden. Die ausführlichen Herleitungen stehen weiter in [Übung 2](../Uebung2.md), [Übung 3](../Uebung3.md) und [Übung 4](../Uebung4.md).

## Wo steht was?

- [Architektur](Architektur.md): wie das System aufgeteilt ist und welchen Weg eine Stimme nimmt
- [Implementierung](Implementierung.md): welche Klassen es gibt, was sie sicherstellen, Tests und CI
- [Entscheidungen](Entscheidungen.md): was wir entschieden haben, warum, und ob es schon gebaut ist
- [Branches](Branches.md): was auf welchem Branch liegt und was ein Merge brächte
- [Offene Punkte](OffenePunkte.md): was noch zu klären ist, wo sich Dokumente widersprechen, welche Risiken bleiben

Wer wenig Zeit hat, liest die Architektur und danach die offenen Punkte.

## Stand der Branches

| Branch | Commit | Datum | Was liegt dort? |
|---|---|---|---|
| `main` | `6bf46b3` | 2026-11-24 | Shared Kernel, Value Objects von `identity`, Core `stimmabgabe` (Übung 4, Aufgaben 1–4) |
| `uebung4` | `4a67b44` | 2026-11-25 | Zusätzlich mypy, import-linter und die Reflexion (Aufgaben 5 und 6), gleicher Code in `src/` |
| `uebung5` | `d3547d3` | 2026-11-27 | Aufgabenblatt zu Übung 5 und zwei HTML-Prototypen, ohne den Code aus Übung 4 |

## Schnellstart

Du brauchst nur [uv](https://docs.astral.sh/uv/).

```bash
uv sync         # einmalig: Abhängigkeiten installieren
uv run pytest   # Tests ausführen
make check      # alles prüfen, was auch die CI prüft
```

Zum Anklicken gibt es noch nichts: `uv run modernesoftwarentwicklungws26` gibt nur eine Begrüßung aus.

## Was bedeutet welcher Status?

Beschlossen heißt bei uns nicht gebaut. Deshalb hat jede Entscheidung genau einen Status. Ist nur ein Teil gebaut, teilen wir sie auf (a, b, …).

| Status | Heißt |
|---|---|
| `umgesetzt (main)` | steht auf `main` im Code oder in der Konfiguration |
| `umgesetzt (nur uebung4)` | gibt es bisher nur auf `uebung4` |
| `umgesetzt (nur uebung5)` | gibt es bisher nur auf `uebung5` |
| `Prototyp (nur uebung5)` | zum Anschauen, nicht mit dem Code verbunden |
| `entworfen, nicht gebaut` | aufgeschrieben, aber auf keinem der drei Branches im Code |
| `offen` | noch nicht entschieden oder noch nicht nachgezogen |
| `verworfen` | haben wir abgelehnt |
| `überholt` | galt früher, wurde ersetzt |

## Begriffe

- **Bounded Context:** ein fachlich abgegrenzter Bereich mit eigenem Modell, bei uns ein Python-Package. Der **Core** ist der wichtigste davon.
- **Shared Kernel:** die wenigen Typen, die mehrere Contexts gemeinsam nutzen (`shared`).
- **Value Object:** ein unveränderlicher Wert, der sich beim Erzeugen selbst prüft, etwa eine E-Mail-Adresse.
- **Aggregate (Root):** Objekte, die zusammen gespeichert werden. Nur die Root wird von außen angesprochen und wacht über die Regeln (**Invarianten**).
- **Port und Adapter:** die Schnittstelle, die ein Context braucht, und der Code, der sie erfüllt. Ports sind bei uns ein `Protocol`: Es reicht, passende Methoden zu haben, erben muss man nicht.
- **Repository:** speichert und lädt Aggregates.
- **ACL (Anti-Corruption Layer):** hält ein fremdes Modell vom eigenen fern.
- **Open Host Service, Published Language:** was ein Context anderen offiziell anbietet, und die Begriffe dafür.
- **Domain-Event:** etwas, das fachlich passiert ist. *Interne* Events bleiben im Context, *Integration-Events* lösen in einem anderen etwas aus.
- **Melderegister, `MeldeId`:** das externe Register der Gemeldeten und die Kennung eines Eintrags darin.
- **Wählerverzeichnis, Stichtag:** die Liste der Wahlberechtigten einer Abstimmung und der Tag, zu dem sie erstellt wird.
- **`WaehlerToken`:** Pseudonym einer Person für genau eine Abstimmung, berechnet per **HMAC**, also als Prüfsumme mit geheimem Schlüssel.
- **Test-Double:** Ersatzobjekt, das im Test einen fehlenden Teil spielt.

## Pflege

Jede Information hat genau einen Ort, alles andere verlinkt darauf:

- Neue Klasse oder neuer Test: Implementierung
- Neuer Context, neue Schnittstelle, neues Event: Architektur
- Neue Entscheidung: Entscheidungen, mit der nächsten freien E-Nummer. Alte Nummern vergeben wir nicht neu.
- Neuer Commit auf einem Branch: Branches und die Tabelle oben
- Neue Frage, neuer Widerspruch, neues Risiko: Offene Punkte

Aufgeschrieben wird nur, was sich belegen lässt. Kennen wir den Grund nicht, steht dort „Begründung nicht dokumentiert“. Namen und E-Mail-Adressen lassen wir weg. Dateien auf `main` verlinken wir relativ, Dateien anderer Branches als GitHub-Permalink mit vollem Commit-SHA.

**Nach einem Merge nach `main`:**

1. `git fetch`, dann `uv sync --locked` und `make check` auf dem neuen Stand laufen lassen.
2. Die „Stand“-Zeile in allen sechs Dateien, die Tabelle oben und die [Prüfläufe](Implementierung.md#prüfläufe) aktualisieren.
3. Statuswerte anpassen, zum Beispiel von `umgesetzt (nur uebung4)` auf `umgesetzt (main)`.
4. Permalinks auf Dateien, die jetzt auf `main` liegen, durch relative Links ersetzen.
5. Erledigte offene Punkte abhaken.
