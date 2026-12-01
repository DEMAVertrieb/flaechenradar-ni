"""
B2G / B2B / B2C Routing-Brücke zwischen FlächenRadar und demavertrieb.com
Ordnet kommunalen Satzungs-, Bebauungsplan- und Kataster-Signalen die passende
Landebahn und eine rechtssichere Gesprächs-/Anschreiben-Vorlage zu.
"""

BASE_URL = "https://demavertrieb.com"

ROUTES = {
    "bplan_fokus": {
        "zielgruppe": "Kommunen / Bauamt / Planer (B2G)",
        "landing_url": f"{BASE_URL}/blog/bebauungsplan/",
        "sekundaer_url": f"{BASE_URL}/architekten/",
        "cta_text": "LV-Texte & Nachweise für Bebauungsplan-Auflagen anfordern",
        "kernargument": (
            "Rechtssichere Umsetzung von Versickerungs- und Rückhaltevorgaben im Bebauungsplan "
            "mit projektspezifisch belegtem Abflussbeiwert und Prüfzeugnissen."
        ),
    },
    "kataster_a_lead": {
        "zielgruppe": "Kommune / Bauhof / Gewerbe (B2G & B2B)",
        "landing_url": f"{BASE_URL}/behoerden/",
        "sekundaer_url": f"{BASE_URL}/pflaster-alternative/",
        "cta_text": "LV-Texte & Vorprüfung für Entsiegelungsfläche anfordern",
        "kernargument": (
            "Schwammstadt-Beitrag und Bauhof-Entlastung (TCO): kein Fugenunkraut, "
            "keine abgesackten Steine, Pflege per Kehren/Absaugen."
        ),
    },
    "verifiziert_2026": {
        "zielgruppe": "Eigentümer & Betriebe in Gebühren-Kommune (B2C & B2B)",
        "landing_url": f"{BASE_URL}/wasserdurchlaessige-flaeche/",
        "sekundaer_url": f"{BASE_URL}/analyse/",
        "cta_text": "Flächen-Check starten & Niederschlagswassergebühr prüfen",
        "kernargument": (
            "Versickerung vor Ort reduziert die versiegelte Fläche und senkt die laufende "
            "gesplittete Niederschlagswassergebühr."
        ),
    },
    "offen": {
        "zielgruppe": "Kommune / Bürger (Satzungs- & Flächen-Check)",
        "landing_url": f"{BASE_URL}/faq/",
        "sekundaer_url": f"{BASE_URL}/analyse/",
        "cta_text": "Fläche oder kommunale Satzung unverbindlich einordnen lassen",
        "kernargument": (
            "Ehrliche Vorprüfung von Unterbau, Nutzungslast und Versickerungsziel durch "
            "die unabhängige Systemberatung DEMA Vertrieb GbR."
        ),
    },
}


def route_signal(status: str = "offen", precheck_stufe: str = "", haupt_tn: str = "") -> dict:
    if precheck_stufe == "A" or haupt_tn in (
        "FlaecheBesondererFunktionalerPraegung",
        "Platz",
        "IndustrieUndGewerbeflaeche",
    ):
        key = "kataster_a_lead"
    elif status in ROUTES:
        key = status
    else:
        key = "offen"

    cfg = ROUTES[key].copy()
    cfg["route_key"] = key
    return cfg


def b2g_entwurf(gemeinde: str, anlass: str, route_cfg: dict) -> str:
    return (
        f"Betreff: Entsiegelung & versickerungsfähige Flächenbefestigung in {gemeinde} ({anlass})\n\n"
        f"Sehr geehrte Damen und Herren,\n\n"
        f"im Rahmen der kommunalen Klimaanpassung und Starkregenvorsorge ({anlass}) unterstützen wir "
        f"Bauämter, Tiefbauämter und Planungsbüros als unabhängige Systemberatung rund um "
        f"bema PU-Asphalt® – ohne eigene Bauausführung und ohne pauschale Preisversprechen.\n\n"
        f"Schwerpunkt für Ihr Vorhaben: {route_cfg['kernargument']}\n\n"
        f"Alle technischen Einordnungen, Antworten zu Bauhof-Pflege, Frost und Umweltverträglichkeit "
        f"sowie die Möglichkeit zur Anforderung von LV-Textbausteinen und Prüfzeugnissen finden Sie unter:\n"
        f"{route_cfg['landing_url']}\n\n"
        f"Mit freundlichen Grüßen\n"
        f"Mathis Schmidt · DEMA Vertrieb GbR (Werlte)"
    )


if __name__ == "__main__":
    from gebuehren import gebuehr
    for g in ["Lohne (Oldenburg)", "Lastrup", "Cappeln"]:
        info = gebuehr(g)
        r = route_signal(status=info["status"])
        print(f"=== {g} ({info['status']}) -> {r['landing_url']} ===")
        print(b2g_entwurf(g, info["satzung_titel"], r))
        print("-" * 50)
