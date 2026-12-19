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

### 2. Test Coverage erweitern und Code Coverage verbessern

**Ausgangslage:** Seit Übung 4 liegt die Zeilenabdeckung bei 100 % (348 Tests), das Ziel des Aufgabenblatts von 80 % ist also erreicht. Zeilenabdeckung zeigt aber nur, dass jede Zeile einmal lief, nicht dass jeder Weg durch ein `if` getestet ist und erst recht nicht, dass ein Test einen Fehler bemerken würde. Deshalb messen wir zwei strengere Werte (E32).

#### Zweigabdeckung

Gemessen mit `pytest --cov-branch` (coverage.py): Von 154 Zweigen war genau einer nie genommen, in `demo.main` beim Menüpunkt 8 der Fall `ergebnis is None`. Dieser Fall kann nicht eintreten, weil `AuswertungsService.veroeffentliche` ohne Ergebnis einen `ValueError` wirft. Ein Test dafür ginge nur, wenn man `veroeffentliche` fälschen würde. Wir haben den toten Zweig deshalb durch ein `assert` ersetzt, wie es dieselbe Funktion schon für `abstimmung` tut.

Die Zweigabdeckung gilt jetzt dauerhaft: `branch = true` in [pyproject.toml](../pyproject.toml) wirkt in `make check` und in der CI, und die Schwelle bleibt bei 100 %. Sonar liest die Zweige ebenfalls aus `coverage.xml` und zeigt sie als „Condition Coverage“.

Nebenwirkung auf Aufgabe 1: Die zyklomatische Komplexität von `demo.main` sinkt dadurch von 19 auf 18 (Ruff `C901`). Die Vorher-Messung in Aufgabe 1 bezieht sich auf Commit `2d4c8df`.

#### TDD-Zyklen

| # | Rot | Grün | Stand |
|---|---|---|---|
| 19 | `branch = true` gesetzt: Gesamtabdeckung 99,91 %, `make check` scheitert an Zweig 174→178 in `demo.py` | toten Zweig durch `assert ergebnis is not None` ersetzt | 348/348 grün, 100 % Zeilen- und Zweigabdeckung |

### 3. Technical Debt und Regelverletzungen mit LLM analysieren

*Noch nicht bearbeitet.*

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

---

## Anpassung auf Python

Wie in [Übung 4](Uebung4.md#anpassung-auf-python) ist das Aufgabenblatt auf Java ausgelegt. Die Anforderungen bleiben gleich, nur die Werkzeuge ändern sich.

| Im Übungsblatt (Java) | Bei uns (Python) | Betrifft Aufgabe |
|---|---|---|
| SonarQube, IntelliJ Metrics | SonarQube Cloud (Python-Analyse), ergänzend Ruff | 1, 3 |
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