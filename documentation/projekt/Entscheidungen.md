# Entscheidungen

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01. Was die Statuswerte bedeuten, steht in der [README](README.md#was-bedeutet-welcher-status).

Zuerst kommt die Übersicht, danach zu jeder Entscheidung kurz, worum es ging und warum wir uns so entschieden haben. Der Status steht nur in den Tabellen. V, A, R und V-A bis V-C stammen aus [Übung 4](../Uebung4.md), die E-Nummern haben wir hier ergänzt. Erwähnt ein Abschnitt keine Alternativen, sind auch keine dokumentiert.

## Übersicht

| ID | Entscheidung | Status | Branch | Quelle |
|---|---|---|---|---|
| V1a | Ein Name pro Context, im Code | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V1b | Dieselben Namen auch in den Übungstexten | `offen` | – | [Übung 4][u4v] |
| V2a | Das Aggregate erzeugt unveränderliche Events | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V2b | Der Service veröffentlicht sie | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V3a | Interne Events brauchen keinen Publisher | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V3b | Zwei Integration-Events mit einfachem Publisher | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V4a | Events mit Angaben zur auslösenden Person | `verworfen` | – | [Übung 4][u4v] |
| V4b | Events tragen nur den Zeitpunkt | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V5a | Verifizierung auf zwei Transaktionen verteilen | `verworfen` | – | [Übung 4][u4v] |
| V5b | `verifiziere()` darf zwei Aggregates ändern | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V6a | Den Core zuerst bauen, mit Test-Doubles | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V6b | Danach die echten Adapter | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V7a | Der Core fragt `ist_offen` über einen Port ab | `umgesetzt (main)` | main | [Übung 4][u4v] |
| V7b | „Offen“ an einer Stelle definieren, `pruefe_zeitplan` | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| V8 | `StichtagErreicht` nur einmal melden | `entworfen, nicht gebaut` | – | [Übung 4][u4v] |
| R1 | Zwischenergebnisse während der Abstimmung | `offen` | main | [Übung 4][u4r] |
| R2 | Zeitpunkte nur mit Zeitzone | `umgesetzt (main)` | main | [Übung 4][u4r] |
| R3 | Regex des Einladungscodes aus Konstanten bauen | `umgesetzt (main)` | main | [Übung 4][u4r] |
| R4 | `main()` aus der Projektvorlage | `offen` | main | [Übung 4][u4r] |
| V-A | Jede Klasse prüft für sich | `überholt` | – | [Übung 4][u4va] |
| V-B | Gemeinsame Basisklasse für Regex-Prüfungen | `verworfen` | – | [Übung 4][u4va] |
| V-C | Hilfsfunktion `_pruefe` | `umgesetzt (main)` | main | [Übung 4][u4va] |
| E1 | Python statt Java | `umgesetzt (main)` | main | [Übung 4][u4py] |
| E2 | GitHub Actions als CI | `umgesetzt (main)` | main | [Übung 2][u2ci] |
| E3a | Django als Grundlage | `überholt` | – | [Commit `8e97ba6`][c-django] |
| E3b | Django wieder entfernen | `umgesetzt (main)` | main | [Commit `6437af2`][c-revert] |
| E4 | uv, Ruff, pytest und pytest-cov | `umgesetzt (main)` | main | [pyproject.toml](../../pyproject.toml) |
| E5a | `WaehlerToken` per HMAC | `umgesetzt (main)` | main | [Übung 4][u4zyk] |
| E5b | Ein eigenes Geheimnis pro Abstimmung | `entworfen, nicht gebaut` | – | [Übung 3][u3tok] |
| E5c | Blinde Signaturen | `verworfen` | – | [Übung 3][u3tok] |
| E5d | Woher das Geheimnis im Betrieb kommt | `offen` | – | [Übung 4][u4v] |
| E6a | `MeldeId` als Value Object | `umgesetzt (main)` | main | [Übung 4][u4meld] |
| E6b | Einladungscode und Konto an die `MeldeId` binden | `entworfen, nicht gebaut` | – | [Übung 3][u3bes] |
| E7a | Wahlberechtigung pro Abstimmung prüfen | `umgesetzt (main)` | main | [Übung 3][u3bes] |
| E7b | Wählerverzeichnis zum Stichtag | `entworfen, nicht gebaut` | – | [Übung 3][u3bes] |
| E8 | `PersonId` und `Stimmzettel` trennen | `umgesetzt (main)` | main | [Übung 3][u3bes] |
| E9 | mypy und import-linter | `umgesetzt (nur uebung4)` | uebung4 | [Übung 4 auf uebung4][u4-5] |
| E10a | Contexts als Packages, Ports beim Aufrufer | `umgesetzt (main)` | main | [Übung 3][u3vor] |
| E10b | Packages `abstimmung` und `auswertung` | `entworfen, nicht gebaut` | – | [Übung 3][u3vor] |
| E11 | Zeit als Parameter `jetzt` | `umgesetzt (main)` | main | [Übung 3][u3vor] |
| E12 | Kleiner Shared Kernel | `umgesetzt (main)` | main | [Übung 3][u3cm] |
| E13a | Zuerst im Arbeitsspeicher speichern | `umgesetzt (main)` | main | [Übung 3][u3rep] |
| E13b | Datenbank mit Unique-Constraints | `entworfen, nicht gebaut` | – | [Übung 3][u3rep] |
| E14 | Einladungscode: 12 Zeichen Crockford-Base32 | `umgesetzt (main)` | main | [Übung 4][u4t2] |
| E15 | HTML-Prototypen | `Prototyp (nur uebung5)` | uebung5 | [Übung 5][u5sheet] |
| E16 | Nur `MeldeId`s dauerhaft speichern | `entworfen, nicht gebaut` | – | [Übung 3][u3ifc] |
| E17 | Deployment-Plattform | `offen` | – | [Übung 2][u2dep] |

Die Abweichungen [A1–A17](#kleine-abweichungen-a1a17) und die kleineren Festlegungen [E18–E26](#kleinere-festlegungen-e18e26) haben eigene Tabellen.

## Vorschläge aus dem Review (V1–V8)

In Übung 4 haben wir unsere Planung von einem LLM prüfen lassen und die Vorschläge einzeln bewertet.

### V1: Ein Name pro Context

In Übung 3 hießen dieselben Contexts je nach Tabelle anders. Jetzt gelten überall die Package-Namen, weil das fast nichts kostet und Verwirrung in Tests und Code vermeidet. Im Code ist das so, nur der Text von Übung 3 zieht noch nicht mit.

### V2: Events sind unveränderliche Klassen

Events gab es zuerst nur in Diagrammen. Jetzt erzeugt sie das Aggregate selbst, genau dort, wo die Regel geprüft wird. So lassen sie sich direkt testen. Der `Stimmzettel` macht das schon. Dass der Service die Events abholt und veröffentlicht, fehlt noch: Es gibt niemanden, der sie empfangen würde (A15).

### V3: Interne Events und Integration-Events

Nur zwei Events stoßen wirklich einen anderen Context an: `StichtagErreicht` und `AbstimmungBeendet`. Alles andere fragt die Stimmabgabe direkt ab. Deshalb reicht ein einfacher Publisher im selben Prozess, einen Message Broker brauchen wir nicht. Gebaut sind weder die beiden Events noch der Publisher.

### V4: Keine Personendaten in Events

Vorgeschlagen war, in jedem Event zu speichern, wer es ausgelöst hat. Bei `StimmeAbgegeben` wäre damit das Wahlgeheimnis weg. Wir haben das abgelehnt, Events tragen nur den Zeitpunkt, und ein Test passt darauf auf.

### V5: Verifizierung in einem Schritt

Eigentlich ändert bei uns eine Transaktion nur ein Aggregate. `verifiziere()` braucht aber zwei, Einladungscode und Person. Würde man das auf zwei Schritte verteilen und der zweite schlüge fehl, wäre der Code verbraucht und die Person trotzdem nicht verifiziert. Darum bleibt es eine bewusste Ausnahme. Den Service dazu gibt es noch nicht.

### V6: Der Core zuerst

Übung 3 wollte erst die anderen Contexts bauen. Wir haben es umgedreht, weil im Core das größte Risiko steckt und seine Nachbarn sich im Test ersetzen lassen. Das hat sich gelohnt: Als Übung 3 überarbeitet wurde, änderte sich im Service nur eine Zeile und im Test das Double. Die echten Adapter fehlen noch.

### V7: „Offen“ nur an einer Stelle

Ob eine Abstimmung offen ist, stand an zwei Stellen: im Status und im Zeitraum. Künftig soll beides zusammen gelten, und eine Methode `pruefe_zeitplan(jetzt)` startet und beendet fällige Abstimmungen. Einen Scheduler haben wir vorerst verworfen, ein echter Zeitgeber kommt erst mit der Oberfläche. Der Core fragt schon über den Port ab, der Context `abstimmung` fehlt.

### V8: Den Stichtag nur einmal melden

Sonst würde bei jedem Lauf nach dem Stichtag wieder dasselbe Event entstehen. Die Abstimmung soll sich deshalb selbst merken, dass sie ihn gemeldet hat. Das folgt aus V2 und ist noch nicht gebaut.

## Befunde aus dem Refactoring (R1–R4)

### R1: Zwischenergebnisse während der Abstimmung

`zaehle_stimmen` zählt jederzeit, auch solange noch abgestimmt wird. Übung 4 stuft das als Risiko für das Wahlgeheimnis und als mögliche Beeinflussung ein. Ob es so bleiben soll, ist eine fachliche Frage, die wir noch klären müssen. Eine Änderung bräuchte den Parameter `jetzt` und würde die Schnittstelle `StimmenAbfrage` ändern.

### R2: Zeitpunkte nur mit Zeitzone

`Stimmzettel.aendern` stürzte ab, wenn Zeitpunkte mit und ohne Zeitzone aufeinandertrafen. Jetzt werden Zeitpunkte ohne Zeitzone gleich abgelehnt, zwei Tests sichern das ab.

### R3: Regex aus Konstanten

Alphabet und Länge des Einladungscodes standen doppelt im Code. Jetzt stehen sie einmal, und die Regex wird daraus gebaut. Damit ist auch A6 erledigt.

### R4: `main()` aus der Projektvorlage

Die Startfunktion gibt nur „Hello from …“ aus, und in der `pyproject.toml` steht noch „Add your description here“. Wir haben das zurückgestellt, weil auch README und Test daran hängen.

## Wie Value Objects prüfen (V-A bis V-C)

Drei Varianten standen zur Wahl, alle bestanden dieselben Tests. Einzeln prüfen (V-A) hieß dreimal derselbe Code. Eine Basisklasse (V-B) passt nur zu Klassen mit einem Feld, und `Adresse` hat vier. Geworden ist es die Hilfsfunktion `_pruefe` (V-C): eine Zeile pro Prüfung, einheitliche Meldungen, keine Vererbung.

## Weitere Entscheidungen (E1–E17)

### E1: Python statt Java

Das Aufgabenblatt rechnet mit Java, wir arbeiten seit dem ersten Setup ([`a5fb2ae`][c-py]) mit Python. Begründung nicht dokumentiert: Übung 4 kündigt einen Satz dazu an, er steht aber weder auf `main` noch auf `uebung4`. In [Übung 2](../Uebung2.md#fragen-die-noch-gelärt-werden-müssen) kam auch Dart zur Sprache. Die Java-Werkzeuge haben wir durch Python-Entsprechungen ersetzt (A1).

### E2: GitHub Actions

Unser Repository liegt ohnehin auf GitHub. Wir brauchen kein weiteres Konto und keinen Server, und das Ergebnis steht direkt im Pull Request. Jenkins hätten wir selbst hosten müssen, für GitLab hätte das Repository umziehen müssen.

### E3: Django wieder entfernt

Am 20.10. kam ein Django-Setup auf `main`, drei Tage später haben wir es zurückgenommen und kurz darauf mit einem schlanken Python-Setup ([`4fe272c`][c-min]) neu angefangen. Begründung nicht dokumentiert, die Commit-Nachricht nennt nur, was rückgängig gemacht wurde. Übung 2 beschreibt bis heute das alte Setup ([W3](OffenePunkte.md#widersprüche)).

### E4: uv, Ruff, pytest

Mit `uv.lock` laufen CI und Rechner in derselben Umgebung, und um die Formatierung muss sich im Review niemand mehr kümmern. Warum es genau diese Werkzeuge wurden: Begründung nicht dokumentiert.

### E5: WaehlerToken per HMAC

Wir brauchen drei Dinge zugleich: höchstens eine Stimme, eine änderbare Stimme und keinen Namen am Stimmzettel. Das Token löst das. Es wird als `HMAC-SHA256(geheimnis, person_id + abstimmung_id)` berechnet, ist also immer gleich, aber ohne das Geheimnis nicht zurückzurechnen. Blinde Signaturen würden die größte Lücke schließen, sprengen laut Übung 3 aber den Rahmen. Das Format darf sich nie mehr ändern, und einige [Restrisiken](OffenePunkte.md#restrisiken-beim-wahlgeheimnis) bleiben. Übung 3 sah ein Geheimnis pro Abstimmung vor, gebaut ist eines pro Service ([W2](OffenePunkte.md#widersprüche)).

### E6: Bindung an die MeldeId

Hinge der Einladungscode nur an der Adresse, könnte jede Person im Haushalt jeden Code dieser Adresse einlösen, und Namen abzugleichen ist fehleranfällig. Deshalb gehört jeder Code zu genau einem Eintrag im Melderegister. Gebaut ist bisher nur das Value Object. Wer den Brief einer anderen Person an sich nimmt, kann deren Code trotzdem einlösen, wie bei der Briefwahl.

### E7: Wählerverzeichnis zum Stichtag

Verifizieren muss man sich nur einmal. Wer bei einer Abstimmung mitmachen darf, steht jeweils neu im Wählerverzeichnis. Wer wegzieht, fehlt beim nächsten Mal einfach darin, ohne dass jemand etwas tun muss. Der Core prüft das schon pro Abstimmung, das Verzeichnis selbst fehlt.

### E8: Person und Stimmzettel sind getrennt

Am Stimmzettel steht ein Token statt einer `PersonId`, und Namen oder `MeldeId`s sieht der Core nie. So schützt schon der Aufbau das Wahlgeheimnis. Eine direkte Verbindung zwischen Person und Stimmzettel haben wir bewusst nie modelliert.

### E9: mypy und import-linter

Unser Code hielt die Architekturregeln ein, aber nichts erzwang sie: Ein Import von `MeldeId` in `stimmabgabe` wäre durch jede Prüfung gekommen. Jetzt prüfen das vier import-linter-Verträge, und mypy kontrolliert, ob jede Implementierung und jedes Test-Double zum `Protocol` passt. Laut Übung 4 haben wir das mit fünf absichtlichen Verstößen ausprobiert, als Test liegen sie nicht im Repository.

### E10: Contexts als Packages mit Ports

Jeder Context ist ein eigenes Package und beschreibt selbst, was er von anderen braucht. So kommt die Domäne ohne Framework aus und lässt sich mit Doubles testen. `identity` und `stimmabgabe` gibt es, die anderen beiden noch nicht.

### E11: Zeit als Parameter

Kein Aggregate schaut selbst auf die Uhr, der Zeitpunkt kommt als `jetzt` herein. Sonst ließen sich Fristen nicht testen.

### E12: Kleiner Shared Kernel

In `shared` liegt nur, was Context-Grenzen überquert. So müssen `identity` und `abstimmung` einander nicht importieren. Die `StimmzettelId` gehört deshalb nicht hinein (A8).

### E13: Zuerst im Arbeitsspeicher

Die Domäne soll nicht wissen, wie gespeichert wird, und auch [Übung 5][u5sheet] verlangt weiter ein In-Memory-Repository. Der Preis: Nach dem Beenden ist alles weg, und ohne Unique-Constraint kann bei gleichzeitigen Anfragen eine Stimme doppelt durchrutschen.

### E14: Der Einladungscode

Übung 3 verlangte nur „feste Länge, zufällig erzeugt“. Zwölf Zeichen Crockford-Base32 ergeben etwa 1,15 · 10¹⁸ Möglichkeiten, ohne verwechselbare Zeichen wie `I` und `1`. Erzeugt werden sie mit `secrets`, weil `random` vorhersagbar wäre.

### E15: HTML-Prototypen

Für Übung 5 sind zwei statische Seiten entstanden, die [Übersicht][u5-ueb] und die [Detailseite][u5-abst], ohne Framework und ohne Backend. Begründung nicht dokumentiert.

### E16: Datensparsamkeit

Aus dem Melderegister sollen nur die `MeldeId`s dauerhaft gespeichert werden. Name und Adresse dienen einmalig dem Druck der Einladungsbriefe.

### E17: Wo läuft das später?

Übung 2 vergleicht PaaS-Anbieter, einen eigenen VPS und Self-Hosting. GitHub Pages fiel weg, weil es nur statische Seiten ausliefert. Entschieden haben wir noch nichts, und die Überlegungen gingen noch von Django aus.

## Kleine Abweichungen (A1–A17)

Hier sind wir von der Vorgabe abgewichen. Die Gründe stehen in [Übung 4][u4a].

| ID | Was wir anders machen | Status | Branch | Quelle |
|---|---|---|---|---|
| A1 | pytest und Python-Mittel statt JUnit und Java | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A2 | Regexes vorab kompilieren | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A3 | Adressfelder in einer Schleife prüfen | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A4 | Falscher Typ ergibt `TypeError` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A5 | Factory `EinladungscodeWert.neu()` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A6 | Alphabet steht doppelt im Code (durch R3 erledigt) | `überholt` | – | [Übung 4][u4a] |
| A7 | Factory-Tests erst in Aufgabe 3 | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A8 | `StimmzettelId` liegt in `stimmabgabe` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A9 | Gemeinsame Basisklasse `EntitaetsId` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A10 | `[0-9]` statt `\d` bei der PLZ | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A11 | Paketstruktur nach Übung 3, `PersonId` in `shared` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A12 | pytest mit `--import-mode=importlib` | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A13 | IDs und `Stimme` prüfen ihren Typ selbst | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A14 | Geheimnis mit mindestens 32 Bytes | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A15a | `findeNachId` und `StimmeGeaendert` weggelassen | `entworfen, nicht gebaut` | – | [Übung 4][u4a] |
| A15b | Events werden nicht veröffentlicht | `entworfen, nicht gebaut` | – | [Übung 4][u4a] |
| A16 | `abgeben` bekommt `jetzt`, mit Zeitzone | `umgesetzt (main)` | main | [Übung 4][u4a] |
| A17 | `MeldeId` prüft mit `_pruefe` | `umgesetzt (main)` | main | [Übung 4][u4a] |

## Kleinere Festlegungen (E18–E26)

| ID | Was und warum | Status | Branch | Quelle |
|---|---|---|---|---|
| E18 | Testordner spiegeln `src`. Begründung nicht dokumentiert | `umgesetzt (main)` | main | [Commit `d24d8a6`][c-tests] |
| E19 | `ValueError` statt eigener Exceptions, weil jeder Negativtest genau eine Bedingung abschaltet | `umgesetzt (main)` | main | [Übung 4][u4zyk] |
| E20 | Kein Test, ob `secrets` benutzt wird. Das gehört ins Review, sonst hängt der Test am Code | `umgesetzt (main)` | main | [Übung 4][u4zyk] |
| E21 | `Abstimmungsoption` ist eine Entity, weil Stimmzettel dauerhaft auf sie zeigen. `Ergebnis` ist nur ein Read Model, weil es keine Regeln schützt | `entworfen, nicht gebaut` | – | [Übung 3][u3agg] |
| E22 | Admins stimmen nie ab. Begründung nicht dokumentiert | `entworfen, nicht gebaut` | – | [Übung 3][u3agg] |
| E23 | Kein eigenes Format für die `MeldeId`, das könnte echte Einträge ablehnen | `umgesetzt (main)` | main | [Übung 4][u4meld] |
| E24 | Feature-Branches und Pull Requests, damit jede Änderung vorher geprüft wird. Die ersten Commits und die Django-Rücknahme stehen ohne Merge-Commit auf `main` | `umgesetzt (main)` | main | [Übung 2][u2pr] |
| E25 | Test vor Code, damit jede Regel einen Test bekommt. In der Historie zeigt sich das bei den ersten Value Objects ([`6aef3fb`][c-tdd1] vor [`38ff58b`][c-tdd2]), danach liegen Tests und Code in denselben Commits | `umgesetzt (main)` | main | [Übung 3][u3vor] |
| E26 | Deutsche Fachbegriffe ohne Umlaute, Methoden nach PEP 8. Warum deutsch: Begründung nicht dokumentiert | `umgesetzt (main)` | main | [Übung 3][u3code] |

## Übung 5 (E27 ff.)

Festgelegt vor Beginn von Übung 5. Begründungen und Abweichungen (A25 ff.) stehen in [Übung 5][u5fest], hier nur die Übersicht.

| ID | Entscheidung | Status | Branch | Quelle |
|---|---|---|---|---|
| E27 | SonarQube Cloud analysiert in der CI, das Quality Gate ist nur informativ (A26). Wartet noch auf die Einrichtung in SonarQube Cloud, bis dahin E33 | `umgesetzt (nur uebung5)` | uebung5 | [Übung 5][u5fest] |
| E28 | Oberfläche mit Streamlit im Package `oberflaeche`, geprüft wie der übrige Code (A25) | `entworfen, nicht gebaut` | – | [Übung 5][u5fest] |
| E29 | Die Oberfläche zeigt Ergebnisse nur nach Ende und Veröffentlichung. R1 bleibt für `StimmenAbfrage` offen | `entworfen, nicht gebaut` | – | [Übung 5][u5fest] |
| E30 | Die Oberfläche bietet nur Funktionen für Bürgerinnen und Bürger. Abstimmungen kommen aus Beispieldaten, Ergebnisse werden sofort veröffentlicht | `entworfen, nicht gebaut` | – | [Übung 5][u5fest] |
| E31 | Fachsprache aus Übung 3 auch in der Oberfläche, keine Kategorie, „Bürgerstimme“ nur als Produktname (beantwortet F6) | `entworfen, nicht gebaut` | – | [Übung 5][u5fest] |
| E32a | Zweigabdeckung dauerhaft erzwingen | `umgesetzt (nur uebung5)` | uebung5 | [Übung 5][u5cov] |
| E32b | Einmalig Mutationstests (mutmut, A27) | `umgesetzt (nur uebung5)` | uebung5 | [Übung 5][u5mut] |
| E33 | Metriken vorerst lokal mit radon, flake8-cognitive-complexity, pylint und Ruff, solange SonarQube Cloud nicht eingerichtet ist (A28) | `umgesetzt (nur uebung5)` | uebung5 | [Übung 5][u5met] |
| E34 | `demo.main` aufgeteilt in `verdrahte()` und die Klasse `Menue` (M1). Ein Value Object `Zeitraum` (M2) würde A20 zurücknehmen und ist offen | `umgesetzt (nur uebung5)` | uebung5 | [Übung 5][u5m] |

[u5fest]: ../Uebung5.md#festlegungen-vor-beginn
[u5cov]: ../Uebung5.md#zweigabdeckung
[u5mut]: ../Uebung5.md#mutationstests
[u5met]: ../Uebung5.md#lokale-messung-ohne-sonar-vorher
[u5m]: ../Uebung5.md#vorschläge-des-llm-m1m5

[u2ci]: ../Uebung2.md#1-einführung-in-cicd
[u2dep]: ../Uebung2.md#4-deployment-konzepte
[u2pr]: ../Uebung2.md#5-branching-und-pull-requests-in-verbindung-mit-cicd
[u3agg]: ../Uebung3.md#aggregates
[u3bes]: ../Uebung3.md#besonderheiten
[u3cm]: ../Uebung3.md#context-map
[u3code]: ../Uebung3.md#das-domänenmodell-im-code
[u3ifc]: ../Uebung3.md#schnittstellen-zwischen-den-contexts
[u3rep]: ../Uebung3.md#repositories
[u3tok]: ../Uebung3.md#offener-punkt-erzeugung-des-waehlertoken
[u3vor]: ../Uebung3.md#vorgehen
[u4a]: ../Uebung4.md#abweichungen-von-der-vorgabe
[u4meld]: ../Uebung4.md#nachtrag-meldeid
[u4py]: ../Uebung4.md#anpassung-auf-python
[u4r]: ../Uebung4.md#4-tests-erweiterung-und-refaktorisierung-tdd-schritt-3
[u4t2]: ../Uebung4.md#vom-llm-vorgeschlagene-testfälle-auszug
[u4v]: ../Uebung4.md#b-c-verbesserungsvorschläge-des-llm-und-unsere-bewertung
[u4va]: ../Uebung4.md#implementierungsvarianten
[u4zyk]: ../Uebung4.md#tdd-zyklen
[u4-5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/documentation/Uebung4.md#L378-L389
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
