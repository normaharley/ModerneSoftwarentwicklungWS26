*Master Medieninformatik (online) // Moderne Softwareentwicklung // Übungen*

---

# Übung 5: Software- und Architekturmetriken für Codequalität und Architekturoptimierung

**Ziel:** In dieser Übung analysieren Sie die Qualität des Codes, den Sie im Übungsblatt 4 erstellt haben, mithilfe von Metriken und gezielten LLM-Einsätzen zur Unterstützung. Sie setzen auf den Erkenntnissen des letzten Übungsblatts auf, um gezielte Verbesserungen durchzuführen und erste Frontend-Komponenten zu entwickeln. Der Schwerpunkt liegt auf der Anwendung von Metriken und Tools sowie dem Nutzen von LLM für den Entwicklungsprozess.

**Relevante Lerneinheiten:** MET + CCD

## Aufgaben

1. **Überblick und Anwendung einfacher Metriken:** Analysieren Sie die grundlegenden Metriken Ihres Codes, wie Methodenanzahl und Parameteranzahl pro Methode, um erste Schwachstellen aufzudecken. Nutzen Sie ein Metrik-Tool wie SonarQube oder ein IDE-Plugin (z. B. IntelliJ Metrics), um die wichtigsten Werte zu erfassen.
   **Ziel:** Erste Erkenntnisse über komplexe Codebereiche gewinnen.
   **LLM-Einsatz:** Lassen Sie sich mit einem LLM-KI-Tool mögliche Optimierungen oder Vereinfachungen vorschlagen, die durch die Metriken aufgefallen sind (z. B. Methoden zu modularisieren).

2. **Test Coverage erweitern und Code Coverage verbessern:** Erhöhen Sie die Testabdeckung gezielt für kritische Bereiche Ihrer Anwendung und erweitern Sie bestehende Tests, um eine höhere Testabdeckung (z. B. 80 %) zu erreichen. Verwenden Sie dazu ein Coverage-Tool wie JaCoCo, um Abdeckungswerte zu identifizieren und entwickeln Sie spezifische Tests für komplexe Bereiche.
   **Ziel:** Erhöhte Testabdeckung und Sicherstellung der Qualität zentraler Logikkomponenten.
   **LLM-Einsatz:** Fragen Sie das LLM nach Testideen oder Edge-Case-Vorschlägen für besonders komplexe Methoden.

3. **Technical Debt und Regelverletzungen mit LLM analysieren:** Analysieren Sie mithilfe eines Tools wie SonarQube die technische Schuld und Regelverletzungen in Ihrem Code. Ermitteln Sie dazu technische Schulden in den Bereichen Code-Duplizierung oder veraltete Abhängigkeiten und kategorisieren Sie diese nach Schweregrad. Besprechen Sie mit einem LLM die Ergebnisse und lassen Sie sich Empfehlungen zur Schuldenreduktion geben.
   **Ziel:** Reduktion technischer Schulden und Verbesserung der Codequalität.
   **Output:** Dokumentation der aktuellen technischen Schuld und Maßnahmen zur Reduzierung, basierend auf LLM-Vorschlägen.

4. **Frontend-Entwicklung und Erweiterung der Anwendung:** Entwickeln Sie eine einfache Benutzeroberfläche für Ihr System, beispielsweise zur Erfassung und Verwaltung von Patientendaten und Terminen. Erstellen Sie eine kleine Benutzeroberfläche mit JavaFX (Desktop) oder JavaScript/HTML (Web) und binden Sie die wichtigsten Backend-Funktionen ein. Testen Sie UI-Komponenten und binden Sie das LLM ein, um UI-Design-Ideen oder Code-Verbesserungen zu erhalten.
   **Ziel:** Einfache, funktionale Benutzeroberfläche, die zentralen Backend-Funktionalitäten zugänglich macht.

5. **Reflexion zum Einsatz von Metriken und LLM:** Reflektieren Sie über den Einfluss von Metriken und den Einsatz des LLM auf Ihre Codequalität und Frontend-Entwicklung. Schreiben Sie eine kurze Reflexion über die gewonnenen Erkenntnisse und den Mehrwert des LLM-Einsatzes für Ihren Entwicklungsprozess.
   **Ziel:** Vertieftes Verständnis für Metriken und KI-gestützte Entwicklung.
   **Output:** Kurze Reflexion (200–300 Wörter) über Ihre Erfahrungen mit Metriken und dem LLM.

## Hinweise

- Verwenden Sie regelmäßig das LLM, um Fragen zu Verbesserungen und alternativen Lösungsansätzen zu stellen.
- Halten Sie Ihre Reflektion zum LLM-Einsatz fest und dokumentieren Sie, bei welchen Aufgaben das LLM die Entwicklung am meisten unterstützt hat.
- Arbeiten Sie weiterhin mit einem In-Memory-Repository, um Daten vorübergehend zu speichern. Eine persistente Datenbankintegration, Build-Management sowie das Deployment werden in den kommenden Wochen behandelt.

## Abgabe (optional)

Im Git-Repository bis zum 21.11.26 zur Verfügung stellen.

---

*Prof. Dr. S. Ipek-Ugay*

---

## Bearbeitung

**Werkzeug für alle Aufgaben:** Claude (Opus 5.5) in Claude Code, VS Code. Das LLM schlägt vor und begründet. Jede Aussage prüfen wir nach (Messung, Skript oder Test), bevor wir sie übernehmen, und halten fest, was wir übernommen oder abgelehnt haben.

### Festlegungen vor Beginn

Zuerst hat das LLM einen Plan für alle fünf Aufgaben erstellt und dabei die Fragen gesammelt, die das Team entscheiden muss. Entschieden haben wir:

| Thema | Entscheidung | Begründung |
|---|---|---|
| Metrik-Werkzeug (Aufgaben 1 und 3) | SonarQube Cloud, ausgeführt in der CI. Das Quality Gate ist zunächst nur informativ | Vom Aufgabenblatt vorgeschlagen. Für einen eigenen SonarQube-Server fehlen lokal Docker und Java |
| Coverage (Aufgabe 2) | Zweigabdeckung dauerhaft erzwingen, dazu einmalig Mutationstests | Die Zeilenabdeckung liegt schon bei 100 % (348 Tests), das Ziel von 80 % ist erreicht. Sie sagt aber nicht, ob die Tests einen Fehler bemerken würden |
| Ort des Frontends (Aufgabe 4) | Der Streamlit-Code zieht ins Package (`oberflaeche`) und wird geprüft wie der übrige Code: mypy, 100 % Coverage, import-linter | Bisher prüfte nur Ruff `frontend/Übersicht.py`, und `streamlit` fehlte in den Abhängigkeiten |
| Zwischenergebnisse (R1) in der Oberfläche | Prozente nur bei beendeten **und** veröffentlichten Abstimmungen. Für die Schnittstelle `StimmenAbfrage` bleibt R1 offen | Der Prototyp zeigt bei einer laufenden Abstimmung „Ja 65 %“. Ein Zwischenstand kann beeinflussen, wie andere abstimmen |
| Umfang der Oberfläche | Nur Funktionen für Bürgerinnen und Bürger. Abstimmungen kommen aus Beispieldaten, das Ergebnis wird wie in `demo.py` direkt nach dem Ende veröffentlicht | Wer Abstimmungen anlegen darf (ADMIN-Prüfung, wer Admins anlegt), ist weiter offen |
| Begriffe | Fachsprache aus Übung 3 („Abstimmung“), keine Kategorie, die Optionen kommen aus der Abstimmung. „Bürgerstimme“ bleibt nur als Produktname | V1. „Bürgerbegehren“ ist rechtlich ein von Bürgern angestoßenes Verfahren, eVote führt Bürgerbefragungen durch. Kategorien kennt das Modell nicht (F6, W6) |
| Dokumentation | diese Datei, [AGENTS.md](../AGENTS.md) und sofort auch [projekt/](projekt/README.md) | Neue Entscheidungen sollen nicht erst nach dem Merge sichtbar sein |

**Kennungen in dieser Datei:** M = Befund aus den Metriken (Aufgabe 1), T = Testidee (Aufgabe 2), D = technische Schuld (Aufgabe 3), U = Entscheidung zur Oberfläche (Aufgabe 4). Abweichungen und TDD-Zyklen zählen weiter wie in [Übung 4](Uebung4.md): ab A25 und ab Zyklus 19.

### 1. Überblick und Anwendung einfacher Metriken

#### Einrichtung von SonarQube Cloud

SonarQube Cloud analysiert den Code nach jedem Push in der CI. So stimmen die Messwerte immer mit einem Commit überein, und Sonar bekommt die Coverage aus pytest mit, was die „Automatic Analysis“ nicht kann.

- [sonar-project.properties](../sonar-project.properties): analysiert `src` als Produktiv- und `tests` als Testcode und liest `coverage.xml`.
- [pyproject.toml](../pyproject.toml): `relative_files = true`. Ohne diese Einstellung stehen in `coverage.xml` absolute Pfade des Rechners, auf dem die Tests liefen (nachgeprüft: `/home/…/ModerneSoftwarentwicklungWS26`), und Sonar könnte die Coverage keiner Datei zuordnen.
- [ci.yml](../.github/workflows/ci.yml): Der neue Job `sonar` läuft nach `test`, holt das Coverage-Artefakt und startet den Scan. Ohne Secret `SONAR_TOKEN` (etwa vor der Einrichtung) wird der Scan übersprungen, statt die CI rot zu machen. Er wartet nicht auf das Quality Gate, ein schlechter Wert blockiert also nichts (A26).

Einrichtung durch das Team (braucht Admin-Rechte am Repository, der Free-Plan setzt ein öffentliches Repository voraus): In SonarQube Cloud das GitHub-Repository importieren, „Automatic Analysis“ abschalten, einen Token erzeugen und als Repository-Secret `SONAR_TOKEN` hinterlegen.

**Stand:** Für Aufgabe 1 haben wir zunächst lokal gemessen (A28). Für Aufgabe 3 liegt inzwischen eine SonarQube-Analyse von `main` vor. Ob der CI-Job auf `uebung5` die Coverage überträgt, ist noch offen.

#### Ergänzende Messung mit Ruff (vorher)

Sonar meldet die Parameteranzahl nur als Regelverstoß oberhalb einer Schwelle, nicht als Wert pro Methode. Deshalb haben wir beides zusätzlich mit Ruff gemessen, das das Projekt ohnehin nutzt. Die Schwellen haben wir dafür bewusst niedrig gesetzt, damit jede auffällige Funktion erscheint: `C901` (zyklomatische Komplexität) mit `max-complexity=2` und `PLR0913` (Parameter ohne `self`) mit `max-args=3`. Stand: 348 Tests, alle Funktionen in `src`.

| Funktion | Komplexität | Parameter |
|---|---|---|
| `demo.main` | **19** | 0 |
| `AbstimmungService.pruefe_zeitplan` | 7 | 1 |
| `EinladungscodeService.generiere_codes_fuer_neue` | 5 | 2 |
| `StimmabgabeService._pruefe` | 4 | 4 |
| `RegistrierungsService.verifiziere` | 4 | 3 |
| `abstimmung._pruefe_zeitplan` | 4 | 3 |
| `Abstimmung.__init__` | 1 | **7** |
| `Abstimmung.erstellen` | 1 | 6 |
| `AbstimmungService.erstelle_abstimmung` | 1 | 6 |
| `Person.__init__` | 1 | 6 |
| `Einladungscode.__init__`, `Stimmzettel.__init__` | 1 | 5 |
| `Waehlerverzeichnis.__init__` | 2 | 5 |
| `StimmabgabeService.stimme_abgeben`, `stimme_aendern` | 2 | 4 |
| `RegistrierungsService.registriere` | 2 | 4 |
| `Person.registrieren`, `Waehlerverzeichnis.erstellen`, `Stimmzettel.abgeben`, `EinladungscodeService.__init__` | 1 | 4 |

Alle übrigen Funktionen haben eine Komplexität von höchstens 3 und höchstens 3 Parameter. Auffällig ist nur `demo.main`: Die Funktion ist mehr als doppelt so komplex wie die nächste, weil sie Verdrahtung, Menü und alle neun Menüpunkte in einer Schleife vereint. Die vielen Parameter stehen fast nur an Konstruktoren und Fabrikmethoden von Aggregates, die alle Attribute auf einmal entgegennehmen müssen.

#### Lokale Messung ohne Sonar (vorher)

Alle Werkzeuge laufen einmalig über `uv run --with` und werden wie mutmut (A27) keine feste Abhängigkeit. Stand: 355 Tests, nach Zyklus 26.

| Werkzeug | misst | Aufruf |
|---|---|---|
| radon 6.0.1 | zyklomatische Komplexität pro Funktion, Wartbarkeitsindex pro Datei, Codezeilen | `uv run --with radon==6.0.1 radon cc -s -a src`, ebenso `radon mi -s src` und `radon raw -s src` |
| flake8-cognitive-complexity 0.1.0 | kognitive Komplexität pro Funktion, nach dem Verfahren von SonarSource. Sonar meldet eine Funktion ab 15 (Regel S3776) | `uv run --with flake8==7.3.0 --with flake8-cognitive-complexity==0.1.0 flake8 --select CCR --max-cognitive-complexity 4 src` |
| pylint 4.2.1 | öffentliche Methoden und Attribute pro Klasse. Mit der Schwelle 0 erscheint jede Klasse | `uv run --with pylint==4.2.1 pylint src --disable=all --enable=too-many-public-methods,too-many-instance-attributes --max-public-methods=0 --max-attributes=0` |

**Überblick:** 1259 Codezeilen in `src`, 220 Funktionen, Methoden und Klassen, durchschnittliche zyklomatische Komplexität 1,8. Nur zwei Funktionen liegen über der Note A von radon (Komplexität bis 5): `demo.main` mit 20 und `AbstimmungService.pruefe_zeitplan` mit 8. radon zählt anders als Ruff auch `assert` mit, daher 20 statt 18. Der Wartbarkeitsindex liegt für jede Datei in der besten Klasse A (ab 20), am niedrigsten bei `abstimmung.py` (31,9), `demo.py` (44,0) und `person.py` (44,3).

**Kognitive Komplexität** (alle Funktionen über 4):

| Funktion | kognitiv | zyklomatisch (radon) |
|---|---|---|
| `demo.main` | **28** | 20 |
| `AbstimmungService.pruefe_zeitplan` | 10 | 8 |
| `EinladungscodeService.generiere_codes_fuer_neue` | 6 | 5 |

**Methoden und Attribute pro Klasse** (alle Klassen mit mindestens 5 Methoden). pylint zählt Properties als öffentliche Methoden. Deshalb hat das LLM die Methoden mit einem kurzen Skript nach Art aufgeteilt:

| Klasse | Methoden (mit `__init__`) | davon Properties | Fabriken | übrige öffentliche | Attribute |
|---|---|---|---|---|---|
| `Abstimmung` | 17 | 9 | 1 | 6 | 10 |
| `Person` | 12 | 5 | 2 | 4 | 9 |
| `Einladungscode` | 11 | 7 | 1 | 2 | 6 |
| `Waehlerverzeichnis` | 9 | 5 | 1 | 2 | 6 |
| `Stimmzettel` | 6 | 2 | 1 | 2 | 7 |
| `StimmabgabeService` | 6 | 0 | 0 | 4 (dazu 1 private) | 4 |

Die großen Zahlen bei den Aggregates kommen von den Properties: Lesen geht nur über `@property` ([AGENTS.md](../AGENTS.md)), jedes Attribut bringt also eine Methode mit. Keine Klasse hat mehr als 6 öffentliche Methoden mit Verhalten.

#### Vorschläge des LLM (M1–M5)

Das LLM hat aus den Messwerten Vorschläge abgeleitet. Wir haben jeden mit dem Code und den Entscheidungen aus Übung 3 und 4 abgeglichen.

| # | Befund | Vorschlag des LLM | Entscheidung |
|---|---|---|---|
| M1 | `demo.main`: Komplexität 20, kognitiv 28, rund 120 Zeilen. Verdrahtung, Beispieldaten und alle neun Menüpunkte stehen in einer Schleife | Verdrahtung in eine Funktion `verdrahte()`, das Menü in eine Klasse `Menue` mit einer Methode pro Menüpunkt, Auswahl über ein Dictionary statt `if`/`elif`. Die Prüfung „angemeldet?“ (dreimal) und die Abfrage der Option (zweimal) sollen nur noch einmal im Code stehen | **übernommen**, siehe unten. `verdrahte()` kann später auch die Oberfläche nutzen (Aufgabe 4) |
| M2 | `Abstimmung.__init__` hat 7 Parameter, `erstellen` und `erstelle_abstimmung` je 6 | Value Object `Zeitraum(startzeit, endzeit)`, das „Start vor Ende“ selbst prüft | **offen, entscheidet das Team.** Übung 3 sieht `erstelleAbstimmung(…, stichtag, zeitraum)` genau so vor, mit A20 sind wir bewusst davon abgewichen. Wer den Vorschlag umsetzt, nimmt A20 zurück und ändert vier Signaturen samt Tests |
| M3 | `Abstimmung` hat 17 Methoden und 10 Attribute, so viele wie keine andere Klasse | Klasse aufteilen, etwa in Inhalt und Zeitplan | **abgelehnt**: 9 der 17 Methoden sind Properties. Die 6 übrigen sind die Schritte des Lebenszyklus, deren Invarianten eine Root schützen muss (Übung 3, Kap. 4). Aufgeteilt gäbe es zwei Aggregates, die zusammen konsistent bleiben müssten |
| M4 | `AbstimmungService.pruefe_zeitplan`: Komplexität 7 (Ruff) bzw. 8 (radon), kognitiv 10 | je eine Hilfsmethode für Entwürfe und für aktive Abstimmungen | **abgelehnt**: liegt unter der Sonar-Schwelle von 15. Die Reihenfolge Stichtag, Start, Ende ist selbst eine Regel: Ein verspäteter Lauf führt alle drei Schritte nacheinander aus (`test_verspaeteter_lauf_fuehrt_jeden_schritt_einzeln_aus`). In einer Methode sieht man diese Reihenfolge auf einen Blick |
| M5 | Konstruktoren mit vielen Parametern: `Person` 6, `Einladungscode`, `Stimmzettel` und `Waehlerverzeichnis` je 5 | Parameter-Objekt oder Builder | **abgelehnt**: Der Konstruktor nimmt alle Attribute und prüft alle Invarianten. Angelegt wird über die Fabrikmethoden (`registrieren`, `generieren`, `abgeben`, `erstellen`) mit höchstens 4 Parametern. Ein Builder wäre ein zweiter Weg, Aggregates anzulegen, und vereinfacht keine Regel |

#### Umbau von `demo.main` (M1)

Reines Refactoring ohne neue Tests: Die drei Tests in `test_demo.py` treiben die Demo über Ein- und Ausgabe. Sie blieben unverändert grün (355/355, 100 % Zeilen- und Zweigabdeckung).

- `verdrahte(melderegister, codes_gueltig_bis)` erzeugt Repositories, Services und Adapter und abonniert die Handler. Sie gibt eine `Anwendung` zurück, die nur enthält, was das Menü braucht.
- `Menue` hat eine Methode pro Menüpunkt. `_nur_angemeldet` und `_mit_option` umschließen die Punkte 3, 5 und 6. So stehen die Prüfung „angemeldet?“ und die Abfrage der Option je nur einmal im Code.
- `main` legt nur noch das Beispiel an und führt die Schleife.

Nachgeprüft mit einem Skript außerhalb des Repositories: Die alte und die neue Demo geben bei fünf Eingabefolgen dieselbe Ausgabe aus, Zeichen für Zeichen, Eingabeaufforderungen eingeschlossen. Die Folgen enthalten auch Fehlerfälle wie doppelte Registrierung, doppelte Stimmabgabe und eine Änderung ohne vorherige Stimme.

#### Messung nach dem Umbau (nachher)

| Messwert | vorher | nachher |
|---|---|---|
| `demo.main`, zyklomatisch (radon / Ruff) | 20 / 18 | 5 / 4 |
| `demo.main`, kognitiv | 28 | 5 |
| komplexeste Funktion im Projekt | `demo.main` (20) | `pruefe_zeitplan` (8) |
| Funktionen über der Sonar-Schwelle (kognitiv über 15) | 1 | 0 |
| Durchschnitt zyklomatisch (radon) | 1,84 bei 220 Blöcken | 1,74 bei 237 Blöcken |
| Wartbarkeitsindex `demo.py` | 44,0 | 43,6 |
| Klassen mit den meisten Methoden | `Abstimmung` (17) | `Abstimmung` (17), danach `Menue` (14) |

Die Komplexität ist nicht verschwunden, sondern auf 14 kleine Methoden verteilt. Keine davon hat eine Komplexität über 3. Der Wartbarkeitsindex hat sich kaum bewegt, weil er die ganze Datei bewertet: Die Summe der Komplexität steigt sogar leicht (21 → 24, jede Methode zählt mindestens 1), die Codezeilen wachsen (125 → 173), nur das Halstead-Volumen sinkt (303 → 170). Eine einzelne Metrik belegt also keine Verbesserung. Dass `main` leichter zu lesen ist, zeigen erst die kognitive Komplexität und die kurzen Methoden.

### 2. Test Coverage erweitern und Code Coverage verbessern

**Ausgangslage:** Seit Übung 4 liegt die Zeilenabdeckung bei 100 % (348 Tests), das Ziel des Aufgabenblatts von 80 % ist also erreicht. Zeilenabdeckung zeigt aber nur, dass jede Zeile einmal lief, nicht dass jeder Weg durch ein `if` getestet ist und erst recht nicht, dass ein Test einen Fehler bemerken würde. Deshalb messen wir zwei strengere Werte (E32).

#### Zweigabdeckung

Gemessen mit `pytest --cov-branch` (coverage.py): Von 154 Zweigen war genau einer nie genommen, in `demo.main` beim Menüpunkt 8 der Fall `ergebnis is None`. Dieser Fall kann nicht eintreten, weil `AuswertungsService.veroeffentliche` ohne Ergebnis einen `ValueError` wirft. Ein Test dafür ginge nur, wenn man `veroeffentliche` fälschen würde. Wir haben den toten Zweig deshalb durch ein `assert` ersetzt, wie es dieselbe Funktion schon für `abstimmung` tut.

Die Zweigabdeckung gilt jetzt dauerhaft: `branch = true` in [pyproject.toml](../pyproject.toml) wirkt in `make check` und in der CI, und die Schwelle bleibt bei 100 %. Sonar liest die Zweige ebenfalls aus `coverage.xml` und zeigt sie als „Condition Coverage“.

Nebenwirkung auf Aufgabe 1: Die zyklomatische Komplexität von `demo.main` sinkt dadurch von 19 auf 18 (Ruff `C901`). Die Vorher-Messung in Aufgabe 1 bezieht sich auf Commit `2d4c8df`.

#### Mutationstests

Ein Mutationstest-Werkzeug baut viele kleine Fehler in den Code ein (aus `or` wird `and`, aus `<=` wird `<`, ein Argument wird `None`) und führt für jede dieser **Mutanten** die Tests aus. Schlägt kein Test fehl, hat die Mutante „überlebt“: Diesen Fehler würden unsere Tests nicht bemerken.

Werkzeug: [mutmut](https://github.com/boxed/mutmut) 3.10.0 über das ganze `src`, einmalig und lokal (A27). Konfiguration in [pyproject.toml](../pyproject.toml), Aufruf `uv run --with mutmut==3.10.0 mutmut run`, Laufzeit etwa eine Minute.

| Lauf | Mutanten | erkannt | Timeout | überlebt | davon `demo.py` | davon Fachcode | Mutation Score |
|---|---|---|---|---|---|---|---|
| vorher (Zyklus 19) | 1261 | 1012 | 1 | 248 | 124 | 124 | 80,3 % |
| nach Zyklus 25 | 1263 | 1047 | 1 | 215 | 124 | 91 | 83,0 % |
| nach Zyklus 26 | 1263 | 1082 | 1 | 180 | 124 | 56 | 85,7 % |

Der Timeout (eine Endlosschleife im Menü der Demo) zählt als erkannt. Die zwei zusätzlichen Mutanten im zweiten Lauf stammen aus der neuen Zeile in `FakeMelderegister`.

Obwohl Zeilen- und Zweigabdeckung bei 100 % lagen, blieben anfangs also 248 eingebaute Fehler unbemerkt. Nach den Zyklen 20–26 überleben im Fachcode nur noch geänderte Meldungstexte und 3 äquivalente Mutanten. Das LLM hat alle überlebenden Mutanten im Fachcode aus den Diffs (`mutmut show`) in Gruppen eingeteilt. Jede Gruppe haben wir am Code nachgeprüft:

| Gruppe | vorher | nach Z. 25 | nach Z. 26 | Bewertung |
|---|---|---|---|---|
| Nur der Wortlaut einer Meldung ändert sich (`"XX…XX"`, Groß- und Kleinschreibung) | 85 | 74 | 53 | **abgelehnt.** Unsere Tests prüfen mit `match=` bewusst nur ein Stichwort, nicht den ganzen Satz (AGENTS.md). 32 davon (Großschreibung) erkennen die neuen `match=` nebenbei |
| Echte Lücken in der Logik | 14 | 0 | 0 | **übernommen**, siehe T2–T6 |
| Meldung oder Feldbezeichnung wird `None`, weil der Negativtest kein Stichwort prüft | 22 | 14 | 0 | **übernommen**, siehe T1, T2, T6 und T7 |
| Äquivalente Mutanten: Das Verhalten ändert sich nicht | 3 | 3 | 3 | **kein Test möglich.** `WahlberechtigungAdapter`: Ein Bürger ist genau dann verifiziert, wenn er eine `MeldeId` hat, darum ist `and` statt `or` dort gleichwertig. `Person.als_admin_anlegen`: `admin._verifiziert = True` liest niemand, weil `darf_abstimmen` zuerst die Rolle prüft. Die Zeile ist wirkungslos, das ist ein Kandidat für Aufgabe 3 |
| `demo.py` | 124 | 124 | 124 | **abgelehnt.** 85 ändern Ausgabetexte, 24 Argumente von `print` oder `input`, 15 Beispieldaten oder sind gleichwertig (`secrets.token_bytes(None)` liefert ohnehin 32 Bytes, `break` statt `return` am Ende). Die Demo ist die Composition Root, ihre Texte sind keine Fachregeln. `demo.main` wird in Aufgabe 1 ohnehin umgebaut |

Die echten Lücken als Testideen (T):

| # | Lücke, die eine Mutante zeigte | Neuer oder geschärfter Test | Zyklus |
|---|---|---|---|
| T1 | Alle 8 Negativtests des `StimmabgabeService` prüften nur `pytest.raises(ValueError)`. Sie hätten auch bestanden, wenn eine **andere** Regel den Fehler wirft. Ausgerechnet im Core | `match=` mit dem Stichwort der verletzten Regel. Alle 8 blieben grün, keiner hatte bisher aus dem falschen Grund bestanden | 20 |
| T2 | `WaehlerTokenService.erzeuge_token` mit `and` statt `or`: Ist nur **ein** Argument vom falschen Typ, entstünde still ein gültiges, aber falsches Token. Der alte Test vertauschte beide | beide Fälle mit genau einem falschen Argument | 21 |
| T3 | `AuswertungsService.werte_aus` mit `<` statt `<=`: Hat **jede** Option Stimmen, würde das Ergebnis als „Stimmen für eine fremde Option“ abgelehnt. Kein Test hatte diesen Normalfall | Auswertung, bei der jede Option Stimmen hat | 22 |
| T4 | `EinladungscodeService`: `break` statt `continue` blieb unbemerkt, weil nie geprüft wurde, ob **nach** einer übersprungenen Person noch jemand einen Code bekommt | zwei Tests prüfen jetzt auch die nachfolgende Person | 23 |
| T5 | Beide Policies fragten das Melderegister mit `None` statt mit dem Stichtag ab, ohne dass ein Test fehlschlug: `FakeMelderegister` ignorierte den Stichtag. Der Test `…_zum_stichtag` prüfte ihn gar nicht | Das Double merkt sich die abgefragten Stichtage, zwei neue Tests | 24 |
| T6 | Werte gingen unbemerkt verloren: die Adresse bei der Registrierung, die Beschreibung einer Abstimmung, Id, Name, E-Mail und Passwort beim Anlegen eines Admins. Für einen Admin mit leerem Namen gab es keinen Negativtest | Prüfungen auf die übernommenen Werte, ein neuer Negativtest, `match=` an zwei Tests | 25 |
| T7 | 26 von 84 `pytest.raises` im Projekt hatten kein `match=`, entgegen AGENTS.md. Wird die Meldung oder die Feldbezeichnung `None`, bemerkte das kein Test (14 Mutanten) | 22 Tests prüfen jetzt ein Stichwort, bei Value Objects samt Feldbezeichnung (`"plz ist ungültig"`). Die beiden Anmeldetests prüfen denselben Text für unbekannte E-Mail-Adresse und falsches Passwort, so lässt sich nicht herausfinden, wer registriert ist. 4 Tests bleiben bewusst ohne `match=`: Ihren Fehler wirft Python selbst (`AttributeError` bei Unveränderlichkeit, natürlicher `TypeError` nach A4), der Wortlaut ist nicht unserer und kann sich mit der Python-Version ändern | 26 |

**LLM-Einsatz:** Das Aufgabenblatt verlangt Testideen und Edge Cases vom LLM. Statt das LLM frei nach Ideen zu fragen, haben wir es die überlebenden Mutanten auswerten lassen. So beruht jede Idee auf einem nachweisbaren Fehler, den die Tests nicht bemerkt hätten. Jede Mutante haben wir vor dem neuen Test mit `mutmut apply` eingespielt und gesehen, dass der neue Test an ihr scheitert und am unveränderten Code besteht. Für T5 hat das LLM zuerst erwogen, `FakeMelderegister` Wegzüge mit Datum simulieren zu lassen, und diesen Ansatz selbst verworfen: Damit hätte das Double eine Regel des externen Registers erfunden (AGENTS.md: keine erfundenen Regeln für Daten, die ein externes System besitzt). Das Double merkt sich stattdessen nur, wonach gefragt wurde.

#### TDD-Zyklen

Ab Zyklus 20 war der Code schon richtig, nur die Tests zu schwach. „Rot“ heißt hier: Der neue Test scheitert an der eingespielten Mutante. Nur Zyklus 24 war rot im üblichen Sinn, weil das Double eine neue Fähigkeit brauchte.

| # | Rot | Grün | Stand |
|---|---|---|---|
| 19 | `branch = true` gesetzt: Gesamtabdeckung 99,91 %, `make check` scheitert an Zweig 174→178 in `demo.py` | toten Zweig durch `assert ergebnis is not None` ersetzt | 348/348 grün, 100 % Zeilen- und Zweigabdeckung |
| 20 | T1: 8 Negativtests mit `match=`. Die 3 überlebenden Mutanten (Meldung `None`) lassen 5 davon scheitern | keine Codeänderung nötig, alle 8 grün | 348/348 grün |
| 21 | T2: 2 Tests mit genau einem falschen Argument scheitern an der Mutante `and` statt `or` | keine Codeänderung nötig | 350/350 grün |
| 22 | T3: Auswertung mit Stimmen für jede Option scheitert an der Mutante `<` statt `<=` | keine Codeänderung nötig | 351/351 grün |
| 23 | T4: 2 geschärfte Tests scheitern je an einer Mutante `break` statt `continue` | keine Codeänderung nötig | 351/351 grün |
| 24 | T5: 2 neue Tests scheitern mit `AttributeError`, `FakeMelderegister` hat kein `abgefragte_stichtage` | Das Double merkt sich jeden abgefragten Stichtag. Danach scheitern die Tests an beiden Mutanten `wahlberechtigte(None)` | 353/353 grün |
| 25 | T6: geschärfte und 2 neue Tests scheitern an 11 Mutanten in `Person`, `RegistrierungsService`, `Abstimmung` und `AbstimmungService` | keine Codeänderung nötig | 355/355 grün, 100 % Zeilen- und Zweigabdeckung |
| 26 | T7: 22 Negativtests mit Stichwort. Geprüft mit einem vollständigen mutmut-Lauf: Alle 14 Mutanten mit `None` als Meldung oder Feldbezeichnung werden erkannt, keiner überlebt neu | keine Codeänderung nötig, alle 22 grün | 355/355 grün, Mutation Score 85,7 % |

### 3. Technical Debt und Regelverletzungen mit LLM analysieren

#### Messgrundlage

Am 01.01.2027 haben wir die 22 offenen Meldungen aus SonarQube Cloud für [`main` nach Übung 4](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/tree/c303dbee34e5b1cc654c1041a495c836544c70a6) mit den gemeldeten Codezeilen verglichen. 14 Meldungen betreffen die CI (Security, C), acht die Tests (Reliability, C). Für die Wartbarkeit meldet Sonar keine offenen Punkte (A). Das Quality Gate war noch nicht berechnet, die Coverage fehlte und zwei Analysewarnungen waren offen. Die 355 bestandenen Tests und 100 % Abdeckung aus Aufgabe 2 stammen aus dem lokalen Lauf auf dem Stand von Übung 5.

#### Vier Ursachen für 22 Meldungen

| ID | Fundstelle | Sonar | Unsere Einschätzung und Empfehlung |
|---|---|---|---|
| D1 | [ci.yml](https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/c303dbee/.github/workflows/ci.yml#L14), Z. 14 und 31 | 2 × High | **Hoch.** Beide Jobs verwenden `astral-sh/setup-uv@v7`. Das Tag kann später auf einen anderen Stand zeigen. Beide Aufrufe auf denselben geprüften vollständigen Commit-Hash festlegen und Updates gezielt prüfen. |
| D2 | ci.yml, Z. 16, 18, 20, 22, 24, 33, 35 | 7 × Medium | **Mittel.** Beim Bauen aus Quellpaketen kann fremder Build-Code laufen. Vor einer Umstellung auf `--no-build` in einer frischen Umgebung prüfen, ob alle benötigten Pakete als Wheels vorliegen und sich eVote selbst noch installieren lässt. |
| D3 | ci.yml, Z. 18, 20, 22, 24, 35 | 5 × Medium | **Gering.** Beide Jobs führen bereits `uv sync --locked` aus. Die fünf folgenden `uv run`-Aufrufe können die Sperre zusätzlich mit `--locked` durchsetzen. Dadurch fällt ein Widerspruch zwischen Projektdatei und Lockdatei auch bei einzeln ausgeführten Schritten auf. |
| D4 | Tests zu Adresse, MeldeId, Events, IDs, StimmzettelId, Stimme und WählerToken | 8 × Medium | **Gering.** Links und rechts steht derselbe Ausdruck, aber jeder Aufruf wird erneut ausgeführt. Sieben Vergleiche prüfen Wertgleichheit oder Hashwerte, einer die Wiederholbarkeit der Token-Erzeugung. Testabsicht erhalten und die beiden Ergebnisse getrennt benennen. |

Sonar veranschlagt je Fundstelle 30 Minuten für D1, eine Stunde für D2 und D3 sowie fünf Minuten für D4. Das ergibt rechnerisch 13 h 40 min. Für die Planung würden wir die Änderungen pro Ursache bündeln. Eine gemeinsame Prüfung der Build-Voraussetzungen deckt beispielsweise beide CI-Jobs ab.

#### Duplizierung und Abhängigkeiten

**D5 – Zeitzonenprüfung (gering).** Sonar zeigt 0,0 % Duplizierung. Beim manuellen Vergleich auf `uebung5` fanden wir dieselbe Prüfung in `_mit_zeitzone` in drei Dateien unter `src/modernesoftwarentwicklungws26/`:

- `identity/domain/model/value_objects.py`, Z. 44
- `abstimmung/domain/model/abstimmung.py`, Z. 24
- `stimmabgabe/domain/model/stimmzettel.py`, Z. 24

Alle drei Funktionen lehnen Zeitpunkte ohne Zeitzone ab. Ändert sich diese Regel, könnten die Prüfungen auseinanderlaufen. Das LLM schlug eine gemeinsame Funktion in `shared` vor. Bei der kurzen Prüfung würden wir die drei Contexts vorerst unabhängig halten. Eine gemeinsame Funktion lohnt sich, wenn die Regel in allen drei Contexts dauerhaft gleich bleiben soll und umfangreicher wird.

**D6 – Verfügbare Updates (vorläufig gering).** Mit `uv tree --outdated` haben wir am 01.01.2027 lokal die aufgelösten Paketversionen verglichen. Die [uv.lock](../uv.lock) ist auf `main` (`c303dbee`) und `uebung5` (`ba5e44d`) identisch. Mehrfach im Baum auftauchende Pakete zählen einmal.

| Art | Paket | Gesperrt | Verfügbar |
|---|---|---|---|
| Direkt | import-linter | 2.17 | 2.18 |
| Direkt | mypy | 2.4.1 | 2.5.0 |
| Direkt | pytest | 9.1.1 | 9.2.0 |
| Direkt | ruff | 0.17.2 | 0.17.8 |
| Transitiv | grimp | 3.20 | 3.21 |
| Transitiv | markdown-it-py | 4.3.0 | 4.4.0 |
| Transitiv | pygments | 2.21.0 | 2.21.1 |
| Transitiv | packaging | 26.3 | 26.4 |
| Transitiv | coverage | 7.17.0 | 7.18.1 |

Alle neun Pakete gehören zur Entwicklungsumgebung. Die Versionsabstände allein belegen weder eine Sicherheitslücke noch einen konkreten Wartungsaufwand. Vor einem Update würden wir die Änderungshinweise prüfen, die direkten Werkzeuge einzeln aktualisieren, Änderungen der transitiven Pakete in `uv.lock` kontrollieren und jeweils `make check` ausführen.

#### Einsatz des LLM

ChatGPT hat die Meldungen gruppiert, die Fundstellen im Code verglichen und Empfehlungen vorgeschlagen. Besonders bei D4 war der Testzweck entscheidend. Im [Token-Test](../tests/stimmabgabe/domain/service/test_waehler_token_service.py#L35) muss der Service zweimal aufgerufen werden. Würde man das Ergebnis nur einmal berechnen und mit sich selbst vergleichen, könnte der Test eine unerwartete Änderung des Tokens nicht mehr erkennen. Die Empfehlungen sind noch nicht umgesetzt.

### 4. Frontend-Entwicklung und Erweiterung der Anwendung

*Noch nicht bearbeitet.*

### 5. Reflexion zum Einsatz von Metriken und LLM

*Noch nicht bearbeitet.*

---

## Abweichungen von der Vorgabe

Die Nummern setzen die Tabelle aus [Übung 4](Uebung4.md#abweichungen-von-der-vorgabe) fort.

| # | Vorgabe | Umsetzung | Begründung |
|---|---|---|---|
| A25 | Aufgabe 4: Oberfläche mit JavaFX (Desktop) oder JavaScript/HTML (Web) | Web-Oberfläche mit [Streamlit](https://streamlit.io/) in Python | Das Team hat mit Streamlit begonnen (`3f3dff6`). Die Oberfläche ruft die Services direkt im selben Prozess auf, eine eigene HTTP-Schnittstelle braucht es nicht, solange alles im Arbeitsspeicher liegt. mypy, pytest und import-linter prüfen sie wie das Backend. |
| A26 | AGENTS.md: eine neue Prüfung kommt in `make check` **und** in die CI | SonarQube Cloud läuft nur in der CI, das Quality Gate blockiert nicht | Die Analyse braucht den Server von SonarQube Cloud und lässt sich lokal nicht ausführen. Solange das Gate nur in der CI wirkt, wäre es eine Prüfung, die man lokal nicht reproduzieren kann. Deshalb bleibt es vorerst informativ. |
| A27 | AGENTS.md: ein neues Werkzeug kommt in `make check` **und** in die CI | mutmut läuft nur einmalig und lokal, ohne feste Abhängigkeit (`uv run --with mutmut==3.10.0`) | Das Ergebnis braucht eine Einordnung von Hand: Äquivalente Mutanten und geänderte Meldungstexte überleben zu Recht. Als automatische Prüfung gäbe es dauernd Fehlalarme. Festgelegt in E32 („einmalig“) |
| A28 | Festlegung vor Beginn: Metriken für Aufgaben 1 und 3 aus SonarQube Cloud | Vorerst lokal gemessen mit radon, flake8-cognitive-complexity, pylint und Ruff, einmalig über `uv run --with` ohne feste Abhängigkeit. Sonar bleibt in der CI eingerichtet | Bei der Messung für Aufgabe 1 stand die Sonar-Analyse noch aus. Für Aufgabe 3 liegt sie inzwischen vor. Das Aufgabenblatt nennt Sonar nur als Beispiel. Die kognitive Komplexität, Sonars Hauptmetrik für Funktionen, wird lokal nach demselben Verfahren berechnet |

---

## Anpassung auf Python

Wie in [Übung 4](Uebung4.md#anpassung-auf-python) ist das Aufgabenblatt auf Java ausgelegt. Die Anforderungen bleiben gleich, nur die Werkzeuge ändern sich.

| Im Übungsblatt (Java) | Bei uns (Python) | Betrifft Aufgabe |
|---|---|---|
| SonarQube, IntelliJ Metrics | SonarQube Cloud (Python-Analyse), bis zur Einrichtung lokal radon, flake8-cognitive-complexity, pylint und Ruff (A28) | 1, 3 |
| JaCoCo | coverage.py über pytest-cov, ergänzend Mutationstests | 2 |
| JavaFX, JavaScript/HTML | Streamlit (A25) | 4 |
| UI-Tests (z. B. TestFX) | `streamlit.testing.v1.AppTest` mit pytest | 4 |

---

## Bezug zu Übung 3 und 4

| Aufgabe | Baut auf |
|---|---|
| 1 | der Composition Root in `demo.py`, den Aggregates aus Übung 3, Kap. 4 und A20 aus Übung 4 (kein eigenes Value Object für den Zeitraum) |
| 2 | der 100-%-Coverage in der CI (Übung 4, Aufgabe 5) und den Invarianten aus Übung 3, Kap. 4 |
| 3 | den `shortcut:`-Kommentaren im Code und den offenen Punkten R1, R4 und S7 aus Übung 4 |
| 4 | den Context-Schnittstellen aus Übung 3, Kap. 5, V7 („ein echter Zeitgeber folgt erst mit der Oberfläche“), R1 und den HTML-Prototypen |
| 5 | der Reflexion aus Übung 4, Aufgabe 6 |