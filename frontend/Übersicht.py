import streamlit as st

# ------------------------------------------------------------
# Bürgerstimme – Übersicht der Bürgerbegehren
# Starten mit: streamlit run Übersicht.py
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
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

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

# ---------------------- Demo-Daten ---------------------------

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
        "datum": "15.12.2026",
        "ja": 65,
        "nein": 35,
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
        "datum": "10.12.2026",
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

# ---------------------- Session State -----------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_email" not in st.session_state:
    st.session_state.user_email = ""

if "selected_vote_id" not in st.session_state:
    st.session_state.selected_vote_id = None

if "show_login" not in st.session_state:
    st.session_state.show_login = False

# ---------------------- Login-Dialog ------------------------


@st.dialog("Anmelden")
def login_dialog():
    st.write("Melde dich bei Bürgerstimme an.")
    with st.form("login_form"):
        email = st.text_input("E-Mail-Adresse", placeholder="name@beispiel.de")
        password = st.text_input("Passwort", type="password")
        submitted = st.form_submit_button("Anmelden", use_container_width=True)

    if submitted:
        if email.strip() and password:
            # Demo-Login: keine echte Authentifizierung.
            st.session_state.logged_in = True
            st.session_state.user_email = email.strip()
            st.session_state.show_login = False
            st.success("Du bist jetzt in der Demo angemeldet.")
            st.rerun()
        else:
            st.error("Bitte E-Mail-Adresse und Passwort eingeben.")


# ---------------------- Kopfbereich -------------------------

top_left, top_spacer, top_right = st.columns([3, 5, 2])

with top_left:
    st.markdown('<div class="brand">BÜRGERSTIMME.</div>', unsafe_allow_html=True)

with top_right:
    if st.session_state.logged_in:
        with st.popover("👤 Mein Profil", use_container_width=True):
            st.write("**Angemeldet als**")
            st.caption(st.session_state.user_email)
            if st.button("Abmelden", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.user_email = ""
                st.rerun()
    else:
        if st.button("↪ Anmelden", use_container_width=True):
            login_dialog()

# Navigation
# nav1, nav2, nav3, nav4 = st.columns([1, 1.4, 1, 1])
# with nav1:
#    st.page_link("Übersicht.py", label="Startseite", icon="🏠")
# with nav2:
#    st.markdown("**Abstimmungen**")
# with nav3:
#    st.markdown("Ergebnisse")
# with nav4:
#    st.markdown("Kontakt")

# st.divider()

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
    (c1, len(ABSTIMMUNGEN), "Alle Bürgerbegehren"),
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

                if st.button(
                    "Details ansehen",
                    key=f"details_{vote['id']}",
                    use_container_width=True,
                ):
                    st.session_state.selected_vote_id = vote["id"]
                    st.info(
                        f"Ausgewählt: {vote['titel']}. "
                        "Die Detailseite kann später über eine eigene "
                        "Streamlit-Seite angebunden werden."
                    )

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
