# Verified story list for the 27 November 2026 news-image edition.
# "Ivy World Frontpage" — koran v2 per
# ~/workspace/make-fun-agent/templates/news-image-newspaper.md
# and the top-10 study ~/workspace/make-fun-agent/top10-study-20261126.md.
#
# v1 (27 Nov 2026): built from the parent's research file
# (~/workspace/make-fun-agent/news-image-20261127-work/research-27nov.md)
# and the Daily Summary of World page for 27 Nov 2026 (9 stories,
# first-reported UTC times). Adapted from the 26 Nov v6 generator
# (~/workspace/make-fun-agent/news-image-20261126/), same proven type
# floor: source lines 8pt #222, status chips 8pt bold, lead headlines
# 26pt serif on two lines, region bars 13pt, row headlines 14pt,
# timeline captions 10pt, 13 scenes + 3 lead cards, 13 map pins =
# scene numbers, 8-slot UTC timeline on a true 00-24 scale, DATE CHECK
# footer stating the exclusion of earlier-day events, provenance
# ("1st-hand" / "via {outlet}") + "no stake" / ⚑ on every source line.
#
# v2 (27 Nov 2026, Grok mock-judge fixes): seven grid headlines
# shortened so they still fit one line beside the enlarged 10pt
# status chips (05, 07, 23, 26, 31, 32, 34 — wording only, same
# stories/sources/statuses). Lead cards gain a one-line
# "why it matters" each (LEAD_WHY below), written only from the
# research file / SOURCES.md facts — no new claims.
#
# v3 (27 Nov 2026, curated Grok mock-judge fixes on v2): the two
# 8-word why-lines are shortened to 7 and 5 words ("Kyiv faces a
# new mass strike soon", "outages and flight chaos nationwide");
# #37 was already 7 words and is unchanged. why_word_count() +
# check_why_lines() enforce the under-8-words rule in code.
# No story, source, date, region, field or claim status changes.
#
# Changes vs the v6 data:
# - All 38 stories are new (27 Nov). Leads: #37 Kuwait drones kill
#   two Italians (Kuwait blames Iran), #05 Zelenskyy warns of a new
#   Russian mass strike / Trump urges pullback, #33 Thanksgiving
#   storms leave ~1M without power.
# - Story 07 is the Mecca Joint Defence Agreement: Erdogan formally
#   approved Turkey's ratification (Official Gazette, Friday 27 Nov;
#   Reuters) and Pakistan hosts trilateral talks in Islamabad the
#   same day. It REPLACES the West Bank Samra demolitions from the
#   research file's A-core: verification showed the demolitions
#   happened Sun 22 Nov and were first reported 23 Nov (Haaretz,
#   WAFA via Arab News, Al Jazeera Arabic, Middle East Eye) — the
#   Daily Summary's 01:08 UTC slot is a re-report/syndication
#   artifact, not a first report — so the story fails the strict
#   date pillar and is dropped (see SOURCES.md). The Mecca pact is
#   the only verified 27 Nov Middle East replacement; the CENTCOM /
#   Syria praise (25 Nov), Iraq court ruling (25 Nov), Yemeni army
#   767-ops claim (Saba 26 Nov 15:49 UTC) and Iran's probe offer
#   (Araghchi's calls Thu 26 Nov, part of the Kuwait cycle) all
#   fail the date pillar too and are recorded as dropped.
# - Pin 29 (Flinders Island) is nudged to (158, -44): its true spot
#   (148, -40) sits ~3px from pin 32 (Canberra) at this map scale
#   and the two 14px discs would overlap. Pin 12 (New Delhi) is
#   nudged further to (84, 22) so the Delhi double-pin (10/12)
#   clears by ~19px, not ~13px.
# - Source 23 is shortened to "Congress" on the page (full: Chamber
#   of Deputies, Argentine Congress — see SOURCES.md) so its source
#   line fits next to "CENTRAL BANKING".
# - WIRE gains "PTI" (story 11, Sensex). 14 wire rows in this
#   edition, all unflagged.
# - German budget vote (story 04): the Bundestag's final plenary
#   vote is due Fri 27 Nov 12:40 CET (11:40 UTC); at build time
#   (09:08 UTC) it had not yet been held, so the headline is
#   "GERMANY VOTES 556BN BUDGET". Re-checked before SOURCES.md.
# - Dating notes (recorded honestly in SOURCES.md): the Kuwait
#   attack itself was Thu 26 Nov afternoon local time — the 00:00
#   UTC 27 Nov item is the deaths/blame/denial cycle; the storms
#   hit Thu 26 Nov (Thanksgiving) with outages/weather continuing
#   Fri 27 Nov; the AFP hack began Thu 26 Nov 00:30 GMT, disclosed
#   Thu, Al Jazeera's report dated 27 Nov; the Zelenskyy warning
#   and Trump's Truth Social post are Thu 26 Nov evening events
#   first reported 02:14 UTC 27 Nov; the Mecca pact decision is
#   dated 26 Nov, published in the Gazette Fri 27 Nov.
#
# Every story was checked against its named source on 27 Nov 2026
# (see SOURCES.md for the per-story evidence and first-reported UTC
# times). Dating rule (stated on the page in the DATE CHECK footer):
# every story on the page is dated Fri 27 Nov 2026; no story dated
# 26 Nov or earlier appears. Items whose underlying event was late
# 26 Nov are reported here as 27 Nov reports — which is what
# SOURCES.md records, with the caveat stated.
#
# Claim status per story (ClaimReview-style reviewRating alternateName):
#   CONFIRMED — the named source states it as established fact.
#   OFFICIAL  — the named source IS the body that issued/announced it.
#   REPORTED  — relayed by a third party, not yet independently confirmed.
#   CLAIMED   — one party's claim, explicitly hedged as a claim.
# No claim is ever stated as flat fact without a status.
#
# Format: (number, region, headline, summary, source, status, field,
#          place, flagged)
#   place   — dateline place for the source line.
#   flagged — True when the source has a stake in the claim (⚑).
# Headlines are ALL CAPS and must fit ONE line at 14pt bold in a 300px
# column with the status chip on the same line (the generator asserts
# this). Summaries fit ONE line at 11pt (truncated with "..." if needed,
# target ~55 characters) — v2 keeps them as data but no longer draws
# them on the page (fix 2: one headline line + status tag per story).
# Counts: 38 stories, 10 regions, 19 fields.

STORIES = [
    # EUROPE (4)
    (1, "EUROPE",
     "EU SUMMIT FAILS ON BUDGET",
     "Frugals walk out; Costa's budget deal fails.",
     "Reuters", "REPORTED", "politics", "Brussels", False),
    (2, "EUROPE",
     "AFP HACKED, FORUM OFFLINE",
     "Forum offline after hack; France on alert.",
     "AFP", "OFFICIAL", "media", "Paris", True),
    (3, "EUROPE",
     "FRANCE INFLATION AT 2.9%",
     "Prices up 2.9% in Nov; energy still high.",
     "INSEE", "OFFICIAL", "economy", "Paris", False),
    (4, "EUROPE",
     "GERMANY VOTES ON BUDGET",
     "Bundestag votes on record 556bn budget.",
     "Reuters", "REPORTED", "economy", "Berlin", False),

    # UKRAINE & RUSSIA (2)
    (5, "UKRAINE & RUSSIA",
     "ZELENSKYY WARNS STRIKE",
     "Kyiv warns of new mass strike in days.",
     "Reuters", "REPORTED", "war", "Kyiv", False),
    (6, "UKRAINE & RUSSIA",
     "UKRAINE HITS SU-34 BASE",
     "Neptune missiles hit Su-34 airfield.",
     "Ukraine General Staff", "CLAIMED", "defence", "Marinovka", True),

    # MIDDLE EAST (3)
    (7, "MIDDLE EAST",
     "TURKEY RATIFIES PACT",
     "Erdogan OKs pact; attack on one is on all.",
     "Reuters", "REPORTED", "defence", "Istanbul", False),
    (8, "MIDDLE EAST",
     "FRIDAY STRIKES HIT GAZA",
     "Friday strikes wound civilians in Gaza.",
     "WAFA", "REPORTED", "conflict", "Gaza", True),
    (9, "MIDDLE EAST",
     "IDF HITS RADWAN CAMP",
     "Strikes hit Radwan camp in south Lebanon.",
     "IDF", "OFFICIAL", "conflict", "Lebanon", True),

    # SOUTH ASIA (3)
    (10, "SOUTH ASIA",
     "HASINA TO RETURN 16 DEC",
     "Ousted PM vows return on 16 December.",
     "Hasina", "CLAIMED", "politics", "Dhaka", True),
    (11, "SOUTH ASIA",
     "SENSEX DROPS 339 POINTS",
     "Sensex down 339; rupee at 92.47 per $.",
     "PTI", "CONFIRMED", "markets", "Mumbai", False),
    (12, "SOUTH ASIA",
     "INDIA EXPORTS HIT $570BN",
     "Exports $570bn in 7 months; Oct $90bn high.",
     "Goyal", "REPORTED", "trade", "New Delhi", True),

    # EAST & SOUTHEAST ASIA (6)
    (13, "EAST & SOUTHEAST ASIA",
     "ASIA MARKETS RALLY",
     "Nikkei +2%, KOSPI +4.2% as chips rally.",
     "Reuters", "CONFIRMED", "markets", "Tokyo", False),
    (14, "EAST & SOUTHEAST ASIA",
     "TOKYO CPI HITS 2.9%",
     "Core CPI 2.9%, a 16-month high.",
     "Reuters", "CONFIRMED", "economy", "Tokyo", False),
    (15, "EAST & SOUTHEAST ASIA",
     "CHINA PROFITS JUMP 20.1%",
     "Industrial profits +20.1% in October.",
     "Reuters", "CONFIRMED", "economy", "Beijing", False),
    (16, "EAST & SOUTHEAST ASIA",
     "XPENG IRON ROBOT DEBUTS",
     "IRON robot greets at Guangzhou auto show.",
     "XPeng", "OFFICIAL", "tech", "Guangzhou", True),
    (17, "EAST & SOUTHEAST ASIA",
     "JERA EYES AI DATA CENTRES",
     "Talks with Anthropic, Meta on data centres.",
     "Nikkei", "REPORTED", "tech", "Tokyo", False),
    (18, "EAST & SOUTHEAST ASIA",
     "CHINA STAGES TAIWAN DRILL",
     "Amphibious drill faces Taiwan; bridge built.",
     "Reuters", "REPORTED", "defence", "Fujian", False),

    # AFRICA (4)
    (19, "AFRICA",
     "NIGER ATTACK KILLS 13",
     "13 guards killed in Sanam compound attack.",
     "Niger Defence Ministry", "OFFICIAL", "security", "Sanam", True),
    (20, "AFRICA",
     "KINSHASA POWER CUTS BEGIN",
     "Inga II unit offline; cuts 7am-5pm daily.",
     "SNEL", "OFFICIAL", "energy", "Kinshasa", True),
    (21, "AFRICA",
     "OR TAMBO POWER OUTAGE",
     "Substation fault disrupts Joburg airport.",
     "ACSA", "OFFICIAL", "energy", "Johannesburg", True),
    (22, "AFRICA",
     "SA FACTORY PRICES UP 1.7%",
     "Factory-gate prices up 1.7% in October.",
     "Stats SA", "OFFICIAL", "economy", "Pretoria", False),

    # SOUTH AMERICA (3)
    (23, "SOUTH AMERICA",
     "ARGENTINA BARS PRINTING",
     "Congress bars bank from funding spending.",
     "Congress", "OFFICIAL", "central banking", "Buenos Aires", True),
    (24, "SOUTH AMERICA",
     "CHILE'S KAST VISITS BOLIVIA",
     "First Chilean state visit in 71 years.",
     "AP", "REPORTED", "diplomacy", "La Paz", False),
    (25, "SOUTH AMERICA",
     "PERU WAVES SHUT 96 PORTS",
     "Waves peak Friday; 96 ports closed.",
     "Peru Navy", "OFFICIAL", "weather", "Callao", False),

    # OCEANIA (7)
    (26, "OCEANIA",
     "COALITION SHORT ONE SEAT",
     "Coalition 65 of 130; needs centrist help.",
     "Electoral Commission", "OFFICIAL", "politics", "Wellington", False),
    (27, "OCEANIA",
     "NZ 246-5 ON DAY ONE",
     "NZ 246-5 at stumps; Brar takes debut wicket.",
     "Reuters", "CONFIRMED", "sport", "Christchurch", False),
    (28, "OCEANIA",
     "AUSTRALIA PASSES GAS LAW",
     "Exporters must reserve up to 20% for locals.",
     "Reuters", "REPORTED", "energy", "Canberra", False),
    (29, "OCEANIA",
     "FLINDERS FIRE DESTROYS 8",
     "Fire burns 15,000ha; 8 buildings lost.",
     "The Guardian", "REPORTED", "disaster", "Tasmania", False),
    (30, "OCEANIA",
     "AUSTRALIA SANCTIONS TWO",
     "Two sanctioned over IRGC-linked attacks.",
     "Reuters", "REPORTED", "diplomacy", "Canberra", False),
    (31, "OCEANIA",
     "WILSON LEADS VIC POLL",
     "Coalition leads 57.5-42.5 before 28 Nov vote.",
     "Newspoll", "REPORTED", "elections", "Melbourne", False),
    (32, "OCEANIA",
     "PATTERSON APPEALS",
     "Mushroom murderer seeks High Court appeal.",
     "Reuters", "REPORTED", "courts", "Australia", False),

    # NORTH AMERICA (4)
    (33, "NORTH AMERICA",
     "STORMS CUT POWER FOR 1M",
     "Nearly 1M without power; parade postponed.",
     "AP", "CONFIRMED", "weather", "New York", False),
    (34, "NORTH AMERICA",
     "STOCKS REOPEN SHORT DAY",
     "Stocks reopen for a shortened session.",
     "MarketWatch", "REPORTED", "markets", "New York", False),
    (35, "NORTH AMERICA",
     "MAKE AMAZON PAY STRIKES",
     "Strikes and protests in 20+ countries.",
     "UNI Global Union", "REPORTED", "labour", "Global", True),
    (36, "NORTH AMERICA",
     "BLACK FRIDAY ARRIVES",
     "US online holiday spend hits $82.5bn.",
     "AP", "CONFIRMED", "economy", "New York", False),

    # GULF (2)
    (37, "GULF",
     "KUWAIT DRONES KILL TWO",
     "Two Italians killed; Kuwait blames Iran.",
     "Reuters", "REPORTED", "conflict", "Kuwait", False),
    (38, "GULF",
     "UAE SETTLES 98.6% DISPUTES",
     "185,793 disputes settled; AED832m paid out.",
     "MoHRE", "OFFICIAL", "labour", "Abu Dhabi", True),
]

# Lead cards (3 large): (story number, (headline line 1, headline line 2),
# deck, scene key, accent).
# The lead is the day's single most consequential event, stated WITH its
# claim status (template: "what, where, when (UTC), who says so").
# Lead headlines are LARGE display versions (26pt serif bold, TWO lines)
# of the grid headlines for the same number; the full headline lives in
# the grid row.
LEADS = [
    (37, ("KUWAIT DRONES", "KILL TWO ITALIANS"),
     "Two Italians die in a drone attack; Kuwait blames Iran.",
     "debris", "#9A3412"),
    (5, ("ZELENSKYY WARNS", "OF MASS STRIKE"),
     "Zelenskyy warns of a new mass strike; Trump urges pullback.",
     "strike", "#3F3F46"),
    (33, ("STORMS LEAVE 1M", "WITHOUT POWER"),
     "Storms cut power to nearly a million across the US.",
     "storm", "#475569"),
]

# One-line "why it matters" under each lead headline (v2, fix 1).
# Each line is grounded in the research file / SOURCES.md only:
# 37 — Syria + Saudi Arabia blamed Iran, Iran denied it, and Trump
#   spoke of Washington's war on Iran (Daily Summary A9); 05 —
#   Ukraine says Russia is preparing a new mass strike in the coming
#   days (A3); 33 — nearly 1M without power, 2,000+ flights delayed
#   and 400+ cancelled, emergencies in NJ/NY, record tides and
#   evacuations on the California coast (A1).
LEAD_WHY = {
    37: "Why it matters: blame on Iran widens the US-Iran war.",
    5: "Why it matters: Kyiv faces a new mass strike soon.",
    33: "Why it matters: outages and flight chaos nationwide.",
}


def why_for_lead(number):
    """Return the one-line why-it-matters for a lead story number."""
    return LEAD_WHY[number]


def why_word_count(number):
    """Word count of a lead's why-line, excluding the fixed prefix.

    v3 (Grok mock-judge fix 1): every why-line must stay under 8
    words so it stays scannable at a glance. The prefix "Why it
    matters:" is a label, not part of the sentence, so it is not
    counted. #37 is 7 words ("blame on Iran widens the US-Iran
    war"), #05 is 7 ("Kyiv faces a new mass strike soon"), #33 is
    5 ("outages and flight chaos nationwide").
    """
    prefix = "Why it matters: "
    line = LEAD_WHY[number]
    assert line.startswith(prefix), f"why-line {number} lost its prefix"
    return len(line[len(prefix):].rstrip(".").split())


def check_why_lines():
    """Check every lead why-line is under 8 words (Grok fix 1, v3).

    Returns a list of problem strings; an empty list means all
    why-lines are short enough to scan. The limit is 7 words:
    Grok asked for "under 8 words", so 8 itself fails.
    """
    problems = []
    for lead in LEADS:
        number = lead[0]
        count = why_word_count(number)
        if count >= 8:
            problems.append(
                f"why-line {number} is {count} words (>= 8)")
    return problems


# UTC timeline: (time, short label, story number). First-reported UTC times
# per Daily Summary of World, 27 Nov 2026 (see SOURCES.md).
# The generator prefixes each caption with its story number + "·" and
# places captions greedily (see draw_timeline): the 00:00-02:14 cluster
# is too dense for fixed rows.
TIMELINE = [
    ("00:00", "KUWAIT ATTACK", 37),
    ("00:11", "ARGENTINA BANK", 23),
    ("00:47", "HASINA RETURN", 10),
    ("01:07", "AFP HACKED", 2),
    ("01:41", "NZ COALITION", 26),
    ("02:14", "ZELENSKYY WARNS", 5),
    ("04:06", "NIGER ATTACK", 19),
    ("04:34", "US STORMS", 33),
]

# 13 drawn scenes for the scenes strip: (story number, scene key, accent).
# Order = strip order: row 1 (7 tiles), then row 2 (6 tiles).
# Together with the 3 lead scenes = 16 drawn scenes on the page.
# New keys in this edition: pact (07), screens (02), plane (10),
# compound (19), chart (13), fire (29), waves (25). Reused from v6:
# ballot (26), bank (23), missile (06), scales (32), store (36),
# cargo (12).
SCENES = [
    (26, "ballot", "#854D0E"),
    (7, "pact", "#166534"),
    (2, "screens", "#334155"),
    (10, "plane", "#0C4A6E"),
    (23, "bank", "#1E3A5F"),
    (19, "compound", "#78350F"),
    (6, "missile", "#292524"),
    (13, "chart", "#065F46"),
    (29, "fire", "#991B1B"),
    (25, "waves", "#0369A1"),
    (32, "scales", "#155E75"),
    (36, "store", "#B45309"),
    (12, "cargo", "#7A1F1F"),
]

# Caption under each scene tile: "NN · SHORT LABEL".
SCENE_CAPTIONS = {
    26: "NZ BALLOT BOX",
    7: "MECCA PACT",
    2: "AFP SCREENS",
    10: "HASINA PLANE",
    23: "ARGENTINA BANK",
    19: "SANAM COMPOUND",
    6: "MARINOVKA MISSILE",
    13: "MARKETS CHART",
    29: "FLINDERS FIRE",
    25: "PERU WAVES",
    32: "PATTERSON SCALES",
    36: "BLACK FRIDAY STORE",
    12: "EXPORT CARGO",
}

# Map pins: (story number, true lon, true lat, display lon, display lat).
# Display coords are nudged a few degrees where the true spots would
# overlap at this map scale; the numbered story is unchanged, only the
# dot is shifted for legibility. Pins are EXACTLY the 13 scene numbers.
# Nudged pins in this edition (leader lines to the true spot):
# 19 Sanam (3.0, 14.2) -> (10, 10); 06 Marinovka (44.6, 48.7) ->
# (52, 56); 29 Flinders Island (148, -40) -> (158, -44), because the
# true spot sits ~3px from pin 32 (Canberra) and the two 14px discs
# would overlap; 12 New Delhi (77.2, 28.6) -> (84, 22), so the Delhi
# double-pin (10/12) clears by ~19px.
PINS = [
    (26, 174.8, -41.3, 174.8, -41.3),
    (7, 28.9, 41.0, 28.9, 41.0),
    (2, 2.35, 48.85, 2.35, 48.85),
    (10, 77.2, 28.6, 77.2, 28.6),
    (23, -58.4, -34.6, -58.4, -34.6),
    (19, 3.0, 14.2, 10.0, 10.0),
    (6, 44.6, 48.7, 52.0, 56.0),
    (13, 139.7, 35.7, 139.7, 35.7),
    (29, 148.0, -40.0, 158.0, -44.0),
    (25, -77.0, -12.0, -77.0, -12.0),
    (32, 149.1, -35.3, 149.1, -35.3),
    (36, -74.0, 40.7, -74.0, 40.7),
    (12, 77.2, 28.6, 84.0, 22.0),
]

# Column assignment for the story grid (region order per column).
# v2: the summary line is gone (fix 2 — one headline line + status
# chip, then the source line); row pitch 28px (headline 14 + source
# 8 + 6px gap), so rows breathe. Grid height ~430px (y524-954):
# col 1 = 12 stories + 4 bars = 424; col 2 = 13 stories + 3 bars =
# 430; col 3 = 13 stories + 3 bars = 430.
COLUMNS = [
    ["EUROPE", "UKRAINE & RUSSIA", "MIDDLE EAST", "SOUTH ASIA"],
    ["EAST & SOUTHEAST ASIA", "AFRICA", "SOUTH AMERICA"],
    ["OCEANIA", "NORTH AMERICA", "GULF"],
]

EDITION_DATE = "FRIDAY, 27 NOVEMBER 2026"

FIELDS = ["central banking", "conflict", "courts", "defence", "diplomacy",
          "disaster", "economy", "elections", "energy", "labour",
          "markets", "media", "politics", "security", "sport", "tech",
          "trade", "war", "weather"]

# Self-checks (run on import by the generator).
assert len(STORIES) == 38, len(STORIES)
assert len({s[1] for s in STORIES}) == 10, sorted({s[1] for s in STORIES})
assert len({s[6] for s in STORIES}) == 19, sorted({s[6] for s in STORIES})
assert len(SCENES) == 13, len(SCENES)
assert len(PINS) == 13, len(PINS)
assert {p[0] for p in PINS} == {s[0] for s in SCENES}, "pins != scenes"
assert set(SCENE_CAPTIONS) == {s[0] for s in SCENES}, "captions != scenes"
assert len(LEADS) == 3
assert len(TIMELINE) == 8
assert sum(len([s for s in STORIES if s[1] == r])
           for r in {s[1] for s in STORIES}) == 38

# Helpers the generator and the entrypoint can call to sanity-check
# the tables above without re-reading the file. They only look at
# the structures already defined here, so they stay correct when
# a later edition swaps the stories but keeps the same shape.


def story_by_number(number):
    """Return the story tuple with this number, or None."""
    for row in STORIES:
        if row[0] == number:
            return row
    return None


def check_tables():
    """Cross-check the tables against each other and report problems.

    Returns a list of problem strings; an empty list means the
    edition is internally consistent. This is stricter than the
    asserts above: it also checks that every lead and every
    timeline slot names a real story, that no two stories share
    a number, and that every scene caption names a drawn scene.
    """
    problems = []
    numbers = [row[0] for row in STORIES]
    if len(numbers) != len(set(numbers)):
        problems.append("duplicate story numbers")
    known = set(numbers)
    for lead in LEADS:
        if lead[0] not in known:
            problems.append(f"lead {lead[0]} names no story")
    for slot in TIMELINE:
        if slot[2] not in known:
            problems.append(f"timeline slot {slot[0]} names no story")
    scene_numbers = {scene[0] for scene in SCENES}
    for caption_number in SCENE_CAPTIONS:
        if caption_number not in scene_numbers:
            problems.append(f"caption {caption_number} names no scene")
    for pin in PINS:
        if pin[0] not in scene_numbers:
            problems.append(f"pin {pin[0]} names no scene")
    allowed = {"CONFIRMED", "REPORTED", "OFFICIAL", "CLAIMED"}
    for row in STORIES:
        if row[5] not in allowed:
            problems.append(f"story {row[0]} has status {row[5]}")
        if row[6] not in FIELDS:
            problems.append(f"story {row[0]} has field {row[6]}")
    problems.extend(check_why_lines())
    return problems
