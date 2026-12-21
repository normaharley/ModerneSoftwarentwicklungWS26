# AGENTS.md

Guidance for coding agents (and teammates) working on **eVote**, an online voting system for citizen polls. It is built in Python with **TDD** and **DDD** for the course *Moderne Softwareentwicklung WS26*.

The domain language is **German**: identifiers, docstrings, error messages, test names, commit messages and the docs under `documentation/`. This file is in English; keep the German terms exactly as they are.

## Sources of truth

| Question | Where |
|---|---|
| Domain model: aggregates, invariants, services, repositories, context map | [documentation/Uebung3.md](documentation/Uebung3.md), Kap. 3–6 |
| Decisions since then (V1–V8), deviations from Übung 3 (A1–A24), risks (R1–R4, S7) | [documentation/Uebung4.md](documentation/Uebung4.md) |
| Functional requirements | [documentation/Requirements.md](documentation/Requirements.md) |
| Rules a tool enforces | `pyproject.toml` (ruff, mypy, import-linter, pytest), `Makefile`, `.github/workflows/ci.yml` |

Code follows Übung 3 unless a documented deviation (A-number) says otherwise. If you have to deviate, document it (see [Documenting your work](#documenting-your-work)). Never drift silently.

## Commands

```bash
uv sync                                              # install (Python 3.12, uv.lock)
make check                                           # everything CI runs, must be green before you finish
make fix                                             # ruff autofix + format
uv run pytest tests/abstimmung                       # subset (100 % threshold only in make check)
uv run pytest -k lehnt_leeren_titel_ab               # single test
uv run python -m modernesoftwarentwicklungws26.demo  # interactive terminal demo
```

`make check` runs `ruff check`, `ruff format --check`, `mypy` (strict, `src` and `tests`), `lint-imports` and `pytest --cov-fail-under=100`. Coverage counts lines **and** branches (`branch = true`, Übung 5, E32).

**Definition of done:** `make check` passes. Do not lower the coverage threshold, turn off branch coverage, add `# pragma: no cover`, loosen mypy or weaken an import-linter contract to get green. If a check seems wrong, say so and ask.

## TDD workflow

Every behaviour change goes red → green → refactor. No production code without a failing test that demands it.

1. **Red.** Write the test first, run it, and confirm it fails **for the right reason**: `ImportError`, `AttributeError` or an assertion about the new behaviour. A collection error, typo or broken fixture is not a valid red (Übung 4, A12).
2. **Green.** Write the minimum code that passes. The new module is covered 100 %.
3. **Refactor.** Improve structure while all tests stay green. A refactor adds no behaviour and needs no new tests.
4. **Commit** the cycle (see [Git](#git)).

Rules:

- Every invariant gets at least one test that attempts the **forbidden** case (Übung 3, Kap. 6).
- When a test fails unexpectedly, first decide whether the test or the code is wrong. In Zyklus 18 the test was wrong.
- Test behaviour, not implementation. That `secrets` is used instead of `random` is checked in review, not by a test.
- Tests involving randomness must not be flaky. If the false-alarm probability isn't obviously negligible, state it.
- Formats that must never change (e.g. `WaehlerToken`) get a known-answer test with an independently computed value.
- Changing an interface: update the test double and the tests first, watch them fail, then change the code (Zyklus 8).

## Architecture

### Bounded contexts

All code lives in `src/modernesoftwarentwicklungws26/`.

| Package | Context (Übung 3) | Responsibility |
|---|---|---|
| `identity` | Benutzerverwaltung | `Person`, `Einladungscode`, `Waehlerverzeichnis`, registration and verification (generic subdomain) |
| `abstimmung` | Abstimmungsverwaltung | `Abstimmung` lifecycle ENTWURF → AKTIV → BEENDET, Stichtag |
| `stimmabgabe` | Abstimmungsdurchführung | **Core domain**: `Stimmzettel`, `WaehlerToken`, one vote per person and poll, ballot secrecy |
| `auswertung` | Ergebnisverwaltung | `Ergebnis` read model after `AbstimmungBeendet` |
| `shared` | Shared Kernel | IDs that cross a context boundary, `DomainEvent`, integration events, `Publisher` |

`demo.py` is the composition root: `verdrahte()` creates repositories, services and adapters and subscribes handlers to the publisher; `Menue` is the terminal menu on top of it (Übung 5, M1). `tests/integration/test_durchstich.py` wires everything the same way.

### Layers inside a context

```text
<context>/
├── domain/
│   ├── model/        aggregates, entities, value objects, context-internal events
│   ├── repository/   ports as typing.Protocol: repositories and external systems
│   │                 (e.g. Melderegister, StimmenAbfrage)
│   └── service/      domain services: rules that span several aggregates
├── application/      application services (orchestrate, no rules), event handlers (policies),
│                     adapters that fulfil another context's port
└── infrastructure/   in-memory repositories, fakes for external systems
```

Leave out layers a context doesn't need: `stimmabgabe` has no `application`, `shared` has no layers.

### Dependency rules (enforced by `lint-imports`)

1. Contexts never import each other; they share only `shared`.
2. `shared` imports no context.
3. `domain` imports neither `application` nor `infrastructure`.
4. Inside `domain`: `model` imports neither `repository` nor `service`, and `repository` doesn't import `service`.

Small helpers such as `_pruefe` and `_mit_zeitzone` exist once per context because contexts can't import each other. Don't move them to `shared`: it only holds types that cross a boundary (A8).

### How contexts communicate

- **Synchronous queries:** the *consuming* context defines a `Protocol` in its own domain (`WahlberechtigungPruefer` and `AbstimmungsInfo` in `stimmabgabe`, `StimmenAbfrage` in `auswertung`). The *providing* context fulfils it with an adapter in its `application` layer **without importing the Protocol** (structural typing). mypy checks the fit where the adapter is wired in.
- **Reactions across contexts:** integration events in `shared/events.py`, delivered by `InProcessPublisher`. Subscriptions happen only in the composition root. Currently only `StichtagErreicht` (abstimmung → identity) and `AbstimmungBeendet` (abstimmung → auswertung) cross a boundary.
- **IDs:** only IDs that cross a boundary live in `shared/ids.py`. Context-local IDs (`StimmzettelId`, `EinladungscodeId`, `WaehlerverzeichnisId`) stay in their context.

### Ballot secrecy is architecture

These rules are why the contracts above exist. Never break them, including in tests, helpers and demo code:

- A `Stimmzettel` holds a `WaehlerToken`, never a `PersonId`.
- A `MeldeId` never leaves `identity`, neither in events nor through adapters. That's why `WaehlerverzeichnisErstellt` stays internal.
- `WahlberechtigungPruefer` answers only yes or no, never *why*.
- The HMAC secret for `WaehlerToken` lives only in `stimmabgabe` (passed to the constructor, at least 32 bytes).
- Events carry only `zeitpunkt` as metadata: no `ausgeloest_von`, nothing that links a person to a vote (V4). `StimmeAbgegeben` carries no person, no token and no option.

## Building blocks

### Value objects

- `@dataclass(frozen=True)`, validated in `__post_init__`.
- Regexes are precompiled at module level with a name (`_PLZ = re.compile(...)`) and checked via `_pruefe(muster, wert, bezeichnung)`, which raises `ValueError("<bezeichnung> ist ungültig: <wert!r>")`.
- Always `fullmatch`, never `match` or `$` (`$` accepts a trailing `\n`). Use `[0-9]`, not `\d` (which matches Unicode digits). Use ASCII classes, no `re.IGNORECASE`. Validate the **raw** input first, then normalise via `object.__setattr__(self, "wert", ...)`.
- Wrong **value** → `ValueError` (domain error). Wrong **type** → `TypeError` (programming error). Let `TypeError` occur naturally; add an explicit `isinstance` only where nothing would fail otherwise, as in IDs and `Stimme` (A4, A13).
- Don't invent format rules for data an external system owns. `MeldeId` checks only "not empty".
- Factories are `@classmethod`s returning `Self`: `neu()`, `aus_klartext()`.
- Sensitive values: `field(repr=False)`, compare with `hmac.compare_digest`, randomness from `secrets`.

### IDs

Subclass `EntitaetsId` (wraps a UUID, `neu()` creates one). IDs of different types never compare equal.

### Aggregates

- Plain class, not a dataclass. State lives in private `_attributes`; read access only via `@property`, no public setters.
- The constructor validates all invariants. Creation goes through a named factory `@classmethod` (`erstellen`, `registrieren`, `generieren`, `abgeben`).
- Business methods (`starten`, `beenden`, `verifizieren`, `einloesen`) check their invariant and raise `ValueError` with a German message.
- Entities inside an aggregate are reachable only through the root (`Abstimmungsoption`).
- One aggregate per transaction. The documented exception is `RegistrierungsService.verifiziere` (V5).
- There are no custom exception classes yet: use `ValueError` with a clear message. Introducing a hierarchy is a team decision.

### Domain events

- `@dataclass(frozen=True)` subclass of `DomainEvent`; use tuples, not lists.
- The **aggregate root** creates the event in the method that checks the invariant and appends it to `self._ereignisse`. The service collects events via `ereignisse_abholen()` **after saving** and publishes them (V2).
- "Only once" is an invariant of the root (e.g. `stichtag_gemeldet`), not something the service remembers (V8).
- Internal events live next to their aggregate. Integration events go in `shared/events.py`.
- Handlers must tolerate duplicate delivery: at most one `Waehlerverzeichnis` and one `Ergebnis` per `Abstimmung`.

### Time

- Domain code never reads the clock. Time is passed in as `jetzt: datetime`.
- Every method that takes a time rejects naive datetimes with `ValueError` (`_mit_zeitzone`). Tests use `datetime(..., tzinfo=UTC)`.
- Only the composition root (`demo.py`) calls `datetime.now(UTC)`.
- Time-based policies are service methods that take `jetzt` (`AbstimmungService.pruefe_zeitplan`), not schedulers.

### Services

- **Domain service** (`domain/service`): rules that need several aggregates (`StimmabgabeService`, `RegistrierungsService`, `WaehlerTokenService`).
- **Application service** (`application`): contains no rules. It loads or creates the aggregate, calls it, saves it with `speichern`, collects events with `ereignisse_abholen` and publishes them with `veroeffentliche`.
- Dependencies come in through the constructor, typed as `Protocol`. No globals, no service locator.

### Repositories

- The port is a `Protocol` in `domain/repository`. The adapter lives in `infrastructure` as `InMemory<Name>Repository`, backed by `dict[Id, Aggregate]`.
- Methods: `speichern(x)`, `finde_nach_<kriterium>(...)` returning `X | None` or `list[X]`.
- Uniqueness rules checked in a service later also become database constraints. Mark the gap in the in-memory adapter with a `shortcut:` comment.

### YAGNI (A15, A22)

No caller, no method. No receiver, no event and no publisher. Add finders, events and services from Übung 3 when a test needs them, and list them as deviations until then.

### `shortcut:` comments

Mark deliberate simplifications where they live: `# shortcut: <what>, <its limit and what production needs>`.

## Code style

- Python 3.12 idioms: `X | None`, `Self`, PEP 695 generics (`def abonniere[E: DomainEvent](...)`), `collections.abc`.
- ruff with rules `E F I B UP`, line length 100, `ruff format`. `# noqa: E501` only for import paths that can't be wrapped.
- `mypy --strict` over `src` and `tests`: every function is annotated, tests included (`-> None`). `# type: ignore[<code>]` only where a test deliberately breaks typing, e.g. to prove immutability, and always with the error code.
- Every module starts with a German docstring saying what it contains and where it comes from, e.g. `(Übung 3, Kap. 5)` or `(Übung 4, V8)`.
- Comments explain **why**, not what. Cite the decision (V/A/R number) when one exists.

### Naming

- German ubiquitous language, exactly as in Übung 3 and the event catalogue in Übung 4, Aufgabe 1. No English synonyms, no invented names (V1). Übung 3's camelCase becomes snake_case: `darfAbstimmen()` → `darf_abstimmen()`.
- No umlauts or ß in identifiers: write `ae oe ue ss` (`Waehlerverzeichnis`, `pruefe`). Umlauts are fine in strings, comments and docstrings.
- Aggregate methods use the infinitive (`starten`, `verifizieren`, `einloesen`). Service methods use the imperative (`registriere`, `pruefe_zeitplan`, `werte_aus`, `veroeffentliche`). Queries: `ist_*`, `darf_*`, `hat_*`, `enthaelt`. Repositories: `speichern`, `finde_nach_*`.
- An adapter fulfilling another context's port is named `<Port>Adapter` (`AbstimmungsInfoAdapter`, A24). Test doubles are named `Fake<Name>`.
- One snake_case module per class or concept (`abstimmung_service.py`, `in_memory_abstimmung_repository.py`).

## Tests

- `tests/` mirrors `src/`: `tests/<context>/<layer>/.../test_<modul>.py`. No `__init__.py` and so far no `conftest.py`; `--import-mode=importlib` allows the same file name in different directories.
- Module docstring: `"""TDD-Tests für ..."""`.
- Test names are German phrases describing behaviour: `test_lehnt_leeren_titel_ab`, `test_pro_abstimmung_hoechstens_ein_verzeichnis`.
- Fixed times are module constants (`STICHTAG = datetime(2026, 12, 1, tzinfo=UTC)`). Builder helpers with defaults (`neue_abstimmung(titel=...)`) let each test state only what matters to it.
- Errors: `pytest.raises(ValueError, match="<Stichwort>")`. For value objects the keyword includes the field name (`"plz ist ungültig"`). Errors Python raises itself (`AttributeError` on immutability, a natural `TypeError`) take no `match=`: their wording isn't ours (Übung 5, T7). Input variants: `pytest.mark.parametrize`.
- **Test doubles are hand-written fakes** that satisfy the `Protocol`, so mypy checks them. By default they allow everything; each negative test switches off exactly one condition. No `unittest.mock`. `monkeypatch` only at the edges for input and randomness (`test_demo.py`).
- Use the real in-memory repository rather than a fake one.
- Cover per unit: happy path, edge cases, negative tests, and for value objects equality, hash and immutability.
- `tests/integration/test_durchstich.py` runs the whole flow with real adapters. Extend it when a context or integration event joins the flow.

## Adding a new concept: checklist

**New aggregate or value object:** check Übung 3 first. Put tests in the mirrored path, give each invariant a forbidden-case test, and add a port and in-memory adapter only once a service needs persistence.

**New bounded context:**

1. Define its name and responsibility in the Übung docs (context map) first.
2. Create the package with the layers above and a docstring in each `__init__.py`.
3. Add it to **all four** import-linter contracts in `pyproject.toml`. Prove each contract once by adding a deliberate violation and watching `lint-imports` fail.
4. Wire it in `demo.py` and `test_durchstich.py`.

**New integration event:** frozen dataclass in `shared/events.py`, created by an aggregate root, subscribed in the composition root, handled idempotently. No personal data may reach `stimmabgabe`.

**New external system or infrastructure (database, web, mail):** the port goes in the consuming context's domain, the adapter in `infrastructure` (or a new outer layer). The domain stays free of frameworks. Turn existing `shortcut:` comments into real constraints.

**New tool or check:** add it to both `make check` and `.github/workflows/ci.yml` so local and CI runs stay identical.

## Open decisions: ask, don't decide

These are team or domain decisions still open after Übung 4. Don't settle them in code without asking:

- R1: may `zaehle_stimmen` return interim counts while an `Abstimmung` is open?
- R4: what `main()` should do (still the template greeting).
- S7: where the `WaehlerToken` HMAC secret comes from at runtime.
- The ADMIN role check when creating an `Abstimmung`, and who may create admins.
- How long an `Einladungscode` stays valid (currently passed in as a parameter).

## Documenting your work

The course requires documenting how an LLM was used for each task.

- Work for an exercise goes in `documentation/UebungN.md`, in German.
- Each TDD cycle gets a row `| # | Rot | Grün | Stand |`: what failed and why, what made it pass, test count and coverage.
- Each deviation from Übung 3 or from an earlier decision gets the next A-number in the *Abweichungen* table: `| # | Vorgabe | Umsetzung | Begründung |`.
- LLM suggestions are recorded as accepted or rejected, with a reason. Verify a claim before adopting it, e.g. with a script or an independently computed known answer.

## Git

- Work on the exercise branch (e.g. `uebung4`) or a feature branch. Changes reach `main` through pull requests only.
- CI runs on every push. Don't push red.
- Commit messages are German, as in the history: `Uebung <N>.<Aufgabe>: <was> (Zyklus <n>)`. One commit per TDD cycle or logical change, and the code runs after every commit.
- `coverage.xml`, `.venv` and tool caches are gitignored. Don't commit them.

## Extending this file

When the team adopts a new concept (UI, persistence, authentication, ...), add a section in the same style: the rule, then its reason or decision number. Prefer rules a tool can enforce (ruff, mypy, import-linter, CI) over rules that exist only in prose.
