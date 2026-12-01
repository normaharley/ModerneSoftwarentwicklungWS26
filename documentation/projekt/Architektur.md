# Architektur

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Statuswerte und Begriffe: [README](README.md#statuswerte). `src/` ist auf `main` und `uebung4` identisch; `uebung5` enthält noch den Stand vor der Implementierung aus Übung 4 (siehe [Branches](Branches.md)).

## Überblick

eVote ist nach Domain-Driven Design (DDD) in **Bounded Contexts** geschnitten: fachlich abgegrenzte Bereiche mit eigenem Modell, je ein Python-Package. Innerhalb eines Contexts gibt es Schichten: `domain` (Fachregeln, ohne Framework), `application` (Abläufe) und `infrastructure` (Technik, z. B. Speicher). Gebaut ist bisher nur ein Teil davon (siehe [W1](OffenePunkte.md#widersprüche)). Eine Oberfläche, eine HTTP-Schnittstelle und eine Datenbank gibt es auf keinem der drei Branches.

| Context (Package) | Subdomain | Verantwortung | Status | Branch |
|---|---|---|---|---|
| `shared` | Shared Kernel | Gemeinsame IDs und Event-Basisklasse | `umgesetzt (main)` | main |
| `identity`, Value Objects | Generic | E-Mail-Adresse, Adresse, Einladungscode, `MeldeId` prüfen | `umgesetzt (main)` | main |
| `identity`, Aggregates und Services | Generic | Konten, Verifizierung, Einladungscodes, Wählerverzeichnis | `entworfen, nicht gebaut` | – |
| `stimmabgabe`, Domäne und In-Memory-Repository | Core | Stimme abgeben und ändern, Einmaligkeit, Wahlgeheimnis | `umgesetzt (main)` | main |
| `stimmabgabe`, Adapter zu `identity` und `abstimmung` | Core | Berechtigung und Zeitraum abfragen | `entworfen, nicht gebaut` | – |
| `abstimmung` | Supporting | Abstimmungen anlegen, starten, beenden | `entworfen, nicht gebaut` | – |
| `auswertung` | Supporting | Stimmen auszählen, Ergebnis anzeigen | `entworfen, nicht gebaut` | – |

Die Subdomain-Typen und Verantwortungen stammen aus [Übung 3, Kap. 3](../Uebung3.md#3-bounded-contexts-identifizieren). Die Namen `identity`, `abstimmung`, `stimmabgabe` und `auswertung` sind verbindlich ([V1](Entscheidungen.md#v1--ein-name-pro-context-und-event)); die Übungstexte verwenden teils noch andere Namen (Schwäche [S1](OffenePunkte.md#schwächen-s1s8)).

Außerhalb des Systems liegt das **Melderegister** (externes System, im Entwurf nur über eine ACL angesprochen). `uebung5` enthält [HTML-Prototypen](Branches.md#uebung5) einer Oberfläche ohne Backend.

## Context Map

Durchgezogen: im Code von `main` vorhanden. Gestrichelt: entworfen, nicht gebaut.

```mermaid
flowchart LR
    MR["Melderegister (extern)"]

    subgraph ID["identity (Generic)"]
        IDV["Value Objects:<br/>EmailAdresse, Adresse,<br/>EinladungscodeWert, MeldeId"]
        IDR["Person, Einladungscode,<br/>Waehlerverzeichnis, Services,<br/>WahlberechtigungAdapter"]
    end

    subgraph AB["abstimmung (Supporting)"]
        ABS["Abstimmung,<br/>AbstimmungService"]
    end

    subgraph SA["stimmabgabe (Core)"]
        PORTS["Ports: WahlberechtigungPruefer,<br/>AbstimmungsInfo, StimmzettelRepository"]
        CORE["Stimmzettel, StimmabgabeService,<br/>WaehlerTokenService"]
        MEM["InMemoryStimmzettelRepository"]
    end

    subgraph AU["auswertung (Supporting)"]
        ERG["Ergebnis,<br/>AuswertungsService"]
    end

    SH["shared (Shared Kernel):<br/>PersonId, AbstimmungId, OptionId, DomainEvent"]

    CORE -->|"nutzt"| PORTS
    MEM -->|"erfüllt"| PORTS
    CORE -->|"importiert"| SH
    MEM -->|"importiert"| SH

    MR -.->|"wahlberechtigte MeldeIds zum Stichtag (ACL)"| IDR
    IDR -.->|"darf_abstimmen (ACL)"| PORTS
    IDR -.->|"Rollenprüfung ADMIN"| ABS
    ABS -.->|"ist_offen, option_ids (Published Language)"| PORTS
    ABS -.->|"Event StichtagErreicht"| IDR
    ABS -.->|"Event AbstimmungBeendet"| ERG
    CORE -.->|"zaehle_stimmen (Open Host Service)"| ERG

    classDef gebaut fill:#d1fae5,stroke:#047857,color:#000000
    classDef entworfen fill:#f3f4f6,stroke:#6b7280,color:#000000
    class IDV,PORTS,CORE,MEM,SH gebaut
    class MR,IDR,ABS,ERG entworfen
```

Die Ports `WahlberechtigungPruefer` und `AbstimmungsInfo` liegen in `stimmabgabe`, weil ein Port in der Domäne des aufrufenden Contexts steht ([E10](Entscheidungen.md#e10--bounded-contexts-als-packages-mit-ports)). Erfüllt werden sie erst durch Adapter aus `identity` und `abstimmung`, die es noch nicht gibt. Die Methode `zaehle_stimmen` existiert in `stimmabgabe`; den zugehörigen Port `StimmenAbfrage` in `auswertung` nicht.

## Abhängigkeitsregeln

Quelle der Regeln: [Übung 3, Kap. 3 und 6](../Uebung3.md#6-implementierungsstrategie). Auf `main` hält der Code sie ein, aber keine Prüfung erzwingt sie. Erst `uebung4` prüft sie mit import-linter (4 Verträge, dort alle eingehalten, siehe [Prüfläufe](Implementierung.md#prüfläufe)). Da `src/` auf beiden Branches identisch ist, gilt das auch für den Code auf `main`.

| # | Regel | Erzwungen durch | Status |
|---|---|---|---|
| 1 | Contexts importieren einander nicht, nur `shared` | import-linter, Vertrag 1 | `umgesetzt (nur uebung4)` |
| 2 | `shared` kennt keinen Context | import-linter, Vertrag 2 | `umgesetzt (nur uebung4)` |
| 3 | Die Domäne kennt weder `application` noch `infrastructure` | import-linter, Vertrag 3 | `umgesetzt (nur uebung4)` |
| 4 | Aggregates kennen weder Repositories noch Services | import-linter, Vertrag 4 | `umgesetzt (nur uebung4)` |
| 5 | Jede Implementierung passt zu ihrem `Protocol` | `mypy --strict` | `umgesetzt (nur uebung4)` |
| 6 | Andere Aggregates werden nur über ihre ID referenziert | Typen im Code (`AbstimmungId`, `OptionId` statt Objekte) | `umgesetzt (main)` |
| 7 | Pro Transaktion wird genau ein Aggregate geändert, Ausnahme `verifiziere()` ([V5](Entscheidungen.md#v5--verifizierung-über-zwei-transaktionen)) | – (keine Transaktionen, nur In-Memory) | `entworfen, nicht gebaut` |

Wortlaut der Verträge: [pyproject.toml auf uebung4, Z. 49–87](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/pyproject.toml#L49-L87).

## Schnittstellen zwischen den Contexts

Vollständige Spezifikation: [Übung 3, Kap. 5](../Uebung3.md#schnittstellen-zwischen-den-contexts).

| Schnittstelle | Liegt in | Methode(n) im Code | Port | Adapter |
|---|---|---|---|---|
| `WahlberechtigungPruefer` | `stimmabgabe` | `darf_abstimmen(person_id, abstimmung_id)` | `umgesetzt (main)` | `entworfen, nicht gebaut` (`WahlberechtigungAdapter` in `identity`) |
| `AbstimmungsInfo` | `stimmabgabe` | `ist_offen(abstimmung_id, jetzt)`, `option_ids(abstimmung_id)` | `umgesetzt (main)` | `entworfen, nicht gebaut` (in `abstimmung`) |
| `StimmzettelRepository` | `stimmabgabe` | `speichern`, `finde_nach_teilnahme`, `finde_alle_zu_abstimmung` | `umgesetzt (main)` | `umgesetzt (main)`: `InMemoryStimmzettelRepository` |
| `StimmenAbfrage` | `auswertung` | `zaehleStimmen` laut Entwurf; gebaut ist nur `StimmabgabeService.zaehle_stimmen` | `entworfen, nicht gebaut` | – |
| `Melderegister` | `identity` | `wahlberechtigte(stichtag)` laut Entwurf | `entworfen, nicht gebaut` | `entworfen, nicht gebaut` |

Die Stimmabgabe erfährt über `WahlberechtigungPruefer` nur ja oder nein, nie Name oder `MeldeId`. Das ist der architektonische Teil des Wahlgeheimnisses (siehe [E8](Entscheidungen.md#e8--trennung-von-personid-und-stimmzettel)).

## Domain-Events

Regeln aus [Übung 4](../Uebung4.md#die-wichtigsten-domain-events) und [V2](Entscheidungen.md#v2--events-als-unveränderliche-klassen): Events sind unveränderliche Klassen, die die Aggregate Root in ihrer Fachmethode erzeugt und sammelt. Nur **Integration-Events** stoßen einen anderen Context an ([V3](Entscheidungen.md#v3--interne-events-und-integration-events)).

| Event | Context | Art | Status | Anmerkung |
|---|---|---|---|---|
| `DomainEvent` (Basisklasse) | `shared` | – | `umgesetzt (main)` | Nur Feld `zeitpunkt`, bewusst ohne Metadaten ([V4](Entscheidungen.md#v4--event-metadaten-mit-personenbezug)) |
| `StimmeAbgegeben` | `stimmabgabe` | intern | `umgesetzt (main)` | Wird von `Stimmzettel.abgeben` erzeugt und über `ereignisse_abholen()` geliefert. Der Service ruft das nicht auf, nur Tests ([V2b](Entscheidungen.md#v2--events-als-unveränderliche-klassen)) |
| `StichtagErreicht` | `abstimmung` | Integration → `identity` | `entworfen, nicht gebaut` | [V8](Entscheidungen.md#v8--stichtagerreicht-nur-einmal-melden) |
| `AbstimmungBeendet` | `abstimmung` | Integration → `auswertung` | `entworfen, nicht gebaut` | |
| `AbstimmungGestartet` | `abstimmung` | intern | `entworfen, nicht gebaut` | |
| `WaehlerverzeichnisErstellt` | `identity` | intern | `entworfen, nicht gebaut` | Enthält bewusst keine `MeldeId`s |
| `PersonVerifiziert` | `identity` | intern | `entworfen, nicht gebaut` | |
| `ErgebnisErmittelt` | `auswertung` | intern | `entworfen, nicht gebaut` | Siehe Widerspruch [W14](OffenePunkte.md#widersprüche) |

Es gibt keinen Publisher im Code. Vorgesehen ist ein einfacher In-Process-Publisher ([V3b](Entscheidungen.md#v3--interne-events-und-integration-events)).

## Der Weg einer Stimme

Vom Aufruf bis zum gespeicherten Stimmzettel. Nur der mittlere Teil ist gebaut: Es gibt keine Oberfläche und keinen HTTP-Aufruf, und die Antworten von `WahlberechtigungPruefer` und `AbstimmungsInfo` kommen bisher nur aus Test-Doubles.

```mermaid
sequenceDiagram
    actor B as Bürger:in
    participant UI as Oberfläche (nicht gebaut)
    participant S as StimmabgabeService
    participant WP as WahlberechtigungPruefer (nur Port)
    participant AI as AbstimmungsInfo (nur Port)
    participant T as WaehlerTokenService
    participant R as StimmzettelRepository
    participant Z as Stimmzettel

    B->>UI: Stimme abgeben
    UI->>S: stimme_abgeben(person_id, abstimmung_id, option_id, jetzt)
    S->>WP: darf_abstimmen(person_id, abstimmung_id)
    Note over WP,AI: Adapter aus identity und abstimmung entworfen, nicht gebaut
    WP-->>S: ja oder nein
    alt nicht berechtigt
        S-->>UI: ValueError
    end
    S->>AI: ist_offen(abstimmung_id, jetzt)
    AI-->>S: ja oder nein
    alt nicht offen
        S-->>UI: ValueError
    end
    S->>AI: option_ids(abstimmung_id)
    AI-->>S: Menge der OptionIds
    alt fremde Option
        S-->>UI: ValueError
    end
    S->>T: erzeuge_token(person_id, abstimmung_id)
    T-->>S: WaehlerToken
    Note over S: Ab hier arbeitet der Context nur noch mit dem Token
    S->>R: finde_nach_teilnahme(abstimmung_id, token)
    R-->>S: Stimmzettel oder None
    alt Stimmzettel existiert bereits
        S-->>UI: ValueError
    end
    S->>Z: abgeben(abstimmung_id, token, stimme, jetzt)
    Note over Z: erzeugt StimmeAbgegeben (ohne Person, Token, Option)
    Z-->>S: Stimmzettel
    S->>R: speichern(stimmzettel)
    S-->>UI: StimmzettelId
```

Schritte im Code (`StimmabgabeService.stimme_abgeben`):

1. Berechtigung prüfen (`darf_abstimmen`), offenen Zeitraum prüfen (`ist_offen`), Option prüfen (`option_ids`). Jede Verletzung ergibt `ValueError`.
2. Token ableiten. Ab hier wird die `PersonId` nicht mehr weitergereicht.
3. Prüfen, ob für `(abstimmung_id, token)` schon ein Stimmzettel existiert (höchstens eine Stimme).
4. Stimmzettel anlegen, dabei entsteht `StimmeAbgegeben`.
5. Speichern. Zurück kommt nur die `StimmzettelId`.

Was nicht gebaut ist: Oberfläche und HTTP-Aufruf, die Adapter der beiden Ports, das Einsammeln und Veröffentlichen des Events, die dauerhafte Speicherung (nur In-Memory) und der Schutz gegen gleichzeitige Doppelabgabe (siehe [Restrisiken](OffenePunkte.md#restrisiken-des-token-entwurfs)).

Ändern (`stimme_aendern`) läuft über dieselbe Prüfung und findet den eigenen Zettel über das Token; ohne abgegebene Stimme folgt `ValueError`.
