# Offene Punkte

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Statuswerte und Begriffe: [README](README.md#statuswerte).

## Offene Entscheidungen

Fragen, die das Team klären muss. Alle haben den Status `offen`.

| Nr. | Frage | Bezug |
|---|---|---|
| F1 | Dürfen Zwischenergebnisse einer offenen Abstimmung sichtbar sein? `zaehle_stimmen` liefert sie heute | [R1](Entscheidungen.md#r1--zwischenergebnisse-während-der-abstimmung), Hotspot in [Übung 3][u3p4] |
| F2 | Was passiert mit `main()` aus der Projektvorlage und der Platzhalter-Beschreibung in `pyproject.toml`? | [R4](Entscheidungen.md#r4--main-aus-der-projektvorlage) |
| F3 | Woher kommt das HMAC-Geheimnis zur Laufzeit, wer verwaltet es? | S7b, [E5d](Entscheidungen.md#e5--waehlertoken-per-hmac) |
| F4 | Ein Geheimnis pro Abstimmung (Übung 3) oder eines pro Service-Instanz (Code)? | [E5b](Entscheidungen.md#e5--waehlertoken-per-hmac), W2 |
| F5 | Übung 3 an die verbindlichen Package-Namen anpassen? | [V1b](Entscheidungen.md#v1--ein-name-pro-context-und-event), S1b |
| F6 | Auf welcher Plattform wird deployed? | [E17](Entscheidungen.md#e17--deployment-plattform) |
| F7 | Wer darf Admins anlegen? | Hotspot in [Übung 3, Phase 1][u3p1] |
| F8 | Wie lange ist ein Einladungscode gültig? | Hotspot in [Übung 3, Phase 1][u3p1], W15 |
| F9 | Wie weit vor dem Start liegt der Stichtag? Festgelegt ist nur, dass Briefe rechtzeitig ankommen müssen | Hotspot in [Übung 3, Phase 2][u3p2] |
| F10 | Mit welchem Verfahren wird das Passwort gehasht? `PasswortHash` ist entworfen, ein Verfahren steht nirgends | [Übung 3, Value Objects][u3vo] |
| F11 | Welche Anforderungen sind verbindlich, und wer beendet eine Abstimmung? | W11 |
| F12 | Gelten Name und Begriffe der Prototypen („Bürgerstimme“, „Bürgerbegehren“), und gehören Kategorie, Initiator und Enthaltung ins Domänenmodell? | W6 |
| F13 | Wird die Begründung für Python nachgetragen? | [E1](Entscheidungen.md#e1--python-statt-java) |
| F14 | Welchen Status tragen die HTML-Prototypen nach einem Merge nach `main`? Die sieben Statuswerte decken Prototypen auf `main` nicht ab | [E15](Entscheidungen.md#e15--html-prototypen-für-die-oberfläche) |

## Schwächen S1–S8

Die Schwächen hat ein LLM-Review in [Übung 4, Aufgabe 1][u4s] gefunden. Teilweise behobene Schwächen sind in Teile (a, b, c) zerlegt. Der Stand gilt für `main` und `uebung4` gleichermaßen.

| ID | Schwäche | Stand | Status | Quelle |
|---|---|---|---|---|
| S1a | Contexts und Events heißen je nach Kapitel verschieden: im Code | Package-Namen einheitlich (V1a) | `umgesetzt (main)` | [Übung 4][u4s], [V1](Entscheidungen.md#v1--ein-name-pro-context-und-event) |
| S1b | dasselbe in Übung 3 | Text nicht angepasst (V1b) | `offen` | [Übung 4][u4s], [V1](Entscheidungen.md#v1--ein-name-pro-context-und-event) |
| S2a | Events gibt es nur in Diagrammen: Stimmabgabe | `Stimmzettel` erzeugt `StimmeAbgegeben` | `umgesetzt (main)` | [Übung 4][u4s], [V2](Entscheidungen.md#v2--events-als-unveränderliche-klassen) |
| S2b | dasselbe bei den übrigen Aggregates | Aggregates fehlen | `entworfen, nicht gebaut` | [Übung 4][u4s], [V2](Entscheidungen.md#v2--events-als-unveränderliche-klassen) |
| S3 | `RegistrierungsService.verifiziere()` ändert zwei Aggregates | Dokumentierte Ausnahme beschlossen, Service fehlt | `entworfen, nicht gebaut` | [Übung 4][u4s], [V5](Entscheidungen.md#v5--verifizierung-über-zwei-transaktionen) |
| S4a | Begründung der Entwicklungsreihenfolge widerspricht dem eigenen Design: Reihenfolge | Core mit Test-Doubles zuerst gebaut (V6a) | `umgesetzt (main)` | [Übung 4][u4s], [V6](Entscheidungen.md#v6--core-vor-den-anderen-contexts) |
| S4b | dasselbe im Text von Übung 3 | unverändert (W8) | `offen` | [Übung 4][u4s], [V6](Entscheidungen.md#v6--core-vor-den-anderen-contexts) |
| S5a | Unklar, welche Events Contexts überqueren: Abfragen der Stimmabgabe | Synchron über die Ports `WahlberechtigungPruefer` und `AbstimmungsInfo` | `umgesetzt (main)` | [Übung 4][u4s], [V3](Entscheidungen.md#v3--interne-events-und-integration-events) |
| S5b | dasselbe bei den Integration-Events | Auf zwei Events festgelegt, beide fehlen im Code | `entworfen, nicht gebaut` | [Übung 4][u4s], [V3](Entscheidungen.md#v3--interne-events-und-integration-events) |
| S5c | dasselbe im Text von Übung 3 | zeigt noch die alte Sicht (W13) | `offen` | [Übung 4][u4s], [V3](Entscheidungen.md#v3--interne-events-und-integration-events) |
| S6 | Zwei Quellen für „offen“, kein Auslöser für Start und Ende | In der überarbeiteten Übung 3 entworfen, `abstimmung` nicht gebaut | `entworfen, nicht gebaut` | [Übung 4][u4s], [V7](Entscheidungen.md#v7--offen-an-einer-stelle) |
| S7a | Ablage des HMAC-Geheimnisses: Übergabe | per Konstruktor in `WaehlerTokenService` | `umgesetzt (main)` | [Übung 4][u4s], [E5](Entscheidungen.md#e5--waehlertoken-per-hmac) |
| S7b | Ablage des HMAC-Geheimnisses: Herkunft zur Laufzeit | nicht festgelegt (F3) | `offen` | [Übung 4][u4s], [E5](Entscheidungen.md#e5--waehlertoken-per-hmac) |
| S8 | `StichtagErreicht` würde bei jedem Lauf erneut ausgelöst | Methode `stichtag_melden` entworfen | `entworfen, nicht gebaut` | [Übung 4][u4s], [V8](Entscheidungen.md#v8--stichtagerreicht-nur-einmal-melden) |

## Nicht gebaute Contexts und Bausteine

Alles `entworfen, nicht gebaut` (Quelle: [Übung 3][u3] und [Übung 4, Event-Katalog][u4ev]).

| Bereich | Was fehlt |
|---|---|
| Context `abstimmung` | `Abstimmung`, `Abstimmungsoption`, `Abstimmungsstatus`, `AbstimmungService`, `AbstimmungRepository`, Adapter für `AbstimmungsInfo`, Events `AbstimmungErstellt`, `AbstimmungGestartet`, `AbstimmungBeendet`, `StichtagErreicht` |
| `identity` über die Value Objects hinaus | `Person`, `Rolle`, `PasswortHash`, `Einladungscode`, `Waehlerverzeichnis`, `RegistrierungsService`, `PersonService`, `EinladungscodeService`, `WaehlerverzeichnisService`, `WahlberechtigungAdapter`, Interface `Melderegister` (mit `FakeMelderegister`), `PersonRepository`, `EinladungscodeRepository`, `WaehlerverzeichnisRepository`, Events `PersonVerifiziert`, `WaehlerverzeichnisErstellt` u. a. |
| Context `auswertung` | `Ergebnis`, `AuswertungsService`, Port `StimmenAbfrage`, `ErgebnisRepository`, Event `ErgebnisErmittelt` |
| `shared` | Integration-Events `StichtagErreicht`, `AbstimmungBeendet` (in `shared/events.py` laut Übung 3) |
| `stimmabgabe` | Abholen und Veröffentlichen der Events (V2b), `findeNachId` und `StimmeGeaendert` (A15) |
| Übergreifend | Event-Publisher, Datenbank mit Unique-Constraints, Schichten `application` (W1), Oberfläche und HTTP-Schnittstelle, Durchstich-Test über alle Contexts (Schritt 7 der [Entwicklungsreihenfolge][u4seq]) |

## Restrisiken des Token-Entwurfs

| # | Risiko | Beleg |
|---|---|---|
| T1 | Wer das Geheimnis **und** alle `PersonId`s hat, kann jedes Token einer Person zuordnen. Das Verfahren schützt gegen Einsicht in die Datenbank, nicht gegen einen Betreiber mit vollem Zugriff | [Übung 3, Offener Punkt][u3tok], [Übung 4, Restrisiko][u4zyk] |
| T2 | Das Geheimnis darf nie dorthin gelangen, wo `identity` läuft. Das ist keine Code-Regel | [Übung 4][u4zyk] |
| T3 | Ein Geheimnis je `WaehlerTokenService` gilt für alle Abstimmungen: Wer es kennt, kann Tokens aller Abstimmungen dieser Instanz berechnen (aus dem Code ableitbar, W2) | [waehler_token_service.py][code-tok] |
| T4 | Das Token-Format darf sich nie ändern, sonst sind alle abgegebenen Stimmzettel unauffindbar | [waehler_token_service.py][code-tok], Test `test_bekannter_wert` |
| T5 | Zwischen Prüfen (`finde_nach_teilnahme`) und Speichern sind parallele Doppelabgaben möglich, da es keinen Unique-Constraint gibt | [in_memory_stimmzettel_repository.py][code-mem], [Übung 4][u4r] |
| T6 | `hat_teilgenommen(person_id, abstimmung_id)` beantwortet jedem Aufrufer, ob die Person teilgenommen hat. Es gibt noch keinen Aufrufer außerhalb der Tests | [stimmabgabe_service.py][code-svc] |
| T7 | Beeinflussung durch Zwischenstände (R1) | [stimmabgabe_service.py][code-svc] |

Zum Einladungscode: Wer den Brief einer anderen Person an sich nimmt, kann deren Code einlösen. Übung 3 hält das als bewusste Einschränkung fest ([E6](Entscheidungen.md#e6--bindung-über-die-meldeid)).

## Widersprüche

Geprüft und hier festgehalten, nicht behoben. Alle haben den Status `offen`, soweit nicht anders angegeben.

| ID | Widerspruch | Fundstellen |
|---|---|---|
| W1 | Übung 4, Aufgabe 5 behauptet, jeder Context habe `domain`, `application` und `infrastructure`. Keiner der drei Branches enthält ein `application`-Package; `identity` hat nur `domain`, `stimmabgabe` nur `domain` und `infrastructure`. Auch die in Übung 3 entworfenen Packages `abstimmung` und `auswertung` fehlen | [Übung 4 auf uebung4, Z. 380][u4l380], [Code][code-src] |
| W2 | Übung 3 definiert das Token als `HMAC(geheimnis_der_abstimmung, personId)`. Der Code berechnet `HMAC-SHA256(geheimnis, person_id + abstimmung_id)` mit einem Geheimnis pro Service-Instanz. Übung 4 beschreibt die Code-Variante | [Übung 3][u3tok], [Übung 4][u4zyk], [waehler_token_service.py][code-tok] |
| W3 | Übung 2 beschreibt Django, Migrationen und einen Migrations-Check in der CI. Das Setup wurde mit [`6437af2`][c-revert] zurückgenommen. Der Link auf `polls/tests/test_smoke.py` führt ins Leere. Auch die genannte Branch Protection ist im Repository nicht nachprüfbar | [Übung 2][u2ci], [E3](Entscheidungen.md#e3--rücknahme-des-django-setups) |
| W4 | `Requirements.md` enthält 20 `_TODO_`-Platzhalter und keine ausformulierten Anforderungen | [Requirements.md](../Requirements.md) |
| W5 | V7 und V8 sind angenommen, der Context `abstimmung` existiert nicht. V2 nimmt das Veröffentlichen von Events an, A15 lässt es weg. V5 beschließt eine Ausnahme für `verifiziere()`, die es nicht gibt | [Entscheidungen](Entscheidungen.md#v2--events-als-unveränderliche-klassen) |
| W6 | Die Prototypen heißen „Bürgerstimme“ und sprechen von „Bürgerbegehren“; das Projekt heißt eVote und spricht von „Abstimmung“. Außerdem: die drei `fetch`-Aufrufe sind auskommentiert (kein Backend), der Login akzeptiert beliebige Daten, es gibt keine Registrierung mit Einladungscode, kein Ändern der Stimme und keinen Abmelde-Knopf in der Detailseite, die Navigation verlinkt auf `index.html` (nicht vorhanden), „Details ansehen“ verlinkt nicht, die Übersicht nennt „02 Aktive Abstimmungen“, zeigt aber nur eine aktive Karte. Optionen sind fest Ja/Nein/Enthaltung, das Modell kennt beliebige Optionen. Kategorie und Initiator sind keine Attribute der `Abstimmung` (Kategorien nennt Übung 3 nur im Read Model „Übersicht, Suche, Kategorien“) | [Abstimmung.html, Z. 770–785][u5abst], [Z. 1032][u5abst2], [Übersicht][u5ueb] |
| W7 | Übung 4 nennt auf `main` mypy als Teil der CI („`pytest`, `ruff`, `mypy` im GitHub-Actions-Workflow“). Auf `main` gibt es mypy weder in CI noch im Makefile; erst `uebung4` ergänzt es | [Übung 4, Anpassung auf Python][u4py], [ci.yml](../../.github/workflows/ci.yml), [Makefile](../../Makefile) |
| W8 | Übung 3, Kap. 6 sagt, der Core komme bewusst nicht zuerst, weil er die anderen Contexts voraussetze. Übung 4 (V6) baut ihn zuerst, und der Code folgt dem | [Übung 3, Vorgehen][u3vor], [V6](Entscheidungen.md#v6--core-vor-den-anderen-contexts) |
| W9 | Übung 3 zeigt das Wurzel-Package `evote` mit allen Schichten. Im Code heißt es `modernesoftwarentwicklungws26` | [Übung 3, Paketstruktur][u3pak], [Code][code-src] |
| W10 | Schritt 1 der Entwicklungsreihenfolge nennt `StimmzettelId` als Teil von `shared`; A8 und der Code legen sie in `stimmabgabe` ab. Die Abweichung ist dokumentiert, der Text in Schritt 1 nicht angepasst | [Übung 4, Entwicklungsreihenfolge][u4seq], [A8](Entscheidungen.md#abweichungen-a1a17) |
| W11 | Die README nennt 10 funktionale Anforderungen, `Requirements.md` 5. Laut README können Berechtigte Abstimmungen „beenden“, laut Übung 3 starten und beenden sie automatisch | [README](../../README.md#funktionale-anforderungen), [Requirements.md](../Requirements.md), [Übung 3, Phase 2][u3p2] |
| W12 | Übung 3, Kap. 5 führt `stimmeAbgeben(personId, abstimmungId, optionId)` ohne `jetzt` auf; Kap. 6 und der Code haben den Parameter | [Übung 3, Services](../Uebung3.md#services), [Übung 3, Kap. 6](../Uebung3.md#das-domänenmodell-im-code) |
| W13 | Tabelle 2 und Kap. 7 in Übung 3 führen „Person verifiziert“, „Wählerverzeichnis erstellt“ und „Abstimmung gestartet“ als von der Stimmabgabe empfangene Events. Laut V3 fragt sie Berechtigung und Zeitraum synchron ab; `WaehlerverzeichnisErstellt` verlässt `identity` nie | [Übung 3, Contexts nach Ablaufphasen][u3tab2], [V3](Entscheidungen.md#v3--interne-events-und-integration-events) |
| W14 | V2 sagt, die Aggregate Root erzeugt Events. Der Event-Katalog lässt `ErgebnisErmittelt` durch den `AuswertungsService` entstehen; `Ergebnis` ist laut Übung 3 ein Read Model und hat keine Root | [Übung 4, Event-Katalog][u4ev], [Übung 3, Read Model](../Uebung3.md#read-model-ergebnis-context-ergebnisverwaltung) |
| W15 | Das Event Storming führt das Ablaufdatum des Einladungscodes als offene Frage; Kap. 4 legt `ablaufdatum` als Attribut mit Invariante bereits fest. Die Gültigkeitsdauer ist nirgends festgelegt | [Übung 3, Phase 1][u3p1], [Übung 3, Aggregates](../Uebung3.md#aggregates) |
| W16 | Der Kommentar in `shared/events.py` zitiert A15 mit „keine Events ohne Erzeuger“. A15 selbst begründet das Weglassen mit fehlenden Aufrufern und Empfängern | [events.py](../../src/modernesoftwarentwicklungws26/shared/events.py), [A15](Entscheidungen.md#abweichungen-a1a17) |
| W17 | Übung 4, Aufgabe 2 schreibt, die Testsuite von `identity` schlage „derzeit beim Import fehl“, und nennt den alten Modulpfad. Auf `main` besteht die Suite ([Prüfläufe](Implementierung.md#prüfläufe)) | [Übung 4, Finale Testsuite](../Uebung4.md#finale-testsuite) |

[c-revert]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6437af2832c4f6a2c9b9650b126cdd7b5787f704
[code-mem]: ../../src/modernesoftwarentwicklungws26/stimmabgabe/infrastructure/in_memory_stimmzettel_repository.py
[code-src]: ../../src/modernesoftwarentwicklungws26/
[code-svc]: ../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/stimmabgabe_service.py
[code-tok]: ../../src/modernesoftwarentwicklungws26/stimmabgabe/domain/service/waehler_token_service.py
[u2ci]: ../Uebung2.md#2-einrichtung-der-cicd-pipeline
[u3]: ../Uebung3.md
[u3p1]: ../Uebung3.md#phase-1-onboarding
[u3p2]: ../Uebung3.md#phase-2-vorbereiten
[u3p4]: ../Uebung3.md#phase-4-abschließen
[u3pak]: ../Uebung3.md#paketstruktur-beispiel-benutzerverwaltung
[u3tab2]: ../Uebung3.md#contexts-nach-ablaufphasen
[u3tok]: ../Uebung3.md#offener-punkt-erzeugung-des-waehlertoken
[u3vo]: ../Uebung3.md#value-objects
[u3vor]: ../Uebung3.md#vorgehen
[u4ev]: ../Uebung4.md#die-wichtigsten-domain-events
[u4py]: ../Uebung4.md#anpassung-auf-python
[u4r]: ../Uebung4.md#4-tests-erweiterung-und-refaktorisierung-tdd-schritt-3
[u4s]: ../Uebung4.md#a-schwachstellen-die-das-llm-gefunden-hat
[u4seq]: ../Uebung4.md#angepasste-entwicklungsreihenfolge
[u4zyk]: ../Uebung4.md#tdd-zyklen
[u4l380]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/documentation/Uebung4.md#L380
[u5abst]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/Abstimmung.html#L770-L785
[u5abst2]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/Abstimmung.html#L1032
[u5ueb]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/%C3%9CbersichtAbstimmungen%2BLogin.html
