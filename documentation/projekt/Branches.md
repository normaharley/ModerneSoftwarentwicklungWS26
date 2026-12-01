# Branches

> **Stand:** `main` `6bf46b3` · `uebung4` `4a67b44` · `uebung5` `d3547d3`, geprüft am 2026-12-01

Beim Vergleichen immer drei Punkte verwenden: `git diff main...origin/<branch>`. Mit zwei Punkten sieht es so aus, als würde `uebung5` den ganzen Domänencode löschen. Das täuscht, der Branch ist nur abgezweigt, bevor dieser Code auf `main` kam.

## main

Auf `main` liegen der Shared Kernel, die Value Objects von `identity` und der Core `stimmabgabe`, also Übung 4 bis Aufgabe 4. So ist es dazu gekommen:

| Wann | Was | Commit |
|---|---|---|
| Sept./Okt. 2026 | Git-Handout und Anforderungen, PR #1 und #2 | [`b61bceb`][c-pr1] |
| 20.10. | Django-Setup mit CI, PR #3 | [`8e97ba6`][c-django] |
| 23.10. | Kleine Änderungen, PR #4, danach Rücknahme von PR #3 | [`f3c7897`][c-pr4], [`6437af2`][c-revert] |
| 04.11. | Minimales Python-Setup mit CI, PR #5 | [`1e3b451`][c-pr5] |
| 24.11. | Architektur aus Übung 3, PR #6 | [`e8d9005`][c-pr6] |
| 24.11. | Code und Tests aus Übung 4, PR #7 | [`6bf46b3`][c-main] |

Offen: In [Übung 4](../Uebung4.md#3-implementierung-der-domänenlogik-tdd-schritt-2-mit-llm-pair-programming) ist „Kritische Qualitätsprüfung“ (Aufgabe 3) nicht abgehakt, und die Aufgaben 5 und 6 sind hier noch leer, sie liegen auf `uebung4`.

## uebung4

Der Branch ist zwei Commits vor und zwei hinter `main`. Das „hinter“ ist harmlos: Es sind nur die beiden Merge-Commits, inhaltlich fehlt nichts.

- [`b399d34`][c-t5]: Aufgabe 5, also mypy, import-linter, CI und typisierte Tests
- [`4a67b44`][c-ue4]: Aufgabe 6, die Reflexion

Geändert sind neun Dateien: [ci.yml][u4-ci], [Makefile][u4-make] und [pyproject.toml][u4-py] für die neuen Prüfungen, dazu `uv.lock`, [.gitignore][u4-ign] und eine Zeile in der [README][u4-readme]. [test_ids.py][u4-ids] und [test_main.py][u4-main] haben Typangaben bekommen, und in [Uebung4.md][u4-doc] stehen die Aufgaben 5 und 6. An `src/` ändert sich nichts.

Offen: Das Kästchen aus Aufgabe 3 fehlt auch hier, und Aufgabe 5 beschreibt Schichten, die es so nicht gibt ([W1](OffenePunkte.md#widersprüche)).

**Ein Merge brächte** die automatische Prüfung der Architekturregeln und die Aufgaben 5 und 6. Da sich `main` inhaltlich seit dem Abzweig nicht verändert hat, kämen genau diese neun Dateien dazu. Ausprobiert haben wir den Merge nicht.

## uebung5

Der Branch ist zwei Commits vor und 14 hinter `main`. Er ist bei [`e8d9005`][c-pr6] abgezweigt, also vor dem Code aus Übung 4.

- [`cd30d4a`][c-sheet]: das [Aufgabenblatt][u5-sheet]
- [`d3547d3`][c-ue5]: zwei HTML-Prototypen, eine [Übersicht mit Login][u5-ueb] und eine [Detailseite mit Stimmabgabe][u5-abst]

Die Prototypen zeigen, wie es aussehen könnte, sind aber nicht angeschlossen. Login und Stimmabgabe sind nur gespielt, die drei `fetch`-Aufrufe in der Detailseite sind auskommentiert. Wo sie vom Domänenmodell abweichen, steht unter [W6](OffenePunkte.md#widersprüche).

Offen: Von den fünf Aufgaben ist nur die Oberfläche (Aufgabe 4) angefangen. Zu Metriken, Test Coverage, technischen Schulden und Reflexion liegt auf dem Branch noch nichts.

**Ein Merge brächte** genau diese drei Dateien. Code, Tests und Werkzeuge blieben, wie sie sind. Ausprobiert haben wir auch diesen Merge nicht.

[c-pr1]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/b61bceba5f8cb00a1f197af8884cab7564f8839c
[c-django]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/8e97ba62bb3b59fff9a44d4dbbf58e9f506b5360
[c-pr4]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/f3c78977b06670bb1245f5a69c0a4e90447e0ff5
[c-revert]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6437af2832c4f6a2c9b9650b126cdd7b5787f704
[c-pr5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/1e3b4515a07327d3b6c3f50c07e8deb5e1d6af5d
[c-pr6]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/e8d90053e453b06255d628b04f9777520eec799d
[c-main]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/6bf46b353c9e1f5d9c9bb6015dcdf60c73bad0d1
[c-t5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/b399d344c65d0a5fa5d6152e80bd11012a743065
[c-ue4]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/4a67b445d899c81fc182a36162fed16e9234419d
[c-sheet]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/cd30d4a3b5286ac38b0a352676d0e76001fcb84d
[c-ue5]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/commit/d3547d328983de7d8d21188239cd2b8e78a61346
[u4-ci]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/.github/workflows/ci.yml#L21-L24
[u4-make]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/Makefile
[u4-py]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/pyproject.toml#L38-L87
[u4-ign]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/.gitignore
[u4-readme]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/README.md
[u4-ids]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/tests/shared/test_ids.py
[u4-main]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/tests/test_main.py
[u4-doc]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/4a67b445d899c81fc182a36162fed16e9234419d/documentation/Uebung4.md#L369-L420
[u5-sheet]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/Uebung5.md
[u5-ueb]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/%C3%9CbersichtAbstimmungen%2BLogin.html
[u5-abst]: https://github.com/normaharley/ModerneSoftwarentwicklungWS26/blob/d3547d328983de7d8d21188239cd2b8e78a61346/documentation/HTML%20Prototypes/Abstimmung.html
