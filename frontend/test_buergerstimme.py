from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_vom_konto_zum_ergebnis():
    app = AppTest.from_file(
        str(Path(__file__).with_name("buergerstimme.py")), default_timeout=15
    ).run()

    def klick(label):
        next(b for b in app.button if b.label == label).click().run()
        assert not app.exception

    def feld(label, wert):
        next(f for f in app.text_input if f.label == label).set_value(wert)

    klick("Anmelden")
    klick("Neu hier? Konto erstellen")
    feld("Testpasswort", "test1234")
    klick("Konto erstellen")
    feld("Testpasswort", "falsch")
    klick("Einloggen")
    assert app.error
    feld("Testpasswort", "test1234")
    klick("Einloggen")
    assert app.code
    feld("Einladungscode", "x")
    klick("Code einlösen")
    assert app.error
    feld("Einladungscode", app.code[0].value)
    klick("Code einlösen")
    assert app.success
    klick("Details ansehen")
    for option, aktion in [("Ja", "Stimme abgeben"), ("Nein", "Stimme ändern")]:
        app.radio[0].set_value(option)
        klick(aktion)
        assert app.success and not app.metric
    klick("Abstimmung beenden")
    assert app.info and not app.metric
    klick("Ergebnis veröffentlichen")
    assert app.metric[0].value == "1"
    assert "Nein: 1" in [m.value for m in app.markdown]
    klick("Abmelden")
    assert app.session_state.person is None
