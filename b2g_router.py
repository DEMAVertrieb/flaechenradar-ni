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
    key = route_cfg.get("route_key", "offen")
    signatur = "Mit freundlichen Grüßen\nMathis Schmidt · DEMA Vertrieb GbR (Werlte)"

    if key == "verifiziert_2026":
        return (
            f"Betreff: Versickerungsfähige Hoffläche & Niederschlagswassergebühr in {gemeinde}\n\n"
            f"Sehr geehrte Damen und Herren,\n\n"
            f"durch die gesplittete Niederschlagswassergebühr in {gemeinde} fallen für klassisch versiegelte "
            f"Hof-, Zufahrts- und Betriebsflächen laufende jährliche Abgaben an.\n\n"
            f"Als unabhängige Systemberatung für bema PU-Asphalt® unterstützen wir Eigentümer und Betriebe "
            f"dabei, geeignete Flächen fugenlos und versickerungsfähig zu gestalten – ohne eigene Bauausführung "
            f"und ohne pauschale Preisversprechen. {route_cfg['kernargument']}\n\n"
            f"Alle Informationen zu technischen Voraussetzungen und zur kostenlosen Ersteinschätzung finden Sie unter:\n"
            f"{route_cfg['landing_url']}\n\n"
            f"{signatur}"
        )

    if key == "offen":
        return (
            f"Betreff: Unverbindliche Einordnung versickerungsfähiger Flächenbefestigung in {gemeinde}\n\n"
            f"Sehr geehrte Damen und Herren,\n\n"
            f"bei der Planung oder Sanierung von Zufahrten, Betriebshöfen und kommunalen Außenflächen "
            f"gewinnen versickerungsfähige Beläge zur Regenwasserentlastung zunehmend an Bedeutung.\n\n"
            f"Als unabhängige Systemberatung rund um bema PU-Asphalt® prüfen wir vorab fachlich, ob ein "
            f"offenporiger Aufbau für das jeweilige Vorhaben in {gemeinde} technisch infrage kommt – "
            f"ohne eigene Bauausführung und ohne pauschale Quadratmeterpreise. Eine erste Einschätzung von Unterbau, Nutzungslast und Versickerungsziel erfolgt unverbindlich.\n\n"
            f"Häufige Fragen zu Belastbarkeit, Bauhof-Pflege, Frostverhalten und Nachweisen haben wir unter:\n"
            f"{route_cfg['landing_url']}\n\n"
            f"{signatur}"
        )

    # bplan_fokus & kataster_a_lead (echtes B2G an Bauamt / Planer / Bauhof)
    thema_label = (
        "Versickerung & Schwammstadt im Bebauungsplan"
        if key == "bplan_fokus"
        else "Kommunale Flächenentsiegelung & Bauhof-Entlastung"
    )
    return (
        f"Betreff: {thema_label} in {gemeinde}\n\n"
        f"Sehr geehrte Damen und Herren,\n\n"
        f"bei Bauleitplanung, Erschließung und Sanierung kommunaler Außenflächen unterstützt die "
        f"DEMA Vertrieb GbR Bauämter, Tiefbauämter und Planungsbüros als unabhängige Systemberatung "
        f"rund um bema PU-Asphalt® – ohne eigene Bauausführung und ohne pauschale Preisversprechen.\n\n"
        f"Schwerpunkt für {gemeinde}: {route_cfg['kernargument']}\n\n"
        f"Technische Einordnungen, Antworten zu Bauhof-Pflege, Frost und Umweltverträglichkeit sowie "
        f"die Möglichkeit zur Anforderung von LV-Textbausteinen und Prüfzeugnissen finden Sie unter:\n"
        f"{route_cfg['landing_url']}\n\n"
        f"{signatur}"
    )


if __name__ == "__main__":
    from gebuehren import gebuehr
    for g in ["Lohne (Oldenburg)", "Lastrup", "Cappeln"]:
        info = gebuehr(g)
        r = route_signal(status=info["status"])
        print(f"=== {g} ({info['status']}) -> {r['landing_url']} ===")
        print(b2g_entwurf(g, info["satzung_titel"], r))
        print("-" * 50)
