# data03r.py — story data for news-image-20261203 FULL-DAY REFRESH
# (Thursday 3 December 2026, built ~23:45 WIB 3 Dec / 16:45 UTC).
# 49 stories, 11 regions, 18 fields, 15 pictured. Replaces the morning
# edition's data (data03.py): leads re-ranked on full-day evidence.
# Date rule (same as morning, see RESEARCH.md): a story counts as 3 Dec
# when the event happened on 3 Dec in its own time zone, OR was first
# reported after 16:00 UTC on 2 Dec, OR is scheduled for 3 Dec.
# Changes vs morning: (1) Kyiv lead updated — Thu mall strike kills 4,
# Wed toll confirmed 24, 33 dead in 3 days (AP); (2) Kim lead reframed
# as the concluded visit (China FM confirms Thu); (3) November >2°C
# promoted to lead 3 (Copernicus 2.05°C, WMO statement Thu 3 Dec);
# (4) Hasan execution did NOT happen Thu — moved to Saturday (AP),
# demoted from lead to panel; (5) Mauritania 224 now BBC-verified,
# pictured panel with the 1 Dec sinking dated in the deck; (6) digest
# raised 25 -> 34 lines (49 stories total); (7) South America added
# (Lago Grande, Brazil Issue, 3 Dec) -> 11 regions; (8) new fields
# Climate, Space, Tech -> 18 fields. Leads verified from two
# independent sources each.

DATE_LINE = "THURSDAY 3 DECEMBER 2026"
SUBHEAD = ("KYIV HIT AGAIN  ·  KIM HEADS HOME  ·  "
           "NOVEMBER FIRST MONTH PAST 2°C")

LEADS = [
    {
        "n": 1, "region": "Europe", "field": "War", "art": "blast",
        "kicker": "KYIV — THIRD DAY OF DAYLIGHT STRIKES",
        "headline": "Kyiv hit again as toll reaches 24",
        "deck": "Mall strike kills 4 on Thu; Wed toll 24, 90 hurt; "
                "33 dead in 3 days.",
        "banner": "4 DEAD THU · TOLL 24 · 33 IN 3 DAYS",
        "source": "AP · Reuters",
        "pin": (30.5, 50.4),  # Kyiv
    },
    {
        "n": 2, "region": "East Asia", "field": "Diplomacy",
        "art": "train",
        "kicker": "BEIJING — VISIT ENDS",
        "headline": "Kim wraps up Beijing visit, heads home",
        "deck": "Tea with Xi, Tianjin tour, then the train home; "
                "first state visit since 1982.",
        "banner": "KIM LEAVES · VISIT 1–3 DEC",
        "source": "Reuters · AP",
        "pin": (116.4, 39.9),  # Beijing
    },
    {
        "n": 3, "region": "Global", "field": "Climate",
        "art": "sun",
        "kicker": "GLOBAL — FIRST MONTH PAST 2°C",
        "headline": "November first month ever past 2°C",
        "deck": "Copernicus: Nov ran 2.05°C over pre-industrial; "
                "WMO: strongest El Niño on record.",
        "banner": "2.05°C · 15 DAYS PAST 2°C",
        "source": "Copernicus · WMO",
        "pin": (6.14, 46.2),  # Geneva (WMO)
    },
]

PANELS = [
    {"n": 4, "region": "Africa", "field": "Migration", "art": "boat",
     "tag": "REPORTED",
     "headline": "224 dead off Mauritania in boat sinking",
     "line": "395 aboard, 171 survived; boat sank 1 Dec, toll "
             "confirmed by Senegal official.",
     "source": "BBC · Reuters", "pin": (-17.0, 20.9)},
    {"n": 5, "region": "North America", "field": "Law", "art": "note",
     "tag": "OFFICIAL",
     "headline": "Hasan execution put off to Saturday",
     "line": "Army moves firing squad to Sat for families to "
             "travel; Supreme Court appeal pending.",
     "source": "AP · Reuters", "pin": (-97.8, 31.1)},
    {"n": 6, "region": "East Asia", "field": "Law", "art": "scales",
     "tag": "OFFICIAL",
     "headline": "Kim Keon Hee's 5 years upheld",
     "line": "Top court final on gifts case; with 4-year term, "
             "ex-first lady faces 9 years total.",
     "source": "Reuters · Yonhap", "pin": (127.0, 37.5)},
    {"n": 7, "region": "Global", "field": "Space", "art": "probe",
     "tag": "OFFICIAL",
     "headline": "Europa Clipper flies past Earth",
     "line": "Gravity assist at 20:14 UTC, 3,140 km up, west of "
             "Africa; Jupiter arrival 2030.",
     "source": "NASA · EarthSky", "pin": (-17.0, 5.0)},
    {"n": 8, "region": "South Asia", "field": "Weather",
     "art": "droplet",
     "tag": "OFFICIAL",
     "headline": "Nepal declares 4,000 flood missing dead",
     "line": "August floods toll nearly doubles; death "
             "certificates now cleared for families.",
     "source": "AP · Reuters", "pin": (85.3, 27.7)},
    {"n": 9, "region": "North America", "field": "Politics",
     "art": "ballot",
     "tag": "OFFICIAL",
     "headline": "Senate passes Epstein files bill",
     "line": "Unanimous, a day after House 419–4; bill now goes "
             "to President Trump.",
     "source": "AP · Reuters", "pin": (-77.0, 38.9)},
    {"n": 10, "region": "Middle East", "field": "War", "art": "tanker",
     "tag": "REPORTED",
     "headline": "Tanker hits mine in Strait of Hormuz",
     "line": "IRGC: tanker exploded and caught fire leaving "
             "strait on unauthorised route.",
     "source": "Reuters · IRGC", "pin": (56.5, 26.5)},
    {"n": 11, "region": "Middle East", "field": "War", "art": "drone",
     "tag": "REPORTED",
     "headline": "Houthi missile debris injures 4 in Riyadh",
     "line": "Intercepted missile debris hits office tower; "
             "drone strike kills 4 children in Yemen.",
     "source": "Al Jazeera · AP", "pin": (46.7, 24.6)},
    {"n": 12, "region": "Europe", "field": "Politics", "art": "vote",
     "tag": "OFFICIAL",
     "headline": "Norway ousts Nobel Peace Prize chair",
     "line": "Labour removes Jørgen Watne Frydnes in "
             "unprecedented shake-up of committee.",
     "source": "Reuters · AP", "pin": (10.75, 59.9)},
    {"n": 13, "region": "Europe", "field": "Diplomacy",
     "art": "handshake",
     "tag": "OFFICIAL",
     "headline": "Berlin summons Russian envoy",
     "line": "Germany protests embassy damage in Kyiv; Moscow "
             "accused of duplicity.",
     "source": "Reuters", "pin": (13.4, 52.5)},
    {"n": 14, "region": "Europe", "field": "Politics", "art": "vote",
     "tag": "REPORTED",
     "headline": "Macron clears Lecornu to force budget",
     "line": "49.3 would pass 2027 budget without a vote; "
             "censure vote would follow.",
     "source": "Reuters · TF1", "pin": (2.35, 48.86)},
    {"n": 15, "region": "Caribbean", "field": "Health", "art": "cross",
     "tag": "OFFICIAL",
     "headline": "Haiti hospital reopens after gangs",
     "line": "Main public hospital back after 2 years shut; "
             "gangs still hold 70% of capital.",
     "source": "NBC · EFE", "pin": (-72.3, 18.5)},
]

# (headline, source, region, field) — one line each in the digest.
DIGEST = [
    ("Kharkiv bus station strike kills 6", "Reuters · NBC",
     "Europe", "War"),
    ("Kyiv university hit; student killed", "SBS digest",
     "Europe", "War"),
    ("Ukraine hits 2 S-400 launchers in Russia", "Reuters digest",
     "Europe", "War"),
    ("US senators eye Saudi nuclear pact action", "Reuters digest",
     "North America", "Diplomacy"),
    ("Indonesia seeks clarity on Gaza force", "Reuters digest",
     "SE Asia", "Diplomacy"),
    ("Vanuatu opens 2nd legal front vs France", "Reuters digest",
     "Oceania", "Law"),
    ("Romania talks Black Sea security", "Reuters digest",
     "Europe", "Diplomacy"),
    ("Nigeria launches tax reforms", "Reuters digest",
     "Africa", "Economy"),
    ("Miss Universe welcomed home in Puerto Rico", "AP",
     "Caribbean", "Culture"),
    ("Sinner knee surgery; Aus Open in doubt", "Reuters",
     "Europe", "Sport"),
    ("Storm floods S California; 1 feared dead", "AP",
     "North America", "Weather"),
    ("AfD nears first state coalition", "Bahjom recap",
     "Europe", "Politics"),
    ("Dire wolf pack grows to 5 pups", "Colossal · AP",
     "Global", "Science"),
    ("African states seek De Beers stake", "Disclosure News",
     "Africa", "Markets"),
    ("Paris to host shadow-fleet talks Fri", "Reuters",
     "Europe", "Diplomacy"),
    ("US deportee flight to Bangui due Thu", "Reuters",
     "Africa", "Migration"),
    ("Rain floods Gaza tents, hospitals", "NBC",
     "Middle East", "Weather"),
    ("Cambodia probes citizens sent to Ukraine front", "NBC",
     "SE Asia", "War"),
    ("Pope calls settler church attacks racist", "Reuters · AP",
     "Global", "Religion"),
    ("Sensex falls 1% as RBI call looms", "India Issue",
     "South Asia", "Markets"),
    ("Pantone opens Aqua Splash show today", "Pantone · AP",
     "North America", "Culture"),
    ("Matildas draw 1–1 with Colombia", "SBS",
     "Oceania", "Sport"),
    ("Australia backs any Bougainville deal", "SBS",
     "Oceania", "Politics"),
    ("King Charles condemns church attacks", "Al Jazeera",
     "Middle East", "Religion"),
    ("Rubio warns Ukraine war could spread", "Reuters",
     "Europe", "Diplomacy"),
    ("Feijóo seeks Vox budget pledge", "AsiaToday",
     "Europe", "Politics"),
    ("Ohio explains 2,500 uncounted ballots", "Democracy Docket",
     "North America", "Politics"),
    ("Americans gave $4.4bn on GivingTuesday", "AP",
     "North America", "Society"),
    ("Estonia: 2nd sabotage try at drone maker", "ERR",
     "Europe", "Security"),
    ("Ukraine hits Taneco refinery in Tatarstan", "Reuters",
     "Europe", "War"),
    ("Russia says 918 drones downed overnight", "Reuters",
     "Europe", "War"),
    ("Spotify Wrapped: Bad Bunny tops again", "Spotify",
     "Global", "Culture"),
    ("Google launches Gemini 4", "Google",
     "North America", "Tech"),
    ("Lago Grande shrinks 70% in El Niño", "Brazil Issue",
     "South America", "Climate"),
]

KPI = [
    ("33 DEAD", "UKRAINE, 3 DAYS"),
    ("2.05°C", "NOVEMBER VS 1850–1900"),
    ("224 DEAD", "MAURITANIA BOAT"),
    ("9 YEARS", "KIM KEON HEE TOTAL"),
    ("3,140 KM", "CLIPPER FLYBY"),
    ("4,000 DEAD", "NEPAL FLOODS"),
]

TIMELINE = [
    ("01:00", "Kim Keon Hee: 5 years"),
    ("06:00", "Kyiv mall hit, 4 dead"),
    ("08:00", "WMO: record El Niño"),
    ("10:00", "Beijing: Kim visit over"),
    ("12:00", "Hasan execution to Sat"),
    ("16:00", "Nepal: 4,000 flood dead"),
    ("20:14", "Clipper flies past Earth"),
]

DATE_CHECK = [
    ("Buffett dies, 96", "Tue 1 Dec"),
    ("Caine dies, 93", "Tue 1 Dec"),
    ("UN Lebanon war-crimes report", "Tue 1 Dec"),
    ("Mexico 6.8 quake", "Mon 30 Nov"),
    ("Alaska 7.5 quake, warning lifted", "Sun 30 Nov"),
    ("Myanmar bus crash, 24 dead", "Sun 29 Nov"),
    ("MSF Gaza clinic strike, 2 dead", "Fri 27 Nov"),
    ("OpenAI countersues Apple", "Fri 27 Nov"),
    ("Iran used Starlink — WaPo", "Sat 28 Nov"),
    ("NATO ministers meet", "Wed 2 Dec"),
    ("€100bn defence bank signed", "Mon 30 Nov"),
    ("Nvidia 200,000 GPUs for Israel", "Mon 30 Nov"),
    ("Hasina: risk death to return", "Tue 1 Dec"),
]

REGION_ORDER = ["Europe", "Middle East", "East Asia", "South Asia",
                "SE Asia", "South America", "Africa", "North America",
                "Caribbean", "Oceania", "Global"]


def stories():
    out = []
    for L in LEADS:
        out.append({"region": L["region"], "field": L["field"]})
    for p in PANELS:
        out.append({"region": p["region"], "field": p["field"]})
    for (_t, _s, r, f) in DIGEST:
        out.append({"region": r, "field": f})
    return out


def counts():
    from collections import Counter
    c = Counter(s["region"] for s in stories())
    f = Counter(s["field"] for s in stories())
    return ({r: c.get(r, 0) for r in REGION_ORDER}, dict(f))


def validate():
    assert len(LEADS) == 3, "need 3 leads"
    assert len(PANELS) == 12, "need 12 panels"
    assert len(DIGEST) == 34, "need 34 digest lines"
    assert len(LEADS) + len(PANELS) + len(DIGEST) == 49
    for L in LEADS:
        assert len(L["deck"]) <= 90, f"lead deck too long: {L['deck']}"
        assert len(L["banner"]) <= 40, f"banner too long: {L['banner']}"
        assert L["source"]
    for p in PANELS:
        assert len(p["headline"]) <= 48, f"panel headline too long: {p['headline']}"
        assert len(p["line"]) <= 90, f"panel line too long: {p['line']}"
        assert p["tag"] in ("CLAIM", "REPORTED", "OFFICIAL")
    for (t, s, r, _f) in DIGEST:
        assert len(t) <= 52, f"digest too long: {t}"
        assert s and r
    assert len(KPI) == 6
    assert len(TIMELINE) == 7
    pins = [s["pin"] for s in LEADS + PANELS]
    assert len(pins) == 15
    assert len({s["n"] for s in LEADS + PANELS}) == 15
    rc, fc = counts()
    assert sum(rc.values()) == 49
    assert len([r for r, v in rc.items() if v]) == 11, rc
    assert len(fc) == 18, fc
    return rc, fc


if __name__ == "__main__":
    print(validate())
