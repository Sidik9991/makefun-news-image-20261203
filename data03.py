# data03.py — story data for news-image-20261203 (Thursday 3 December 2026)
# Written fresh in this session for the morning edition. 40 stories,
# 10 regions, 15 fields, 15 pictured. Date rule for this morning
# edition (see RESEARCH.md): a story counts as 3 Dec when the event
# happened on 3 Dec in its own time zone, OR was first reported after
# 16:00 UTC on 2 Dec (already 3 Dec in Asia-Pacific, where this
# morning edition is built), OR is scheduled for 3 Dec. Everything
# dated 2 Dec daytime or earlier is fenced into DATE CHECK below.
# Leads verified from two independent sources each.

DATE_LINE = "THURSDAY 3 DECEMBER 2026"
SUBHEAD = ("KYIV TOLL HITS 17  ·  KIM HEADS HOME  ·  "
           "FIRING-SQUAD EXECUTION DUE TODAY")

LEADS = [
    {
        "n": 1, "region": "Europe", "field": "War", "art": "blast",
        "kicker": "KYIV — DRONE BARRAGE, TOLL RISES",
        "headline": "Kyiv toll hits 17 after drone barrage",
        "deck": "Russia's drones hit the capital and Kharkiv; the "
                "toll rose through the night.",
        "banner": "17 DEAD IN KYIV · BUS STATION HIT",
        "source": "SBS · Reuters",
        "pin": (30.5, 50.4),  # Kyiv
    },
    {
        "n": 2, "region": "East Asia", "field": "Diplomacy",
        "art": "train",
        "kicker": "BEIJING — STATE VISIT ENDS",
        "headline": "Kim heads home after first state visit",
        "deck": "Xi gave the 21-gun welcome; Kim seeks the 'most "
                "special' tie with Beijing.",
        "banner": "KIM RETURNS · VISIT 1–3 DEC",
        "source": "Reuters · Xinhua",
        "pin": (116.4, 39.9),  # Beijing
    },
    {
        "n": 3, "region": "North America", "field": "Law",
        "art": "scales",
        "kicker": "FORT HOOD — DUE TODAY",
        "headline": "Firing-squad execution cleared for today",
        "deck": "Appeals court lifts the block on Nidal Hasan; "
                "first military execution since 1961.",
        "banner": "HASAN TO DIE TODAY · 10TH CIRCUIT",
        "source": "Reuters · AP",
        "pin": (-97.8, 31.1),  # Fort Hood, Texas
    },
]

PANELS = [
    {"n": 4, "region": "Europe", "field": "Politics", "art": "vote",
     "tag": "REPORTED",
     "headline": "Macron clears Lecornu to force budget",
     "line": "49.3 would pass 2027 budget without a vote; "
             "censure vote would follow.",
     "source": "Reuters · TF1", "pin": (2.35, 48.86)},
    {"n": 5, "region": "Middle East", "field": "Religion",
     "art": "church",
     "tag": "OFFICIAL",
     "headline": "King Charles condemns church attacks",
     "line": "Settlers torched churches in Taybeh and Aboud on "
             "Tue; Pope calls it racist.",
     "source": "Al Jazeera · Reuters", "pin": (35.3, 31.95)},
    {"n": 6, "region": "Caribbean", "field": "Health", "art": "cross",
     "tag": "OFFICIAL",
     "headline": "Haiti hospital reopens after gangs",
     "line": "Main public hospital back after 2 years shut; "
             "gangs still hold 70% of capital.",
     "source": "NBC · EFE", "pin": (-72.3, 18.5)},
    {"n": 7, "region": "Europe", "field": "Diplomacy",
     "art": "troops",
     "tag": "OFFICIAL",
     "headline": "Rubio warns Ukraine war could spread",
     "line": "US says a wider war would be worse; allies split "
             "on shooting down missiles.",
     "source": "Reuters · NBC", "pin": (4.35, 50.85)},
    {"n": 8, "region": "Europe", "field": "Politics", "art": "ballot",
     "tag": "REPORTED",
     "headline": "Feijóo seeks Vox budget pledge",
     "line": "PP wants Vox to back 4 budgets in writing; no "
             "formal talks yet, investiture in Jan.",
     "source": "AsiaToday · Reuters", "pin": (-3.7, 40.4)},
    {"n": 9, "region": "North America", "field": "Politics",
     "art": "vote",
     "tag": "OFFICIAL",
     "headline": "Ohio explains 2,500 uncounted ballots",
     "line": "2,567 votes missed in a database rebuild; House "
             "seat flips to Democrat.",
     "source": "Democracy Docket · AP", "pin": (-83.5, 41.6)},
    {"n": 10, "region": "North America", "field": "Society",
     "art": "coin",
     "tag": "OFFICIAL",
     "headline": "Americans gave $4.4bn on GivingTuesday",
     "line": "Donations rise as year-end giving collides with "
             "high prices; small gifts stressed.",
     "source": "AP · Miami Sun Times", "pin": (-74.0, 40.7)},
    {"n": 11, "region": "North America", "field": "Culture",
     "art": "droplet",
     "tag": "OFFICIAL",
     "headline": "Pantone opens Aqua Splash show today",
     "line": "2027 colour of the year, a blue-green, takes over "
             "Miami's Rubell Museum.",
     "source": "Pantone · AP", "pin": (-80.2, 25.8)},
    {"n": 12, "region": "Oceania", "field": "Sport", "art": "ball",
     "tag": "OFFICIAL",
     "headline": "Matildas draw 1–1 with Colombia",
     "line": "World Cup warm-up ends level as preparations for "
             "next year go on.",
     "source": "SBS · Reuters", "pin": (151.2, -33.9)},
    {"n": 13, "region": "Oceania", "field": "Politics",
     "art": "handshake",
     "tag": "REPORTED",
     "headline": "Australia backs any Bougainville deal",
     "line": "Canberra will support whatever independence deal "
             "Bougainville reaches.",
     "source": "SBS · Reuters", "pin": (155.5, -6.2)},
    {"n": 14, "region": "Europe", "field": "Security", "art": "hack",
     "tag": "OFFICIAL",
     "headline": "Estonia: 2nd sabotage try at drone maker",
     "line": "Guard stops a lone attacker at Threod Systems; "
             "first try in Nov tied to GRU.",
     "source": "ERR · Reuters", "pin": (24.75, 59.44)},
    {"n": 15, "region": "North America", "field": "Weather",
     "art": "sun",
     "tag": "OFFICIAL",
     "headline": "November heat smashed records",
     "line": "A 'crazy' warm November ran far above normal, at "
             "levels not due until the 2030s.",
     "source": "AP · Miami Sun Times", "pin": (-98.0, 39.8)},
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
    ("Scholz heckled at campus panel", "Reuters digest",
     "Europe", "Politics"),
    ("Nigeria launches tax reforms", "Reuters digest",
     "Africa", "Economy"),
    ("Saint Levant to play Istanbul Dec 10", "Reuters digest",
     "Middle East", "Culture"),
    ("Miss Universe welcomed home in Puerto Rico", "AP",
     "Caribbean", "Culture"),
    ("Trump rallies over airport rename", "Reuters digest",
     "North America", "Politics"),
    ("Sinner knee surgery; Aus Open in doubt", "Reuters",
     "Europe", "Sport"),
    ("Storm floods S California; 1 feared dead", "AP",
     "North America", "Weather"),
    ("AfD nears first state coalition", "Bahjom recap",
     "Europe", "Politics"),
    ("Dire wolf pack grows to 5 pups", "Colossal · AP",
     "Global", "Science"),
    ("Tusk: predecessors tapped my phone", "Disclosure News",
     "Europe", "Politics"),
    ("African states seek De Beers stake", "Disclosure News",
     "Africa", "Markets"),
    ("Russia aims back at the moon", "Disclosure News",
     "Europe", "Science"),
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
]

KPI = [
    ("17 DEAD", "KYIV TOLL"),
    ("21-GUN SALUTE", "KIM IN BEIJING"),
    ("2,567 BALLOTS", "OHIO, UNCOUNTED"),
    ("$4.4BN GIVEN", "GIVINGTUESDAY"),
    ("€54BN SAVINGS", "FRANCE BUDGET"),
    ("5 PUPS", "DIRE WOLVES"),
]

TIMELINE = [
    ("00:00", "Kyiv toll rises to 17"),
    ("01:00", "Kim leaves Beijing by rail"),
    ("02:00", "Haiti hospital opens"),
    ("03:00", "Lecornu 49.3 step"),
    ("04:00", "King Charles speaks out"),
    ("05:00", "Ohio ballots explained"),
    ("06:00", "Pantone show opens"),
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
                "SE Asia", "Africa", "North America", "Caribbean",
                "Oceania", "Global"]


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
    assert len(DIGEST) == 25, "need 25 digest lines"
    assert len(LEADS) + len(PANELS) + len(DIGEST) == 40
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
    assert sum(rc.values()) == 40
    assert len([r for r, v in rc.items() if v]) == 10, rc
    assert len(fc) == 15, fc
    return rc, fc


if __name__ == "__main__":
    print(validate())
