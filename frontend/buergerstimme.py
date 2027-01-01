"""Eigenständige lokale Demo auf Basis von frontend/Übersicht.py. Nur Testdaten."""

from datetime import UTC, datetime, timedelta

import streamlit as st
from abstimmung_controller import (
    abstimmung_abrufen,
    ergebnis_abrufen,
    hat_teilgenommen,
    stimme_abgeben,
    stimme_aendern,
)
from auth_controller import anmelden, registrieren, verifizieren

from modernesoftwarentwicklungws26.abstimmung.domain.model.abstimmung import Abstimmungsstatus
from modernesoftwarentwicklungws26.demo import verdrahte
from modernesoftwarentwicklungws26.identity.domain.model.value_objects import (
    Adresse,
    Meldeeintrag,
    MeldeId,
)
from modernesoftwarentwicklungws26.identity.infrastructure.fake_melderegister import (
    FakeMelderegister,
)

# ------------------------------------------------------------
# Bürgerstimme – Übersicht der Bürgerbegehren
# ------------------------------------------------------------

st.set_page_config(
    page_title="Bürgerstimme – Bürgerbegehren",
    page_icon="🗳️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --------------------------- Styling -------------------------

st.markdown(
    """
    <style>

    html, body, [class*="css"] {
        font-family: 'DM Sans', Arial, sans-serif;
    }

    .stApp {
        background: #f5f7f5;
        color: #202b26;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    .brand {
        color: #245c4b;
        font-size: 1.35rem;
        font-weight: 700;
        letter-spacing: .02em;
        padding-top: .35rem;
    }

    .hero {
        background: #245c4b;
        color: white;
        border-radius: 14px;
        padding: 2.7rem 2.8rem;
        margin: 1.2rem 0 2rem 0;
    }

    .hero h1 {
        color: white;
        font-size: clamp(2rem, 4vw, 2.7rem);
        margin: 0 0 .7rem 0;
        line-height: 1.15;
    }

    .hero p {
        color: #e4eee8;
        font-size: 1.05rem;
        max-width: 720px;
        margin-bottom: 0;
        line-height: 1.6;
    }

    .stat-card {
        background: white;
        border: 1px solid #e5eae6;
        border-radius: 12px;
        padding: 1.15rem 1.3rem;
        min-height: 105px;
    }

    .stat-number {
        color: #245c4b;
        font-size: 1.9rem;
        font-weight: 700;
        line-height: 1.2;
    }

    .stat-label {
        color: #718078;
        margin-top: .35rem;
        font-size: .92rem;
    }

    .vote-card {
        background: white;
        border: 1px solid #e5eae6;
        border-radius: 12px;
        padding: 1.25rem;
        min-height: 285px;
        display: flex;
        flex-direction: column;
    }

    .vote-card h3 {
        color: #202b26;
        font-size: 1.16rem;
        margin: .85rem 0 .45rem 0;
        line-height: 1.35;
    }

    .vote-card p {
        color: #718078;
        line-height: 1.5;
        font-size: .94rem;
    }

    .category {
        color: #245c4b;
        font-size: .76rem;
        font-weight: 700;
        letter-spacing: .04em;
        text-transform: uppercase;
        margin-top: .85rem;
    }

    .status {
        display: inline-block;
        width: fit-content;
        padding: .32rem .65rem;
        border-radius: 20px;
        font-size: .76rem;
        font-weight: 600;
    }

    .active {
        background: #e5f3e9;
        color: #267343;
    }

    .upcoming {
        background: #fff2d9;
        color: #96620d;
    }

    .finished {
        background: #edf0ef;
        color: #68736d;
    }

    div.stButton > button {
        border-radius: 7px;
        border: 0;
        background: #245c4b;
        color: white;
        font-weight: 600;
        min-height: 2.55rem;
    }

    div.stButton > button:hover {
        background: #194536;
        color: white;
        border: 0;
    }

    div[data-testid="stTextInput"] input,
    div[data-testid="stSelectbox"] div[data-baseweb="select"] {
        border-radius: 8px;
    }

    .vote-result {
        margin-top: .65rem;
        font-size: .84rem;
        color: #526057;
    }

    .vote-result-labels {
        display: flex;
        justify-content: space-between;
        margin-bottom: 5px;
    }

    .vote-bar {
        height: 7px;
        background: #e7ece8;
        border-radius: 10px;
        overflow: hidden;
    }

    .vote-bar-fill {
        height: 7px;
        background: #39845f;
    }

    .footer {
        background: #203d32;
        color: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 2.5rem;
    }

    .footer small {
        color: #d5ded8;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """<style>
div[data-testid="stForm"] {background:white;border-radius:16px;padding:1.6rem}
div[data-testid="stFormSubmitButton"] button {background:#235947;color:white;border:0}
</style>""",
    unsafe_allow_html=True,
)


def starten():
    jetzt = datetime.now(UTC)
    tag = timedelta(days=1)
    mid = MeldeId("W-000123")
    eintrag = Meldeeintrag(mid, "Beispielperson", Adresse("Rathausstraße", "1", "26789", "Leer"))
    app = verdrahte(FakeMelderegister([eintrag]), codes_gueltig_bis=jetzt + tag)
    aid = app.abstimmung_service.erstelle_abstimmung(
        "Mehr Grünflächen für unsere Stadt",
        "Sollen zusätzliche öffentliche Grünflächen geschaffen "
        "und bestehende Parks erweitert werden?",
        ["Ja", "Nein"],
        jetzt - tag,
        jetzt - timedelta(minutes=1),
        jetzt + tag,
    )
    app.abstimmung_service.pruefe_zeitplan(jetzt)
    (brief,) = app.codes.finde_nach_melde_id(mid)
    return app, aid, brief.code.wert


def weiter(seite, hinweis=""):
    s.seite = seite
    s.hinweis = hinweis
    st.rerun()


s = st.session_state
if "system" not in s:
    s.update(system=starten(), seite="start", person=None, verifiziert=None, mail="")
app, aid, code = s.system
app.abstimmung_service.pruefe_zeitplan(datetime.now(UTC))
wahl = abstimmung_abrufen(app, aid)
if wahl is None:
    st.error("Die Abstimmung fehlt.")
    st.stop()
offen = wahl.status == Abstimmungsstatus.AKTIV
resultat = ergebnis_abrufen(app, aid)
sichtbar = resultat is not None

links, rechts = st.columns([3, 1])
links.markdown('<div class="brand">BÜRGERSTIMME.</div>', unsafe_allow_html=True)
with rechts:
    if s.person is not None:
        with st.popover("Mein Profil"):
            st.text(s.mail)
            st.caption("Verifiziert" if s.person == s.verifiziert else "Verifizierung ausstehend")
            if st.button("Abmelden"):
                s.person = None
                s.mail = ""
                weiter("start", "Du bist abgemeldet.")
    elif s.seite == "start" and st.button("Anmelden"):
        weiter("login")

st.caption(
    "Lokale Demo · Nur Testdaten verwenden. Ein Testbrief pro Sitzung. Neuladen löscht alle Daten."
)
if s.get("hinweis"):
    st.success(s.pop("hinweis"))
if s.seite != "start" and st.button("← Zur Übersicht"):
    weiter("start")


def konto():
    if s.seite == "neu":
        st.title("Konto erstellen")
        st.caption("Für die Demo ist die fiktive Anschrift bereits eingetragen.")
        with st.form("registrieren"):
            name = st.text_input("Name", "Beispielperson")
            mail = st.text_input("E-Mail", "demo@example.org")
            pw = st.text_input("Testpasswort", type="password")
            strasse = st.text_input("Straße", "Rathausstraße")
            nr = st.text_input("Hausnummer", "1")
            plz = st.text_input("PLZ", "26789")
            ort = st.text_input("Ort", "Leer")
            if st.form_submit_button("Konto erstellen"):
                registrieren(app, name, mail, pw, strasse, nr, plz, ort)
                s.mail = mail.strip()
                weiter("login", "Konto erstellt. Melde dich mit deinem Testpasswort an.")
        if st.button("Zur Anmeldung"):
            weiter("login")
    elif s.seite == "login":
        st.title("Anmelden")
        with st.form("login"):
            mail = st.text_input("E-Mail", s.mail)
            pw = st.text_input("Testpasswort", type="password")
            if st.form_submit_button("Einloggen"):
                s.person = anmelden(app, mail, pw)
                s.mail = mail.strip()
                weiter("start" if s.person == s.verifiziert else "code")
        if st.button("Neu hier? Konto erstellen"):
            weiter("neu")
    elif s.seite == "code" and s.person is not None:
        st.title("Konto verifizieren")
        if s.verifiziert is not None:
            st.info(
                "Der einzige Testbrief wurde bereits eingelöst. Bitte das erste Konto verwenden."
            )
            return
        with st.expander("Testbrief öffnen"):
            st.caption("In dieser Demo ersetzt der Testbrief den Postversand.")
            st.code(code, language=None)
        with st.form("code"):
            wert = st.text_input("Einladungscode")
            if st.form_submit_button("Code einlösen"):
                verifizieren(app, s.person, wert)
                s.verifiziert = s.person
                weiter("start", "Konto verifiziert. Wähle die aktuelle Abstimmung aus.")


def detail():
    st.title(wahl.titel)
    st.write(wahl.beschreibung)
    if sichtbar:
        st.subheader("Veröffentlichtes Ergebnis")
        st.metric("Beteiligung", resultat.beteiligung)
        for oid, label in resultat.optionen:
            st.write(f"{label}: {resultat.stimmenverteilung[oid]}")
        return
    if not offen:
        st.info("Beendet. Das Ergebnis ist noch nicht veröffentlicht.")
    elif s.person is None:
        if st.button("Zur Anmeldung"):
            weiter("login")
    elif s.person != s.verifiziert:
        if st.button("Konto verifizieren"):
            weiter("code")
    else:
        dabei = hat_teilgenommen(app, s.person, aid)
        if dabei:
            st.success("Stimme gespeichert. Du kannst sie bis zum Ende ändern.")
        optionen = {o.bezeichnung: o.id for o in wahl.optionen}
        with st.form("wahl", clear_on_submit=True):
            antwort = st.radio("Deine Auswahl", list(optionen), index=None)
            if st.form_submit_button("Stimme ändern" if dabei else "Stimme abgeben"):
                if antwort is None:
                    st.warning("Wähle Ja oder Nein aus.")
                else:
                    if dabei:
                        stimme_aendern(app, s.person, aid, optionen[antwort])
                    else:
                        stimme_abgeben(app, s.person, aid, optionen[antwort])
                    st.rerun()
    with st.expander("Demo-Steuerung"):
        if offen and st.button("Abstimmung beenden"):
            app.abstimmung_service.pruefe_zeitplan(wahl.endzeit)
            st.rerun()
        if wahl.status == Abstimmungsstatus.BEENDET and not sichtbar:
            if st.button("Ergebnis veröffentlichen"):
                app.auswertung.veroeffentliche(aid)
                st.rerun()


if s.seite != "start":
    with st.columns([1, 4, 1])[1]:
        try:
            if s.seite == "wahl":
                detail()
            else:
                konto()
        except ValueError as fehler:
            st.error(str(fehler))
    st.stop()

ABSTIMMUNGEN = [
    {
        "id": 1,
        "titel": "Mehr Grünflächen für unsere Stadt",
        "kategorie": "Umwelt · Stadtentwicklung",
        "beschreibung": (
            "Sollen zusätzliche öffentliche Grünflächen geschaffen "
            "und bestehende Parks erweitert werden?"
        ),
        "status": "Aktuell",
        "status_key": "active",
        "datum_label": "Ende",
        "datum": wahl.endzeit.strftime("%d.%m.%Y"),
        "ja": None,
        "nein": None,
    },
    {
        "id": 2,
        "titel": "Ein neues Jugendzentrum",
        "kategorie": "Jugend · Soziales",
        "beschreibung": (
            "Soll ein neues Jugendzentrum mit Freizeit- und Bildungsangeboten entstehen?"
        ),
        "status": "Bevorstehend",
        "status_key": "upcoming",
        "datum_label": "Beginn",
        "datum": (wahl.endzeit + timedelta(days=7)).strftime("%d.%m.%Y"),
        "ja": None,
        "nein": None,
    },
    {
        "id": 3,
        "titel": "Autofreie Innenstadt",
        "kategorie": "Verkehr · Mobilität",
        "beschreibung": (
            "Soll der Innenstadtbereich dauerhaft für den privaten Autoverkehr gesperrt werden?"
        ),
        "status": "Abgeschlossen",
        "status_key": "finished",
        "datum_label": "Ergebnis",
        "datum": "58 % Nein",
        "ja": 42,
        "nein": 58,
    },
]

if not offen:
    ABSTIMMUNGEN[0].update(status="Abgeschlossen", status_key="finished")
# ---------------------- Hero-Bereich ------------------------

st.markdown(
    """
    <section class="hero">
        <h1>Deine Stadt. Deine Stimme.</h1>
        <p>
            Informiere dich über aktuelle Bürgerbegehren, entdecke
            verschiedene Perspektiven und gestalte die Zukunft
            deiner Gemeinde aktiv mit.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

# ---------------------- Kennzahlen --------------------------

aktive = sum(v["status_key"] == "active" for v in ABSTIMMUNGEN)
bevorstehend = sum(v["status_key"] == "upcoming" for v in ABSTIMMUNGEN)
abgeschlossen = sum(v["status_key"] == "finished" for v in ABSTIMMUNGEN)

c1, c2, c3 = st.columns(3)

for col, number, label in [
    (c1, bevorstehend, "Bevorstehend"),
    (c2, aktive, "Aktive Abstimmungen"),
    (c3, abgeschlossen, "Abgeschlossene Abstimmungen"),
]:
    with col:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-number">{number:02d}</div>
                <div class="stat-label">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.write("")
st.write("")

# ---------------------- Übersicht ---------------------------

st.title("Bürgerbegehren im Überblick")
st.caption("Finde heraus, welche Themen deine Gemeinde bewegen.")

filter_col, search_col = st.columns([1, 2])

with filter_col:
    status_filter = st.selectbox(
        "Status",
        ["Alle Status", "Aktuell", "Bevorstehend", "Abgeschlossen"],
    )

with search_col:
    search_term = st.text_input(
        "Suche",
        placeholder="Bürgerbegehren suchen ...",
    )

filtered_votes = ABSTIMMUNGEN

if status_filter != "Alle Status":
    filtered_votes = [v for v in filtered_votes if v["status"] == status_filter]

if search_term.strip():
    term = search_term.lower().strip()
    filtered_votes = [
        v
        for v in filtered_votes
        if term in v["titel"].lower()
        or term in v["kategorie"].lower()
        or term in v["beschreibung"].lower()
    ]

if not filtered_votes:
    st.info("Keine passenden Bürgerbegehren gefunden.")
else:
    # Drei Karten pro Zeile
    for start in range(0, len(filtered_votes), 3):
        row_votes = filtered_votes[start : start + 3]
        cols = st.columns(3)

        # strict=False: Die letzte Zeile kann weniger als 3 Karten haben.
        for col, vote in zip(cols, row_votes, strict=False):
            with col:
                status_class = vote["status_key"]
                ja_nein_html = ""

                if vote["ja"] is not None:
                    ja_nein_html = f"""
                    <div class="vote-result">
                        <div class="vote-result-labels">
                            <span>Ja: {vote["ja"]} %</span>
                            <span>Nein: {vote["nein"]} %</span>
                        </div>
                        <div class="vote-bar">
                            <div class="vote-bar-fill" style="width:{vote["ja"]}%;"></div>
                        </div>
                    </div>
                    """

                st.markdown(
                    f"""
                    <div class="vote-card">
                        <span class="status {status_class}">{vote["status"]}</span>
                        <div class="category">{vote["kategorie"]}</div>
                        <h3>{vote["titel"]}</h3>
                        <p>{vote["beschreibung"]}</p>
                        <p style="font-size:.84rem; margin-top:auto;">
                            <strong>{vote["datum_label"]}:</strong> {vote["datum"]}
                        </p>
                        {ja_nein_html}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if vote["id"] == 1:
                    if st.button("Ergebnis ansehen" if sichtbar else "Details ansehen", key="park"):
                        weiter("wahl")
                else:
                    st.caption("Beispielkarte · ohne Backend")
# ---------------------- Footer ------------------------------

st.markdown(
    """
    <div class="footer">
        <strong>BÜRGERSTIMME.</strong>
        <p>Informieren. Mitentscheiden. Mitgestalten.</p>
        <small>Impressum · Datenschutz · Kontakt</small>
    </div>
    """,
    unsafe_allow_html=True,
)
