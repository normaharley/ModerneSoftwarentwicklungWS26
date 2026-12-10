# Offene Punkte

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01

## Was wir noch klären müssen

Alle Fragen haben den Status `offen`, außer F6 (entschieden mit [E31](Entscheidungen.md#übung-5-e27-ff)).

- **F1:** Dürfen Zwischenergebnisse sichtbar sein, solange noch abgestimmt wird? ([R1](Entscheidungen.md#r1-zwischenergebnisse-während-der-abstimmung)) Für die Oberfläche ist das mit [E29](Entscheidungen.md#übung-5-e27-ff) entschieden (nein), für die Schnittstelle `StimmenAbfrage` noch nicht.
- **F2:** Was wird aus `main()` und den Platzhaltern der Projektvorlage? ([R4](Entscheidungen.md#r4-main-aus-der-projektvorlage))
- **F3:** Woher kommt das HMAC-Geheimnis im Betrieb, und gibt es eines für alles oder eines pro Abstimmung? ([E5](Entscheidungen.md#e5-waehlertoken-per-hmac))
- **F4:** Passen wir Übung 3 an die vereinbarten Namen an? ([V1](Entscheidungen.md#v1-ein-name-pro-context))
- **F5:** Welche Anforderungen gelten, und wer beendet eine Abstimmung? (W11)
- **F6:** Übernehmen wir Namen und Begriffe der Prototypen? Gehören Kategorie, Initiator und Enthaltung ins Modell? (W6) **Entschieden ([E31](Entscheidungen.md#übung-5-e27-ff)):** Fachsprache aus Übung 3, keine Kategorie und kein Initiator. Enthaltung gibt es nur, wenn eine Abstimmung sie als Option anlegt. „Bürgerstimme“ bleibt Produktname.
- **F7:** Welchen Status haben die Prototypen nach einem Merge? Unsere sieben Werte passen dann nicht.
- **F8:** Tragen wir nach, warum wir Python benutzen? ([E1](Entscheidungen.md#e1-python-statt-java))
- **F9:** Wo soll eVote später laufen? ([E17](Entscheidungen.md#e17-wo-läuft-das-später))
- **F10:** Aus dem [Event Storming](../Uebung3.md#1-event-storming-evote) sind noch offen: Wer darf Admins anlegen? Wie lange gilt ein Einladungscode? Wie weit vor dem Start liegt der Stichtag?
- **F11:** Wie hashen wir Passwörter? `PasswortHash` ist [entworfen](../Uebung3.md#value-objects), ein Verfahren steht nirgends.

## Schwächen aus dem Review (S1–S8)

Gefunden hat sie das [LLM-Review in Übung 4][u4s]. Teilweise Behobenes ist aufgeteilt.

| ID | Schwäche | Status | Quelle |
|---|---|---|---|
| S1a | Uneinheitliche Namen im Code | `umgesetzt (main)` | [V1](Entscheidungen.md#v1-ein-name-pro-context) |
| S1b | Uneinheitliche Namen in Übung 3 | `offen` | [V1](Entscheidungen.md#v1-ein-name-pro-context) |
| S2a | Events nur in Diagrammen: beim `Stimmzettel` behoben | `umgesetzt (main)` | [V2](Entscheidungen.md#v2-events-sind-unveränderliche-klassen) |
| S2b | Dasselbe bei allen anderen Aggregates | `entworfen, nicht gebaut` | [V2](Entscheidungen.md#v2-events-sind-unveränderliche-klassen) |
| S3 | `verifiziere()` ändert zwei Aggregates | `entworfen, nicht gebaut` | [V5](Entscheidungen.md#v5-verifizierung-in-einem-schritt) |
| S4a | Reihenfolge passte nicht zum Design: Core jetzt zuerst gebaut | `umgesetzt (main)` | [V6](Entscheidungen.md#v6-der-core-zuerst) |
| S4b | Übung 3 nennt noch die alte Reihenfolge (W8) | `offen` | [V6](Entscheidungen.md#v6-der-core-zuerst) |
| S5a | Unklar, welche Events Grenzen überqueren: Core fragt jetzt direkt ab | `umgesetzt (main)` | [V3](Entscheidungen.md#v3-interne-events-und-integration-events) |
| S5b | Die beiden Integration-Events fehlen | `entworfen, nicht gebaut` | [V3](Entscheidungen.md#v3-interne-events-und-integration-events) |
| S5c | Übung 3 zeigt noch die alte Sicht (W13) | `offen` | [V3](Entscheidungen.md#v3-interne-events-und-integration-events) |
| S6 | „Offen“ stand an zwei Stellen | `entworfen, nicht gebaut` | [V7](Entscheidungen.md#v7-offen-nur-an-einer-stelle) |
| S7a | Geheimnis wird per Konstruktor übergeben | `umgesetzt (main)` | [E5](Entscheidungen.md#e5-waehlertoken-per-hmac) |
| S7b | Woher es im Betrieb kommt (F3) | `offen` | [E5](Entscheidungen.md#e5-waehlertoken-per-hmac) |
| S8 | `StichtagErreicht` würde mehrfach ausgelöst | `entworfen, nicht gebaut` | [V8](Entscheidungen.md#v8-den-stichtag-nur-einmal-melden) |

## Was noch nicht gebaut ist

Das alles ist `entworfen, nicht gebaut`. Die Entwürfe stehen in [Übung 3](../Uebung3.md#4-entitäten-und-aggregates-definieren-detail-pro-context).

- **`abstimmung`:** der ganze Context, also `Abstimmung`, `Abstimmungsoption`, `AbstimmungService`, Repository, Events und der Adapter für `AbstimmungsInfo`
- **`identity`:** `Person`, `Einladungscode`, `Waehlerverzeichnis`, ihre Services und Repositories, die Anbindung ans Melderegister und der `WahlberechtigungAdapter`
- **`auswertung`:** der ganze Context, also `Ergebnis`, `AuswertungsService` und `StimmenAbfrage`
- **Übergreifend:** Publisher, Integration-Events in `shared`, Datenbank und ein Durchstich-Test durch alle Contexts

Für HTTP-Schnittstelle und Oberfläche gibt es bis auf die Prototypen auch noch keinen Entwurf.

## Restrisiken beim Wahlgeheimnis

1. **Geheimnis plus Personenliste.** Wer beides hat, kann jedes Token einer Person zuordnen. Das Verfahren schützt vor einem Blick in die Datenbank, nicht vor einem Betreiber mit vollem Zugriff ([Übung 3][u3tok]). Das Geheimnis darf deshalb nie dorthin, wo `identity` läuft ([Übung 4][u4zyk]).
2. **Ein Geheimnis für alles.** Wird es bekannt, sind alle Abstimmungen dieser Service-Instanz betroffen ([Code][code-tok]).
3. **Eingefrorenes Format.** Ändert sich die Berechnung, findet niemand mehr seinen Stimmzettel ([Code][code-tok]).
4. **Gleichzeitige Abgabe.** Zwischen Prüfen und Speichern kann eine zweite Stimme durchrutschen, weil der Unique-Constraint fehlt ([Code][code-mem]).
5. **Auskunft über die Teilnahme.** `hat_teilgenommen` prüft nicht, wer fragt. Bisher rufen es nur Tests auf ([Code][code-svc]).
6. **Zwischenstände** können beeinflussen, wie andere abstimmen (R1).

## Widersprüche

Diese Stellen passen nicht zusammen. Wir haben sie nur festgehalten, nicht korrigiert, alle sind `offen`.

| ID | Was nicht zusammenpasst | Wo |
|---|---|---|
| W1 | Laut Übung 4, Aufgabe 5 hat jeder Context `domain`, `application` und `infrastructure`. `application` gibt es auf keinem der drei Branches, und `identity` hat nur `domain` | [Übung 4 auf uebung4][u4l380], [Code][code-src] |
| W2 | Übung 3 berechnet das Token als `HMAC(geheimnis_der_abstimmung, personId)`. Der Code nimmt ein Geheimnis pro Service und rechnet die Abstimmung in die Nachricht ein | [Übung 3][u3tok], [Code][code-tok] |
| W3 | Übung 2 beschreibt Django, Migrationen und Tests in `polls`. Das alles wurde mit [`6437af2`][c-revert] entfernt. Ob die dort genannte Branch Protection existiert, lässt sich im Repository nicht prüfen | [Übung 2][u2ci] |
| W4 | In `Requirements.md` steht zu jeder der fünf Anforderungen nur ein Satz, der Rest sind 20 `_TODO_` | [Requirements.md](../Requirements.md) |
| W5 | V7 und V8 sind angenommen, aber `abstimmung` gibt es nicht. V2 will Events veröffentlichen, A15 lässt es weg | [Entscheidungen](Entscheidungen.md#übersicht) |
| W6 | Die Prototypen heißen „Bürgerstimme“ und sprechen von „Bürgerbegehren“. Alle drei `fetch`-Aufrufe sind auskommentiert. Mehr dazu unter der Tabelle | [Detailseite][u5abst], [Übersicht][u5ueb] |
| W7 | Übung 4 auf `main` nennt mypy als Teil der CI, dort gibt es aber keines | [Übung 4][u4py], [ci.yml](../../.github/workflows/ci.yml) |
| W8 | Laut Übung 3 kommt der Core bewusst nicht zuerst. Gebaut haben wir ihn zuerst | [Übung 3][u3vor], [V6](Entscheidungen.md#v6-der-core-zuerst) |
| W9 | Übung 3 nennt das Wurzel-Package `evote`, im Code heißt es `modernesoftwarentwicklungws26` | [Übung 3][u3pak], [Code][code-src] |
| W10 | Die Entwicklungsreihenfolge legt `StimmzettelId` in `shared` ab, A8 und der Code in `stimmabgabe` | [Übung 4][u4seq] |
| W11 | Die README nennt zehn Anforderungen, `Requirements.md` fünf. Laut README beenden Berechtigte eine Abstimmung, laut Übung 3 passiert das automatisch | [README](../../README.md#funktionale-anforderungen), [Übung 3][u3p2] |
| W12 | `stimmeAbgeben` hat in Übung 3, Kapitel 5 kein `jetzt`, in Kapitel 6 und im Code schon | [Übung 3][u3svc], [Code][code-svc] |
| W13 | Laut Tabelle 2 empfängt die Stimmabgabe Events wie „Person verifiziert“. Laut V3 fragt sie direkt ab | [Übung 3][u3tab2], [V3](Entscheidungen.md#v3-interne-events-und-integration-events) |
| W14 | Laut V2 erzeugt das Aggregate die Events, `ErgebnisErmittelt` kommt aber aus einem Service | [Übung 4][u4ev] |
| W15 | Das Ablaufdatum des Einladungscodes ist in Kapitel 1 offen, in Kapitel 4 aber schon ein Attribut | [Übung 3, Kapitel 1][u3p1], [Kapitel 4](../Uebung3.md#aggregates) |
| W16 | Ein Kommentar in `events.py` beruft sich auf A15 mit „keine Events ohne Erzeuger“. A15 begründet das Weglassen aber mit fehlenden Aufrufern | [Code][code-ev], [Übung 4][u4a] |
| W17 | Laut Übung 4 schlägt die Testsuite von `identity` „derzeit beim Import fehl“. Sie läuft durch | [Übung 4](../Uebung4.md#finale-testsuite), [Prüfläufe](Implementierung.md#prüfläufe) |

**Details zu W6:** Der Login prüft nichts, und eine Registrierung mit Einladungscode fehlt. Man kann seine Stimme nicht ändern und sich auf der Detailseite nicht abmelden. Die Detailseite verlinkt auf eine `index.html`, die es nicht gibt, und „Details ansehen“ führt nirgendwohin. Die Übersicht zählt zwei aktive Abstimmungen, zeigt aber nur eine. Zur Wahl stehen fest Ja, Nein und Enthaltung, während unser Modell beliebige Optionen kennt. Kategorie und Initiator gehören nicht zur entworfenen `Abstimmung`, Kategorien tauchen nur im Event Storming auf.

[c-revert]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6437af2832c4f6a2c9b9650b126cdd7b5787f704
[code-ev]: ../../src/modernesoftwarentwicklungws26/shared/events.py
[code-mem]: ../../src/modernesoftwarentwicklungws26/stimmabgabe/infrastructure/in_memory_stimmzettel_repository.py
[code-src]: ../../src/modernesoftwarentwicklungws26/
[code-svc]: ../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/stimmabgabe_service.py
[code-tok]: ../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/waehler_token_service.py
[u2ci]: ../Uebung2.md#2-einrichtung-der-cicd-pipeline
[u3p1]: ../Uebung3.md#phase-1-onboarding
[u3p2]: ../Uebung3.md#phase-2-vorbereiten
[u3pak]: ../Uebung3.md#paketstruktur-beispiel-benutzerverwaltung
[u3svc]: ../Uebung3.md#services
[u3tab2]: ../Uebung3.md#contexts-nach-ablaufphasen
[u3tok]: ../Uebung3.md#offener-punkt-erzeugung-des-waehlertoken
[u3vor]: ../Uebung3.md#vorgehen
[u4a]: ../Uebung4.md#abweichungen-von-der-vorgabe
[u4ev]: ../Uebung4.md#die-wichtigsten-domain-events
[u4py]: ../Uebung4.md#anpassung-auf-python
[u4s]: ../Uebung4.md#a-schwachstellen-die-das-llm-gefunden-hat
[u4seq]: ../Uebung4.md#angepasste-entwicklungsreihenfolge
[u4zyk]: ../Uebung4.md#tdd-zyklen
[u4l380]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/documentation/Uebung4.md#L380
[u5abst]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/Abstimmung.html#L770-L785
[u5ueb]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/%C3%9CbersichtAbstimmungen%2BLogin.html
