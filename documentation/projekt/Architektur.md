# Architektur

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Begriffe erklärt die [README](README.md#begriffe).

## Die Idee

Wir haben eVote in vier Bounded Contexts aufgeteilt, also in fachliche Bereiche mit eigenem Modell. Wichtig ist vor allem eine Grenze: `identity` kennt die Menschen, `stimmabgabe` kennt die Stimmen, aber nie einen Namen. Gespeichert wird dort nur ein Pseudonym. So steckt das Wahlgeheimnis in der Struktur und hängt nicht nur an gutem Willen. Die Herleitung steht in [Übung 3, Kapitel 3](../Uebung3.md#3-bounded-contexts-identifizieren).

| Context | Wofür | Status |
|---|---|---|
| `stimmabgabe` (Core) | Stimme abgeben und ändern, höchstens eine pro Person | `umgesetzt (main)` |
| `identity`: Value Objects | E-Mail, Adresse, Einladungscode und `MeldeId` prüfen | `umgesetzt (main)` |
| `identity`: alles Weitere | Konten, Verifizierung, Wählerverzeichnis | `entworfen, nicht gebaut` |
| `abstimmung` | Abstimmungen anlegen, starten, beenden | `entworfen, nicht gebaut` |
| `auswertung` | Stimmen auszählen, Ergebnis zeigen | `entworfen, nicht gebaut` |
| `shared` (Shared Kernel) | gemeinsame IDs, Basisklasse der Events | `umgesetzt (main)` |

Oberfläche, HTTP-Schnittstelle und Datenbank gibt es auf keinem der drei Branches. Auf `uebung5` liegen [HTML-Prototypen](Branches.md#uebung5), die aber nichts mit dem Code verbindet.

## Wer hängt von wem ab?

Durchgezogene Pfeile gibt es im Code, gestrichelte sind bisher nur entworfen.

```mermaid
flowchart LR
    MR["Melderegister (extern)"]

    subgraph ID["identity"]
        IDV["Value Objects"]
        IDR["Person, Einladungscode,<br/>Waehlerverzeichnis"]
    end

    subgraph AB["abstimmung"]
        ABS["Abstimmung"]
    end

    subgraph SA["stimmabgabe (Core)"]
        CORE["Stimmzettel und Services"]
        PORTS["Ports"]
        MEM["InMemoryStimmzettelRepository"]
    end

    subgraph AU["auswertung"]
        ERG["Ergebnis"]
    end

    SH["shared"]

    CORE -->|"nutzt"| PORTS
    MEM -->|"erfüllt"| PORTS
    CORE -->|"importiert"| SH

    MR -.->|"Wahlberechtigte zum Stichtag (ACL)"| IDR
    IDR -.->|"darf abstimmen? (ACL)"| PORTS
    IDR -.->|"Rollenprüfung"| ABS
    ABS -.->|"offen? welche Optionen? (Published Language)"| PORTS
    ABS -.->|"StichtagErreicht"| IDR
    ABS -.->|"AbstimmungBeendet"| ERG
    CORE -.->|"Stimmen pro Option (Open Host Service)"| ERG

    classDef gebaut fill:#d1fae5,stroke:#047857,color:#000000
    classDef entworfen fill:#f3f4f6,stroke:#6b7280,color:#000000
    class IDV,CORE,PORTS,MEM,SH gebaut
    class MR,IDR,ABS,ERG entworfen
```

Was `stimmabgabe` von außen braucht, beschreibt der Context selbst als Port. Die anderen müssen sich danach richten, nicht umgekehrt. Deshalb konnten wir den Core bauen und testen, bevor es die Nachbarn gibt.

| Schnittstelle | Liegt in | Schnittstelle selbst | Adapter dazu |
|---|---|---|---|
| `WahlberechtigungPruefer` | `stimmabgabe` | `umgesetzt (main)` | `entworfen, nicht gebaut` |
| `AbstimmungsInfo` | `stimmabgabe` | `umgesetzt (main)` | `entworfen, nicht gebaut` |
| `StimmzettelRepository` | `stimmabgabe` | `umgesetzt (main)` | `umgesetzt (main)`, im Arbeitsspeicher |
| `StimmenAbfrage` | `auswertung` | `entworfen, nicht gebaut` | gebaut ist nur `StimmabgabeService.zaehle_stimmen` |
| `Melderegister` | `identity` | `entworfen, nicht gebaut` | `entworfen, nicht gebaut` |

Die genauen Methoden stehen in [Übung 3, Kapitel 5](../Uebung3.md#schnittstellen-zwischen-den-contexts).

## Spielregeln zwischen den Teilen

1. Contexts importieren einander nicht, gemeinsam ist nur `shared`.
2. `shared` kennt keinen Context.
3. Die Domäne kennt weder `application` noch `infrastructure`.
4. Aggregates kennen weder Repositories noch Services.
5. Jede Implementierung passt zu ihrem `Protocol`.

Automatisch geprüft wird das erst auf `uebung4`: Regeln 1 bis 4 mit [vier import-linter-Verträgen](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/pyproject.toml#L49-L87), Regel 5 mit mypy. Status aller fünf Prüfungen: `umgesetzt (nur uebung4)`. Auf `main` hält sich der Code ebenfalls daran, denn `src/` ist dort identisch, nur passt niemand darauf auf.

## Domain-Events

Events sind unveränderliche Klassen, die das Aggregate selbst erzeugt. Gebaut sind zwei: die Basisklasse `DomainEvent` und `StimmeAbgegeben`. Letzteres entsteht beim Abgeben und enthält absichtlich weder Person noch Token noch gewählte Option. Abgeholt wird es bisher nur in den Tests, einen Publisher gibt es nicht.

| Event | Context | Wirkung | Status |
|---|---|---|---|
| `DomainEvent` (Basisklasse) | `shared` | – | `umgesetzt (main)` |
| `StimmeAbgegeben` | `stimmabgabe` | intern | `umgesetzt (main)` |
| `StichtagErreicht` | `abstimmung` | stößt `identity` an | `entworfen, nicht gebaut` |
| `AbstimmungBeendet` | `abstimmung` | stößt `auswertung` an | `entworfen, nicht gebaut` |
| `AbstimmungGestartet`, `PersonVerifiziert`, `WaehlerverzeichnisErstellt`, `ErgebnisErmittelt` | verschiedene | intern | `entworfen, nicht gebaut` |

Was die Events enthalten sollen, steht im [Katalog in Übung 4](../Uebung4.md#die-wichtigsten-domain-events).

## Der Weg einer Stimme

```mermaid
sequenceDiagram
    actor B as Bürger:in
    participant UI as Oberfläche (nicht gebaut)
    participant S as StimmabgabeService
    participant P as Adapter anderer Contexts (nicht gebaut)
    participant T as WaehlerTokenService
    participant R as StimmzettelRepository
    participant Z as Stimmzettel

    B->>UI: Stimme abgeben
    UI->>S: stimme_abgeben
    S->>P: darf_abstimmen, ist_offen, option_ids
    P-->>S: Antworten
    S->>T: erzeuge_token
    T-->>S: WaehlerToken
    Note over S: Ab hier nur noch das Token, keine PersonId
    S->>R: finde_nach_teilnahme
    R-->>S: noch kein Stimmzettel
    S->>Z: abgeben
    Z-->>S: Stimmzettel mit StimmeAbgegeben
    S->>R: speichern
    S-->>UI: StimmzettelId
```

Zuerst fragt der Service drei Dinge: Darf die Person bei dieser Abstimmung abstimmen? Ist die Abstimmung offen? Gehört die Option dazu? Ist eine Antwort nein, bricht er mit `ValueError` ab. Danach macht er aus Person und Abstimmung ein Token, und ab da spielt die `PersonId` keine Rolle mehr. Gibt es zu diesem Token schon einen Stimmzettel, ist ebenfalls Schluss. Sonst legt er den Zettel an, speichert ihn und gibt nur die `StimmzettelId` zurück.

Beim Ändern laufen dieselben Prüfungen. Über das Token findet die Person ihren Zettel wieder.

Gebaut ist alles zwischen Service und Repository. Oberfläche und Adapter fehlen, in den Tests springen Test-Doubles ein. Es wird auch noch nichts dauerhaft gespeichert, und gegen zwei gleichzeitige Abgaben derselben Person schützt bisher nichts (siehe [Restrisiken](OffenePunkte.md#restrisiken-beim-wahlgeheimnis)).
