#!/usr/bin/env python3
"""AstroDevAish Rahu Mahadasha — Genuine Shastric 18-Year Rahu Mahadasha & 9-Antardasha Engine.

Grounded in Brihat Parashara Hora Shastra (BPHS Ch. 34, 47, 55 — Rahu Dasha Phala Adhyaya),
Phaladeepika (Ch. 19–20), Uttara Kalamrita (Ch. 6 — Shadow Planet Agency), Saravali,
Jataka Parijata, and Swiss Ephemeris (Lahiri Chitrapaksha) precision.

Computes:
  1. Exact 18-Year Rahu Mahadasha lifecycle (Active / Upcoming / Completed / Birth-Balance),
     elapsed & remaining duration, and 3-Phase Progression (Years 0-6, 6-12, 12-18).
  2. Complete 9-Antardasha (Bhukti) Roadmap (Rahu, Jupiter, Saturn, Mercury, Ketu, Venus,
     Sun, Moon, Mars) with exact dates, 6/8 (Shadashtaka) & 2/12 (Dwirdwadasha) angular
     audits, Antardasha-lord Shadbala/functional nature, and Rahu-Mars Dasha-Chhidra warning.
  3. Classical BPHS Ch. 47 Shadow-Planet Agency Audit:
     Conjoined planets (orb-aware), Aspecting planets (Parashari Drishti), Sign Dispositor
     (Rashipati), Nakshatra Dispositor (Nakshatrapati), and D9/D10 dignity.
  4. Transparent 100-Point Auditable Rahu Mahadasha Favorability Score across 6 Shastric pillars
     (House & BPHS Ch. 34 Yogakaraka Check, Dispositor Strength, Conjunctions/Aspects,
      D9/D10 Alignment, Nakshatra/337 SAV Support, Natal Dosha/Mental Stability).
  5. Zero-Sugarcoating Life-Domain Impact Matrix (Career, Wealth/Speculation Trap,
     Mind/Illusion, Relationships, Health, Foreign/Relocation).
  6. Rahu Return (~18.6y) & Nodal Reversal (~9.3y) + Current Gochara Cross-Check.
  7. Authentic BPHS Sattvika Upayas, strict Gomed (Hessonite) Safety Verdict, Behavioral
     Guardrails, Optional Vedic Numerology Number-4 Cross-Check, and Simple Common-Man
     Hindi Summary (aam_bhasha_saransh_hi).

Usage:
  python3 rahu_mahadasha.py --name "Devendra" --dob 1995-12-15 --tob 14:55 --lat 26.8467 --lon 80.9462 --place "Lucknow"
  python3 rahu_mahadasha.py --input person.json --at 2026-12-28
"""
import argparse
import json
from datetime import datetime

import jyotish

try:
    import numerology
    HAS_NUMEROLOGY = True
except Exception:
    numerology = None
    HAS_NUMEROLOGY = False

SIGNS = jyotish.SIGNS
SIGNS_HI = jyotish.SIGNS_HI
SIGNLORD = jyotish.SIGNLORD

PLANET_HI = {
    "Sun": "सूर्य", "Moon": "चंद्र", "Mars": "मंगल", "Mercury": "बुध",
    "Jupiter": "गुरु (बृहस्पति)", "Venus": "शुक्र", "Saturn": "शनि",
    "Rahu": "राहु", "Ketu": "केतु",
}

NATURAL_BENEFICS = {"Jupiter", "Venus", "Mercury", "Moon"}
NATURAL_MALEFICS = {"Saturn", "Mars", "Sun", "Rahu", "Ketu"}
RAHU_FRIENDS = {"Venus", "Saturn", "Mercury"}
RAHU_NEUTRALS = {"Jupiter"}
RAHU_ENEMIES = {"Sun", "Moon", "Mars"}

# Classical BPHS / Phaladeepika Rahu sign dignities (transparently noting traditional schools)
RAHU_EXALTED_SIGNS = {"Taurus", "Gemini"}
RAHU_OWN_STRONG_SIGNS = {"Aquarius", "Virgo"}
RAHU_FRIENDLY_SIGNS = {"Libra", "Capricorn"}
RAHU_DEBILITATED_SIGNS = {"Scorpio", "Sagittarius"}
RAHU_ENEMY_SIGNS = {"Cancer", "Leo", "Aries"}

# Classical BPHS Ch. 47 / Phaladeepika 12-house baseline for Rahu Mahadasha
RAHU_HOUSE_PROFILES = {
    1: {
        "category": "Kendra (Lagna — Identity & Mind)",
        "base_score": 13.0,
        "theme_en": "Intense self-reinvention, unconventional image, magnetic ambition, but risk of overthinking, identity confusion, or ego-driven impulsiveness.",
        "theme_hi": "व्यक्तित्व में बड़ा बदलाव, अलग पहचान बनाने की भूख और महत्वाकांक्षा — लेकिन अधिक सोचना, भ्रम और जल्दबाज़ी में गलत निर्णय का खतरा।",
    },
    2: {
        "category": "Maraka / Dhana (Wealth, Speech & Family)",
        "base_score": 11.5,
        "theme_en": "Sudden money inflows and unconventional earnings, but sharp/blunt speech, family misunderstandings, and volatile savings if dispositor is weak.",
        "theme_hi": "अचानक धन लाभ और अलग स्रोतों से कमाई — पर कड़वी या जल्दबाज़ी की वाणी से परिवार में तनाव और बचत में उतार-चढ़ाव संभव।",
    },
    3: {
        "category": "Upachaya (Courage, Media, Skills & Initiative — Classical Stronghold)",
        "base_score": 21.5,
        "theme_en": "One of the strongest classical houses for Rahu: fearless initiative, rapid skill/media/tech growth, bold career leaps, and victory over rivals.",
        "theme_hi": "राहु के सर्वश्रेष्ठ भावों में से एक: साहस, मीडिया/टेक/कम्युनिकेशन में तेज़ तरक्की, जोखिम लेने की क्षमता और विरोधियों पर बढ़त।",
    },
    4: {
        "category": "Kendra (Home, Peace, Mother & Property)",
        "base_score": 12.0,
        "theme_en": "Relocation, foreign/distant residence, or big property/vehicle ambition, but inner restlessness and domestic peace friction.",
        "theme_hi": "घर बदलना, दूर शहर/विदेश में बसना और गाड़ी-मकान की बड़ी चाह — लेकिन मन की शांति में कमी और घरेलू तनाव संभव।",
    },
    5: {
        "category": "Trikona (Intellect, Speculation, Romance & Children)",
        "base_score": 13.5,
        "theme_en": "Brilliant out-of-the-box intellect and creative/tech breakthroughs, but high risk in speculation/F&O/gambling and intense emotional attachments.",
        "theme_hi": "लीक से हटकर तेज़ दिमाग और क्रिएटिव/टेक सफलता — लेकिन शेयर/सट्टा/शॉर्टकट निवेश और प्रेम संबंधों में भ्रम व नुकसान का बड़ा जोखिम।",
    },
    6: {
        "category": "Upachaya (Competition, Service & Enemy-Conquest — Classical Stronghold)",
        "base_score": 22.0,
        "theme_en": "Top classical Upachaya placement: defeats competitors, excels in corporate/legal/tech problem-solving, clears obstacles, though watch stress/undiagnosed health issues.",
        "theme_hi": "राहु का अत्यंत मजबूत उपचय स्थान: प्रतिस्पर्धा, नौकरी, कानून व विरोधियों पर जीत और मुश्किल समस्याएँ सुलझाने की ताकत — बस तनाव और छिपे रोगों से सावधान रहें।",
    },
    7: {
        "category": "Kendra / Maraka (Marriage, Partnerships & Public Dealing)",
        "base_score": 11.5,
        "theme_en": "Strong public/business/foreign reach and unconventional partnerships, but high risk of marital misunderstandings, trust tests, or lopsided business partnerships.",
        "theme_hi": "पब्लिक डीलिंग, व्यापार और विदेश से जुड़ाव बढ़ता है — लेकिन विवाह व बिज़नेस पार्टनरशिप में गलतफहमी, भरोसे की परीक्षा और अहंकार का जोखिम रहता है।",
    },
    8: {
        "category": "Dusthana (Sudden Events, Research, Occult & Hidden Risks)",
        "base_score": 8.0,
        "theme_en": "Deep research, occult, cybersecurity, or sudden inheritance/insurance gains, but abrupt upheavals, anxiety, hidden enemies, and chronic/undiagnosed health stress.",
        "theme_hi": "गहरे रिसर्च, डेटा/गुप्त विद्या या अचानक लाभ का योग — लेकिन अचानक उतार-चढ़ाव, मानसिक बेचैनी, गुप्त विरोध और छिपी सेहत/कर्ज की समस्या का बड़ा खतरा।",
    },
    9: {
        "category": "Trikona (Fortune, Higher Learning, Father & Long Travel)",
        "base_score": 15.0,
        "theme_en": "Foreign travel, higher/unconventional learning, and breaking outdated dogmas, but ideological friction with father/mentors and uneven luck unless dispositor is strong.",
        "theme_hi": "विदेश यात्रा, उच्च/आधुनिक शिक्षा और नई सोच से विस्तार — लेकिन पिता/वरिष्ठों से मतभेद और भाग्य में उतार-चढ़ाव (राशि स्वामी मजबूत हो तो शुभ)।",
    },
    10: {
        "category": "Kendra + Upachaya (Career, Status & Power — Strong Material Rise)",
        "base_score": 21.0,
        "theme_en": "Massive career ambition, sudden elevation, tech/media/politics/corporate spotlight, though office politics and reputation scrutiny require clean ethics.",
        "theme_hi": "करियर, पद और नाम कमाने की जबरदस्त भूख व अचानक उछाल — लेकिन ऑफिस पॉलिटिक्स और बदनामी से बचने के लिए कामकाज बिल्कुल साफ-सुथरा रखें।",
    },
    11: {
        "category": "Upachaya (Gains, Networks & Material Fulfillment — Peak Wealth House)",
        "base_score": 23.0,
        "theme_en": "Premier classical house for material gains in Rahu MD: large income expansion, powerful/unconventional networks, foreign/digital monetization, fulfilled ambitions.",
        "theme_hi": "राहु महादशा में धन व लाभ का सर्वश्रेष्ठ स्थान: आय में बड़ी वृद्धि, बड़े/अनोखे नेटवर्क, डिजिटल/विदेशी कमाई और अधूरी इच्छाओं की पूर्ति।",
    },
    12: {
        "category": "Dusthana (Foreign Lands, Expenses, Sleep & Moksha/Isolation)",
        "base_score": 10.5,
        "theme_en": "Strong trigger for foreign settlement, MNC/remote work, or spiritual detachment, but high runaway expenses, insomnia, isolation, and hidden losses locally.",
        "theme_hi": "विदेश बसने, MNC/रिमोट काम या आध्यात्मिक जुड़ाव का मजबूत योग — लेकिन अनावश्यक खर्च, नींद की कमी, अकेलापन और अनदेखे आर्थिक नुकसान का खतरा।",
    },
}

# Classical BPHS Ch. 55 Antardasha baseline themes inside Rahu Mahadasha
ANTARDASHA_BPHS_THEMES = {
    "Rahu": {
        "years": 2.7,
        "title_en": "Rahu–Rahu (Swabhukti — Shock, Ambition & Identity Reset)",
        "title_hi": "राहु–राहु (स्वभुक्ति — अचानक बदलाव, महत्वाकांक्षा और दिशा की खोज)",
        "bphs_note": "BPHS Ch. 55: Sudden shifts in mindset, location, or work; illusion vs bold initiation; watch impulsive decisions.",
        "plain_hi": "यह शुरुआती 2.7 साल का दौर अचानक बदलाव, नई महत्वाकांक्षा और पुराने ढर्रे से बाहर निकलने का होता है। जल्दबाज़ी या बिना सोचे बड़े फैसले न लें।",
        "base_tone": "volatile",
    },
    "Jupiter": {
        "years": 2.4,
        "title_en": "Rahu–Jupiter (Wisdom vs Illusion — Expansion & Mentorship)",
        "title_hi": "राहु–गुरु (विस्तार, मार्गदर्शन और विवेक की परीक्षा)",
        "bphs_note": "BPHS Ch. 55: Generally uplifting for learning, income, children, and reputation unless Guru-Chandal or 6/8 affliction is severe.",
        "plain_hi": "अच्छे सलाहकार, ज्ञान, मान-सम्मान और काम में विस्तार का समय — बशर्ते गुरु पीड़ित न हो। गलत सलाह या अति-आत्मविश्वास से बचें।",
        "base_tone": "supportive",
    },
    "Saturn": {
        "years": 2.85,
        "title_en": "Rahu–Saturn (Heavy Karma, Discipline & Reality Check)",
        "title_hi": "राहु–शनि (कड़ी मेहनत, धैर्य और कर्म की असली परीक्षा)",
        "bphs_note": "BPHS Ch. 55: Slows down shortcuts, tests stamina, work pressure, legal/tax compliance, and joint/chronic health; rewards steady discipline.",
        "plain_hi": "शॉर्टकट यहाँ काम नहीं करते। काम का बोझ, देरी और धैर्य की कड़ी परीक्षा होती है — जो अनुशासन और ईमानदारी से टिके रहें, वे मजबूत नींव बना लेते हैं।",
        "base_tone": "caution",
    },
    "Mercury": {
        "years": 2.55,
        "title_en": "Rahu–Mercury (Intellect, Business, Tech & Communication Surge)",
        "title_hi": "राहु–बुध (बुद्धि, टेक, व्यापार और संवाद से तरक्की)",
        "bphs_note": "BPHS Ch. 55: Strong for skill acquisition, software/analytics, trade, contracts, and networking; avoid over-clever shortcuts or paperwork errors.",
        "plain_hi": "पढ़ाई, टेक, बिजनेस, नेटवर्किंग और कमाई बढ़ाने के लिए बेहतरीन दौर। कागजी कार्रवाई और पैसों के लेन-देन में साफ-सुथरे रहें।",
        "base_tone": "supportive",
    },
    "Ketu": {
        "years": 1.05,
        "title_en": "Rahu–Ketu (Nodal Axis Pivot — Detachment, Cutoffs & Spiritual Reset)",
        "title_hi": "राहु–केतु (अचानक मोड़, मोहभंग और दिशा बदलने का नाजुक दौर)",
        "bphs_note": "BPHS Ch. 55: Sharp 12.6-month pivot — sudden job/relationship cutoffs, confusion, health/accident caution, and inner spiritual awakening.",
        "plain_hi": "लगभग 1 साल का सबसे संवेदनशील मोड़। अचानक किसी काम या रिश्ते से मन हटना, भ्रम या बदलाव संभव — बिना बैकअप नौकरी न छोड़ें और स्वास्थ्य/वाहन में सावधानी रखें।",
        "base_tone": "high_caution",
    },
    "Venus": {
        "years": 3.0,
        "title_en": "Rahu–Venus (Peak Material Comfort, Relationships & Lifestyle)",
        "title_hi": "राहु–शुक्र (सुख-सुविधा, धन, रिश्ते और जीवनशैली का बड़ा दौर)",
        "bphs_note": "BPHS Ch. 55: Longest 3-year Bhukti; brings luxury, vehicles, relationships, creative/brand growth — but beware excess spending or temptation if Venus is afflicted.",
        "plain_hi": "राहु महादशा की सबसे लंबी (3 साल) अंतरदशा। पैसा, सुख-सुविधा, वाहन, क्रिएटिव ग्रोथ और रिश्तों के अवसर — बस फिजूलखर्ची और भटकाव से बचें।",
        "base_tone": "supportive",
    },
    "Sun": {
        "years": 0.9,
        "title_en": "Rahu–Sun (Authority Friction, Ego & Health Check)",
        "title_hi": "राहु–सूर्य (अधिकार, बॉस/पिता से तनाव और सेहत पर ध्यान)",
        "bphs_note": "BPHS Ch. 55: Natural enemy Bhukti (~10.8 months); ego clashes with bosses/authority/father, eye/heart/fever stress, and reputation tests.",
        "plain_hi": "लगभग 11 महीने का संवेदनशील समय। बॉस, सरकार या पिता से अहंकार का टकराव संभव; सिर/आँख/बीपी का ध्यान रखें और बहस से बचें।",
        "base_tone": "caution",
    },
    "Moon": {
        "years": 1.5,
        "title_en": "Rahu–Moon (Emotional Turbulence, Anxiety & Domestic Shifts)",
        "title_hi": "राहु–चंद्र (मानसिक बेचैनी, भावनात्मक उतार-चढ़ाव और घर-परिवार पर असर)",
        "bphs_note": "BPHS Ch. 55: Natural enemy Bhukti (18 months); anxiety, sleep disturbance, emotional overreaction, mother's health or home shifts.",
        "plain_hi": "1.5 साल का यह दौर मन को अशांत कर सकता है। अनावश्यक चिंता, नींद की कमी या भावनात्मक फैसले से बचें; माता की सेहत और घर की शांति का ध्यान रखें।",
        "base_tone": "high_caution",
    },
    "Mars": {
        "years": 1.05,
        "title_en": "Rahu–Mars (Dasha-Chhidra Exit — Heat, Accidents, Anger & Final Reckoning)",
        "title_hi": "राहु–मंगल (दशा-छिद्र अंतिम दौर — क्रोध, विवाद, चोट और बड़ा बदलाव)",
        "bphs_note": "BPHS Ch. 55: Final 12.6-month Dasha-Chhidra (exit phase) before Jupiter MD; high risk of anger, legal disputes, injuries, sudden exits, or asset friction.",
        "plain_hi": "राहु महादशा का अंतिम 1 साल (दशा-छिद्र) सबसे अधिक सावधानी माँगता है। गुस्सा, कोर्ट-कचहरी, चोट/वाहन दुर्घटना और जल्दबाज़ी के झगड़ों से बचें — इसके बाद गुरु महादशा का नया अध्याय शुरू होगा।",
        "base_tone": "high_caution",
    },
}


def _sign_idx(sign_name):
    return SIGNS.index(sign_name) if sign_name in SIGNS else 0


def _angular_distance(sign_a, sign_b):
    """Whole-sign house distance from sign_a to sign_b (1..12)."""
    return ((_sign_idx(sign_b) - _sign_idx(sign_a)) % 12) + 1


def _circular_orb(lon1, lon2):
    d = abs(lon1 - lon2) % 360.0
    return round(min(d, 360.0 - d), 2)


def _parashari_aspect_houses(planet_name, from_house):
    """Return list of houses aspected by planet_name from from_house (1..12)."""
    offsets = [7]
    if planet_name == "Mars":
        offsets = [4, 7, 8]
    elif planet_name == "Jupiter":
        offsets = [5, 7, 9]
    elif planet_name == "Saturn":
        offsets = [3, 7, 10]
    elif planet_name in ("Rahu", "Ketu"):
        # Classical Brihat Parashara / Phaladeepika 5th, 7th, 9th trinal aspects of nodes
        offsets = [5, 7, 9]
    return [((from_house - 1 + off - 1) % 12) + 1 for off in offsets]


def _planet_strength_summary(chart_data, planet_name):
    """Extract dignity, house, Shadbala ratio, Ishta/Kashta, combustion, and D9 for a planet."""
    p = chart_data["planets"].get(planet_name, {})
    shadbala_all = chart_data.get("shadbala_and_avasthas", {}).get("planets", {})
    sb = shadbala_all.get(planet_name, {})
    ratio = p.get("shadbala_ratio")
    if ratio is None and isinstance(sb, dict):
        ratio = sb.get("shadbala_ratio")
    ishta = p.get("ishta_phala")
    kashta = p.get("kashta_phala")
    return {
        "planet": planet_name,
        "planet_hi": PLANET_HI.get(planet_name, planet_name),
        "sign": p.get("sign"),
        "house": p.get("house"),
        "chalit_house": p.get("chalit_house"),
        "dignity": p.get("dignity") or "neutral",
        "d9_sign": p.get("d9_sign"),
        "d9_dignity": p.get("d9_dignity") or "neutral",
        "d10_sign": p.get("d10_sign"),
        "combust": bool(p.get("combust")),
        "retrograde": bool(p.get("retrograde")),
        "vargottama": bool(p.get("vargottama")),
        "shadbala_ratio": round(float(ratio), 2) if ratio is not None else None,
        "ishta_phala": round(float(ishta), 1) if ishta is not None else None,
        "kashta_phala": round(float(kashta), 1) if kashta is not None else None,
    }


def _dignity_score_delta(dignity_str):
    d = (dignity_str or "").lower()
    if "exalt" in d:
        return 4.5
    if "moola" in d or "own" in d:
        return 3.5
    if "friend" in d:
        return 1.5
    if "debil" in d:
        return -5.0
    if "enemy" in d:
        return -2.5
    return 0.0


def _rahu_sign_dignity(sign_name):
    if sign_name in RAHU_EXALTED_SIGNS:
        return "exalted_classical", "उच्च (क्लासिकल मत — वृषभ/मिथुन)", 3.5
    if sign_name in RAHU_OWN_STRONG_SIGNS:
        return "own_or_strong", "स्वराशि/अति-मजबूत (कुंभ/कन्या)", 2.5
    if sign_name in RAHU_FRIENDLY_SIGNS:
        return "friendly", "मित्र राशि (तुला/मकर)", 1.5
    if sign_name in RAHU_DEBILITATED_SIGNS:
        return "debilitated_classical", "नीच (क्लासिकल मत — वृश्चिक/धनु)", -3.5
    if sign_name in RAHU_ENEMY_SIGNS:
        return "enemy", "शत्रु राशि (कर्क/सिंह/मेष)", -2.0
    return "neutral", "सम राशि", 0.0


def _locate_rahu_mahadasha(chart_data, at_date_str):
    """Find the Rahu Mahadasha entry in chart['dasha'] and compute lifecycle status."""
    dashas = chart_data.get("dasha", [])
    rahu_mds = [m for m in dashas if m.get("lord") == "Rahu"]
    if not rahu_mds:
        return None, "not_in_120y_cycle"

    # Prefer active, else nearest upcoming, else most recent completed
    chosen = None
    status = "upcoming"
    for m in rahu_mds:
        if m["start"] <= at_date_str < m["end"]:
            chosen = m
            status = "active"
            break
    if chosen is None:
        upcoming = [m for m in rahu_mds if m["start"] > at_date_str]
        if upcoming:
            chosen = upcoming[0]
            status = "upcoming"
        else:
            chosen = rahu_mds[-1]
            status = "completed"
    return chosen, status


def _parse_date(s):
    return datetime.strptime(s[:10], "%Y-%m-%d").date()


def _years_between(d1, d2):
    return round((d2 - d1).days / 365.2425, 2)


def _rahu_return_and_nodal_cycles(dob_str, at_date_str):
    """Compute Rahu Return (~18.613y) and Nodal Reversal (~9.306y) milestone ages/years."""
    dob = _parse_date(dob_str)
    at_d = _parse_date(at_date_str)
    age_now = _years_between(dob, at_d)
    nodal_cycle = 18.613

    returns = []
    reversals = []
    for k in range(1, 6):
        ret_age = round(k * nodal_cycle, 1)
        rev_age = round((k - 0.5) * nodal_cycle, 1)
        if ret_age <= 95:
            returns.append({"cycle": k, "approx_age": ret_age, "approx_year": int(dob.year + ret_age)})
        if rev_age <= 95:
            reversals.append({"cycle": k, "approx_age": rev_age, "approx_year": int(dob.year + rev_age)})

    active_nodal_event = None
    for r in returns:
        if abs(age_now - r["approx_age"]) <= 1.0:
            active_nodal_event = f"Rahu Return Window (Cycle #{r['cycle']} near age {r['approx_age']}): major karmic reset & life-direction upgrade."
    if not active_nodal_event:
        for rv in reversals:
            if abs(age_now - rv["approx_age"]) <= 0.9:
                active_nodal_event = f"Rahu–Ketu Nodal Reversal Window (near age {rv['approx_age']}): past karma vs new ambition polarity test."

    return {
        "current_age_years": age_now,
        "rahu_returns": returns,
        "nodal_reversals": reversals,
        "active_nodal_trigger": active_nodal_event,
    }


def compute_rahu_mahadasha(person, at_date=None, include_numerology=True):
    """Run full Shastric 18-Year Rahu Mahadasha & 9-Antardasha diagnostic."""
    if at_date is None:
        at_date = datetime.now().date().isoformat()
    at_d = _parse_date(at_date)

    chart_data = jyotish.chart(person)
    dasha_now = jyotish.dasha_at(person, at_date)
    transit_data = jyotish.transit(person, datetime.strptime(at_date, "%Y-%m-%d"), 2)

    planets = chart_data["planets"]
    rahu = planets["Rahu"]
    ketu = planets["Ketu"]
    moon = planets["Moon"]
    asc_info = chart_data["ascendant"]
    lagna_sign = asc_info["sign"]
    lagna_idx = _sign_idx(lagna_sign)

    rahu_sign = rahu["sign"]
    rahu_house = int(rahu["house"])
    rahu_chalit_house = int(rahu.get("chalit_house", rahu_house))
    rahu_deg = float(rahu["deg"])
    rahu_lon = float(rahu["lon"])
    rahu_nak = rahu["nakshatra"]
    rahu_nak_lord = rahu["nakshatra_lord"]
    rahu_d9_sign = rahu.get("d9_sign")
    rahu_d10_sign = rahu.get("d10_sign")

    # 1. Rahu Mahadasha Lifecycle
    rahu_md, md_status = _locate_rahu_mahadasha(chart_data, at_date)
    lifecycle = {
        "status": md_status,
        "target_date": at_date,
        "current_active_dasha": dasha_now,
    }
    if rahu_md:
        md_start = _parse_date(rahu_md["start"])
        md_end = _parse_date(rahu_md["end"])
        total_yrs = max(0.01, _years_between(md_start, md_end))
        if md_status == "active":
            elapsed = max(0.0, _years_between(md_start, at_d))
            remaining = max(0.0, _years_between(at_d, md_end))
            pct = round(min(100.0, (elapsed / total_yrs) * 100.0), 1)
            if elapsed < 6.0:
                phase = "Phase 1 (Years 0–6): Shock, Ambition & Illusion Testing"
                phase_hi = "चरण 1 (0–6 वर्ष): अचानक बदलाव, तीव्र महत्वाकांक्षा और भ्रम की परीक्षा"
            elif elapsed < 12.0:
                phase = "Phase 2 (Years 6–12): Peak Karma, Expansion & Reality Filter"
                phase_hi = "चरण 2 (6–12 वर्ष): कर्म की पराकाष्ठा, विस्तार और असली परीक्षा"
            else:
                phase = "Phase 3 (Years 12–18): Harvest vs Reckoning & Dasha-Chhidra Preparation"
                phase_hi = "चरण 3 (12–18 वर्ष): फल-प्राप्ति बनाम हिसाब-किताब और समापन की तैयारी"
        elif md_status == "upcoming":
            elapsed = 0.0
            remaining = total_yrs
            pct = 0.0
            phase = f"Upcoming (starts in {_years_between(at_d, md_start)} years)"
            phase_hi = f"आगामी (लगभग {_years_between(at_d, md_start)} वर्ष बाद आरंभ होगी)"
        else:
            elapsed = total_yrs
            remaining = 0.0
            pct = 100.0
            phase = f"Completed ({_years_between(md_end, at_d)} years ago)"
            phase_hi = f"पूर्ण हो चुकी ({_years_between(md_end, at_d)} वर्ष पूर्व समाप्त)"

        lifecycle.update({
            "rahu_mahadasha_start": rahu_md["start"],
            "rahu_mahadasha_end": rahu_md["end"],
            "duration_years_in_life": total_yrs,
            "elapsed_years": elapsed,
            "remaining_years": remaining,
            "percent_completed": pct,
            "current_phase": phase,
            "current_phase_hi": phase_hi,
        })

    # 2. BPHS Ch. 47 Shadow-Planet Agency Audit
    dispositor = SIGNLORD[_sign_idx(rahu_sign)]
    dispositor_info = _planet_strength_summary(chart_data, dispositor)
    nak_lord_info = _planet_strength_summary(chart_data, rahu_nak_lord)

    # Conjoined planets (same sign/house as Rahu)
    conjoined = []
    special_yogas_afflictions = []
    for pname, pdata in planets.items():
        if pname in ("Rahu", "Ketu"):
            continue
        if int(pdata["house"]) == rahu_house:
            orb = _circular_orb(rahu_lon, float(pdata["lon"]))
            intensity = "tight (<8°)" if orb < 8.0 else ("moderate (8°–15°)" if orb < 15.0 else "wide (>15°)")
            conjoined.append({
                "planet": pname,
                "planet_hi": PLANET_HI.get(pname, pname),
                "orb_deg": orb,
                "intensity": intensity,
                "dignity": pdata.get("dignity") or "neutral",
            })
            if pname == "Jupiter":
                special_yogas_afflictions.append({
                    "name": "Guru–Chandal Yoga (Rahu + Jupiter)",
                    "severity": "High" if orb < 10.0 else "Moderate",
                    "note": "Unconventional wisdom & big ambition, but risk of questioning mentors, ethical shortcuts, or flawed judgment under pressure.",
                    "note_hi": "गुरु–चांडाल योग: सोच आधुनिक और महत्वाकांक्षा बड़ी होती है, पर गलत सलाह या शॉर्टकट के कारण निर्णय बिगड़ने का खतरा रहता है।",
                })
            elif pname == "Moon":
                special_yogas_afflictions.append({
                    "name": "Chandra–Grahan Dosha (Rahu + Moon)",
                    "severity": "High" if orb < 12.0 else "Moderate",
                    "note": "Heavy mental restlessness, anxiety, overthinking, emotional extremes, and sleep disruption during Rahu MD.",
                    "note_hi": "चंद्र–ग्रहण दोष: राहु महादशा में मन की अशांति, ओवरथिंकिंग, घबराहट और भावनात्मक तनाव सबसे बड़ी चुनौती बनती है।",
                })
            elif pname == "Sun":
                special_yogas_afflictions.append({
                    "name": "Surya–Grahan Dosha (Rahu + Sun)",
                    "severity": "High" if orb < 12.0 else "Moderate",
                    "note": "Authority/ego friction, father/boss tensions, and sudden ups-and-downs in recognition.",
                    "note_hi": "सूर्य–ग्रहण दोष: बॉस, सरकार या पिता से मतभेद और मान-सम्मान में अचानक उतार-चढ़ाव का जोखिम।",
                })
            elif pname == "Saturn":
                special_yogas_afflictions.append({
                    "name": "Shrapit Yoga (Rahu + Saturn)",
                    "severity": "High" if orb < 10.0 else "Moderate",
                    "note": "Heavy karmic delays, intense workload, chronic stress, and structural tests before breakthroughs.",
                    "note_hi": "शापित योग: हर बड़े काम में देरी, भारी मेहनत और मानसिक दबाव — सफलता धीरे पर टिकाऊ परिश्रम से ही मिलती है।",
                })
            elif pname == "Mars":
                special_yogas_afflictions.append({
                    "name": "Angarak Yoga (Rahu + Mars)",
                    "severity": "High" if orb < 10.0 else "Moderate",
                    "note": "Explosive drive and technical/competitive courage, but severe risk of anger, disputes, accidents, and impulsive exits.",
                    "note_hi": "अंगारक योग: ऊर्जा और साहस जबरदस्त होता है, पर गुस्सा, झगड़ा, चोट/दुर्घटना और आवेश में नुकसान का बड़ा खतरा रहता है।",
                })
            elif pname == "Venus":
                special_yogas_afflictions.append({
                    "name": "Rahu–Venus Amplification",
                    "severity": "Mixed",
                    "note": "Strong glamour, luxury, foreign/creative wealth, and magnetism — watch relationship illusion or overspending.",
                    "note_hi": "राहु–शुक्र युति: पैसा, सुख-सुविधा, क्रिएटिविटी और आकर्षण बढ़ता है — बस रिश्तों में भ्रम और फिजूलखर्ची से सावधान रहें।",
                })
            elif pname == "Mercury":
                special_yogas_afflictions.append({
                    "name": "Rahu–Mercury Amplification",
                    "severity": "Mixed",
                    "note": "Sharp unconventional intellect, tech/business/media mastery — watch nervous tension or over-clever shortcuts.",
                    "note_hi": "राहु–बुध युति: टेक, व्यापार, मीडिया और दिमाग से बड़ी कमाई — बस घबराहट और चालाकी के चक्कर में कागजी गलती से बचें।",
                })

    # Planets aspecting Rahu (Parashari Graha Drishti)
    aspecting_rahu = []
    for pname, pdata in planets.items():
        if pname in ("Rahu", "Ketu"):
            continue
        ph = int(pdata["house"])
        if rahu_house in _parashari_aspect_houses(pname, ph):
            aspecting_rahu.append({
                "planet": pname,
                "planet_hi": PLANET_HI.get(pname, pname),
                "from_house": ph,
                "nature": "benefic" if pname in NATURAL_BENEFICS else "malefic",
            })

    # Houses aspected by Rahu (5th, 7th, 9th)
    rahu_aspected_houses = _parashari_aspect_houses("Rahu", rahu_house)

    # Functional nature & BPHS Ch. 34 Yogakaraka Rahu Check
    func_info = chart_data.get("functional_nature_and_badhaka", {})
    kendra_houses = {1, 4, 7, 10}
    trikona_houses = {1, 5, 9}
    kendra_lords = {SIGNLORD[(lagna_idx + h - 1) % 12] for h in kendra_houses}
    trikona_lords = {SIGNLORD[(lagna_idx + h - 1) % 12] for h in trikona_houses}

    yogakaraka_rahu = False
    yogakaraka_reason = "Not formed"
    conj_names = {c["planet"] for c in conjoined}
    asp_names = {a["planet"] for a in aspecting_rahu}
    if rahu_house in kendra_houses and ((conj_names & trikona_lords) or (dispositor in trikona_lords)):
        yogakaraka_rahu = True
        yogakaraka_reason = f"BPHS Ch. 34.16-17: Rahu in Kendra (H{rahu_house}) linked with Trikona lord ({', '.join(sorted((conj_names | {dispositor}) & trikona_lords))})."
    elif rahu_house in trikona_houses and ((conj_names & kendra_lords) or (dispositor in kendra_lords)):
        yogakaraka_rahu = True
        yogakaraka_reason = f"BPHS Ch. 34.16-17: Rahu in Trikona (H{rahu_house}) linked with Kendra lord ({', '.join(sorted((conj_names | {dispositor}) & kendra_lords))})."

    # 3. 337 Ashtakavarga SAV support
    sav_by_house = {}
    av = chart_data.get("ashtakavarga", {})
    sav_raw = av.get("sav_by_house") or av.get("sav") or {}
    if isinstance(sav_raw, dict):
        for k, v in sav_raw.items():
            try:
                sav_by_house[int(str(k).replace("H", ""))] = int(v)
            except Exception:
                pass
    elif isinstance(sav_raw, list) and len(sav_raw) == 12:
        for idx, val in enumerate(sav_raw):
            h_num = ((idx - lagna_idx) % 12) + 1
            sav_by_house[h_num] = int(val)

    rahu_house_sav = sav_by_house.get(rahu_house, 28)

    # 4. Compute 100-Point Auditable Rahu Favorability Score (6 Pillars)
    # Pillar 1: House & Yogakaraka (25 pts)
    hp = RAHU_HOUSE_PROFILES[rahu_house]
    p1 = hp["base_score"]
    if yogakaraka_rahu:
        p1 = min(25.0, p1 + 4.0)
    if rahu.get("chalit_shifted"):
        p1 = max(4.0, p1 - 1.0)
    p1 = round(min(25.0, max(0.0, p1)), 1)

    # Pillar 2: Sign Dispositor Strength (25 pts)
    p2 = 13.0
    disp_house = int(dispositor_info["house"] or 1)
    if disp_house in (1, 4, 5, 7, 9, 10, 11):
        p2 += 4.0
    elif disp_house in (3, 2):
        p2 += 1.5
    elif disp_house in (6, 8, 12):
        p2 -= 4.5
    p2 += _dignity_score_delta(dispositor_info["dignity"])
    p2 += 0.5 * _dignity_score_delta(dispositor_info["d9_dignity"])
    if dispositor_info["combust"]:
        p2 -= 3.0
    if dispositor_info["shadbala_ratio"] is not None:
        if dispositor_info["shadbala_ratio"] >= 1.25:
            p2 += 3.0
        elif dispositor_info["shadbala_ratio"] >= 1.0:
            p2 += 1.5
        elif dispositor_info["shadbala_ratio"] < 0.85:
            p2 -= 3.0
    p2 = round(min(25.0, max(0.0, p2)), 1)

    # Pillar 3: Conjunctions & Aspects on Rahu (20 pts)
    p3 = 11.5
    if "Jupiter" in asp_names and "Jupiter" not in conj_names:
        p3 += 4.5  # Classical Jupiter aspect on Rahu is the #1 stabilizer
    if "Venus" in asp_names or "Mercury" in asp_names:
        p3 += 1.5
    for c in conjoined:
        cn = c["planet"]
        tight = c["orb_deg"] < 10.0
        if cn in ("Venus", "Mercury"):
            p3 += 2.0
        elif cn == "Jupiter":
            p3 -= 2.5 if tight else 1.0
        elif cn in ("Moon", "Sun"):
            p3 -= 4.0 if tight else 2.0
        elif cn in ("Saturn", "Mars"):
            p3 -= 3.5 if tight else 2.0
    for a in aspecting_rahu:
        if a["planet"] in ("Saturn", "Mars"):
            p3 -= 1.5
    p3 = round(min(20.0, max(0.0, p3)), 1)

    # Pillar 4: Sign Dignity, D9 Navamsha & D10 Dasamsha Alignment (15 pts)
    dig_code, dig_hi, dig_delta = _rahu_sign_dignity(rahu_sign)
    d9_code, _, d9_delta = _rahu_sign_dignity(rahu_d9_sign)
    d10_code, _, d10_delta = _rahu_sign_dignity(rahu_d10_sign)
    p4 = 8.0 + dig_delta + (0.6 * d9_delta) + (0.5 * d10_delta)
    if rahu.get("vargottama"):
        p4 += 2.0
    if rahu.get("pushkara_navamsa"):
        p4 += 1.5
    if rahu.get("rashi_sandhi"):
        p4 -= 1.5
    if rahu.get("gandanta"):
        p4 -= 2.5
    p4 = round(min(15.0, max(0.0, p4)), 1)

    # Pillar 5: Nakshatra Dispositor & 337 SAV Support (10 pts)
    p5 = 5.0
    if rahu_house_sav >= 31:
        p5 += 2.5
    elif rahu_house_sav >= 28:
        p5 += 1.0
    elif rahu_house_sav <= 24:
        p5 -= 2.5
    if nak_lord_info["house"] in (1, 3, 5, 6, 9, 10, 11):
        p5 += 1.5
    elif nak_lord_info["house"] in (8, 12):
        p5 -= 1.5
    if nak_lord_info["shadbala_ratio"] is not None and nak_lord_info["shadbala_ratio"] >= 1.1:
        p5 += 1.0
    p5 = round(min(10.0, max(0.0, p5)), 1)

    # Pillar 6: Mental Stability & Natal Dosha Modifier (5 pts)
    p6 = 3.5
    ksd = chart_data.get("kaal_sarp_dosha", {})
    ksd_present = bool(ksd.get("present"))
    if ksd_present:
        p6 -= 1.5
    moon_rahu_dist = _angular_distance(moon["sign"], rahu_sign)
    if moon_rahu_dist in (1, 6, 8, 12):
        p6 -= 1.0
    if rahu.get("gandanta"):
        p6 -= 1.0
    p6 = round(min(5.0, max(0.0, p6)), 1)

    total_score = round(p1 + p2 + p3 + p4 + p5 + p6, 1)

    if total_score >= 76:
        verdict_en = "Highly Favorable / Rajayogakaraka Rise"
        verdict_hi = "अत्यंत शुभ एवं बड़ी उन्नति देने वाली महादशा"
    elif total_score >= 62:
        verdict_en = "Favorable & Growth-Oriented (With Discipline)"
        verdict_hi = "शुभ एवं प्रगतिशील (अनुशासन से बड़ा लाभ)"
    elif total_score >= 48:
        verdict_en = "Mixed — Big Opportunities Alongside Sharp Tests"
        verdict_hi = "मिश्रित — बड़े अवसर और कड़ी परीक्षा दोनों साथ चलेंगी"
    elif total_score >= 36:
        verdict_en = "Challenging — High Vigilance & Grounding Needed"
        verdict_hi = "चुनौतीपूर्ण — भ्रम, जोखिम और जल्दबाज़ी से सख्त बचाव ज़रूरी"
    else:
        verdict_en = "Difficult & Volatile — Defensive Strategy Mandatory"
        verdict_hi = "कठिन एवं अस्थिर — बड़े जोखिम टालकर संयमित रणनीति ज़रूरी"

    # 5. Full 9-Antardasha (Bhukti) Roadmap
    antardasha_roadmap = []
    if rahu_md:
        for ad in rahu_md.get("antardashas", []):
            lord = ad["lord"]
            meta = ANTARDASHA_BPHS_THEMES.get(lord, {})
            lord_info = _planet_strength_summary(chart_data, lord)
            rel_dist = _angular_distance(rahu_sign, lord_info["sign"]) if lord_info.get("sign") else 1
            shadashtaka = rel_dist in (6, 8)
            dwirdwadasha = rel_dist in (2, 12)
            kendra_trikona_rel = rel_dist in (1, 4, 5, 7, 9, 10)

            ad_score = 55.0
            if lord in RAHU_FRIENDS:
                ad_score += 10.0
            elif lord in RAHU_ENEMIES:
                ad_score -= 10.0
            if lord == "Ketu":
                ad_score -= 12.0
            if lord == "Mars":
                ad_score -= 8.0  # Dasha-Chhidra exit friction
            if shadashtaka:
                ad_score -= 14.0
            elif dwirdwadasha:
                ad_score -= 8.0
            elif kendra_trikona_rel:
                ad_score += 8.0

            ad_score += _dignity_score_delta(lord_info["dignity"]) * 2.0
            if lord_info["combust"]:
                ad_score -= 8.0
            if lord_info["house"] in (6, 8, 12) and lord not in ("Rahu", "Saturn"):
                ad_score -= 6.0
            elif lord_info["house"] in (1, 5, 9, 10, 11):
                ad_score += 6.0
            if lord_info["shadbala_ratio"] is not None:
                if lord_info["shadbala_ratio"] >= 1.15:
                    ad_score += 6.0
                elif lord_info["shadbala_ratio"] < 0.85:
                    ad_score -= 6.0

            ad_score = round(min(95.0, max(15.0, ad_score)), 1)
            if ad_score >= 68:
                ad_verdict = "Peak Opportunity / Growth"
                ad_verdict_hi = "उन्नति व लाभ का मजबूत दौर"
            elif ad_score >= 52:
                ad_verdict = "Mixed / Steady Progress"
                ad_verdict_hi = "मिश्रित — मेहनत से संतुलित प्रगति"
            elif ad_score >= 38:
                ad_verdict = "Caution / Pressure & Testing"
                ad_verdict_hi = "सावधानी — दबाव व धैर्य की परीक्षा"
            else:
                ad_verdict = "High Risk / Defensive Mode"
                ad_verdict_hi = "उच्च सावधानी — बड़े जोखिम व जल्दबाज़ी से बचें"

            flags = []
            if shadashtaka:
                flags.append(f"Shadashtaka (6/8 axis from Rahu: {rel_dist}H) — sudden friction/changes")
            if dwirdwadasha:
                flags.append(f"Dwirdwadasha (2/12 axis from Rahu: {rel_dist}H) — expenses/disconnect")
            if lord == "Mars":
                flags.append("Dasha-Chhidra (Final Exit Bhukti before Jupiter MD) — avoid anger/litigation/impulsive exits")
            if lord == "Ketu":
                flags.append("Rahu–Ketu Nodal Axis Pivot — sudden detachment or career/life redirect")
            if lord == "Moon" and ("Moon" in conj_names or moon_rahu_dist in (1, 6, 8)):
                flags.append("Elevated mental-stress window (Rahu–Moon sensitivity)")
            if lord_info["combust"]:
                flags.append(f"{lord} is combust in D1 — delayed or muted external support")

            is_current = (ad["start"] <= at_date < ad["end"])
            antardasha_roadmap.append({
                "antardasha_lord": lord,
                "antardasha_lord_hi": PLANET_HI.get(lord, lord),
                "start": ad["start"],
                "end": ad["end"],
                "is_current": is_current,
                "score": ad_score,
                "verdict": ad_verdict,
                "verdict_hi": ad_verdict_hi,
                "distance_from_rahu_houses": rel_dist,
                "shadashtaka_6_8": shadashtaka,
                "dwirdwadasha_2_12": dwirdwadasha,
                "lord_d1_house": lord_info["house"],
                "lord_d1_dignity": lord_info["dignity"],
                "lord_shadbala_ratio": lord_info["shadbala_ratio"],
                "title_en": meta.get("title_en", f"Rahu–{lord}"),
                "title_hi": meta.get("title_hi", f"राहु–{PLANET_HI.get(lord, lord)}"),
                "bphs_note": meta.get("bphs_note", ""),
                "plain_hi": meta.get("plain_hi", ""),
                "risk_flags": flags,
            })

    best_ads = sorted(antardasha_roadmap, key=lambda x: x["score"], reverse=True)[:3]
    caution_ads = sorted(antardasha_roadmap, key=lambda x: x["score"])[:3]

    # 6. Life-Domain Impact Matrix (Zero Sugarcoating)
    d10_lagna = chart_data["ascendant"].get("vargas", {}).get("D10")
    d10_rahu_house = _angular_distance(d10_lagna, rahu_d10_sign) if d10_lagna and rahu_d10_sign else None
    speculation_risk = (rahu_house in (2, 5, 8, 12)) or any(c["planet"] in ("Moon", "Mars", "Saturn") for c in conjoined)
    anxiety_risk = (rahu_house in (1, 4, 8, 12)) or ("Moon" in conj_names) or (moon_rahu_dist in (1, 6, 8, 12)) or ksd_present
    foreign_trigger = (rahu_house in (3, 7, 9, 12)) or (disp_house in (9, 12)) or (d10_rahu_house in (9, 12))

    life_domains = {
        "career_and_ambition": {
            "rahu_d1_house": rahu_house,
            "rahu_d10_house": d10_rahu_house,
            "outlook_hi": (
                "करियर में बड़ा उछाल, टेक/डिजिटल/विदेश या लीक से हटकर काम में तेज़ नाम बनने का योग है — बस ऑफिस पॉलिटिक्स और शॉर्टकट से बचें।"
                if (rahu_house in (3, 6, 10, 11) or d10_rahu_house in (3, 6, 10, 11))
                else "करियर में बार-बार बदलाव या असंतोष महसूस हो सकता है — बिना ठोस बैकअप नौकरी न छोड़ें और स्किल-अपग्रेड पर टिके रहें।"
            ),
        },
        "wealth_and_speculation_trap": {
            "high_speculation_trap": speculation_risk,
            "outlook_hi": (
                "चेतावनी: राहु महादशा में शेयर/F&O/क्रिप्टो/जल्दी अमीर बनने वाले शॉर्टकट या बिना लिखे उधार से बड़ा आर्थिक नुकसान हो सकता है। केवल सुरक्षित और पारदर्शी निवेश करें।"
                if speculation_risk
                else "कमाई के नए और आधुनिक स्रोत खुलेंगे, फिर भी राहु काल में लालच या बिना जाँचे जोखिम भरे निवेश से बचना ही समझदारी है।"
            ),
        },
        "mind_and_illusion": {
            "elevated_anxiety_risk": anxiety_risk,
            "outlook_hi": (
                "मानसिक बेचैनी, ओवरथिंकिंग, नींद की कमी या हर बात पर शक करने की प्रवृत्ति बढ़ सकती है — रोज़ प्राणायाम, निश्चित दिनचर्या और ज़मीनी सलाहकार बेहद ज़रूरी हैं।"
                if anxiety_risk
                else "दिमाग तेज़ और महत्वाकांक्षी रहेगा — बस बड़े फैसले लेने से पहले 48 घंटे रुककर तथ्यों की जाँच करने की आदत डालें।"
            ),
        },
        "relationships_and_marriage": {
            "outlook_hi": (
                "रिश्तों या विवाह में गलतफहमी, तीसरे व्यक्ति का दखल या अचानक दूरी का खतरा है — संवाद साफ रखें और छिपाव से बचें।"
                if (rahu_house in (1, 2, 7, 8) or 7 in rahu_aspected_houses)
                else "रिश्ते सामान्य रूप से संभले रहेंगे, बस काम की व्यस्तता और अहंकार को घर के अंदर न आने दें।"
            ),
        },
        "health_and_hidden_risks": {
            "outlook_hi": (
                "तनाव, नींद की समस्या, एलर्जी, पेट या देर से पकड़ में आने वाले लक्षणों को नज़रअंदाज़ न करें — नियमित स्वास्थ्य जाँच कराते रहें।"
                if rahu_house in (1, 6, 8, 12)
                else "शारीरिक ऊर्जा ठीक रहेगी, लेकिन मानसिक थकान और अनियमित खान-पान/नींद से बचाव ज़रूरी है।"
            ),
        },
        "foreign_and_relocation": {
            "strong_foreign_trigger": foreign_trigger,
            "outlook_hi": (
                "विदेश यात्रा, दूर शहर में बसने या विदेशी क्लाइंट/MNC से कमाई का मजबूत योग बनता है।"
                if foreign_trigger
                else "स्थान परिवर्तन या दूर के लोगों/कंपनियों से कामकाजी जुड़ाव संभव है, विशेषकर राहु–शुक्र या राहु–बुध अंतरदशा में।"
            ),
        },
    }

    # 7. Nodal Cycles & Gochara Cross-Check
    nodal_cycles = _rahu_return_and_nodal_cycles(person["dob"], at_date)
    rahu_transits = transit_data.get("Rahu", [])[:4] if isinstance(transit_data, dict) else []

    # 8. Gomed (Hessonite) Safety Verdict & Authentic BPHS Sattvika Upayas
    gomed_allowed = (
        total_score >= 68
        and rahu_house in (3, 6, 10, 11)
        and not anxiety_risk
        and not any(c["planet"] in ("Sun", "Moon", "Mars", "Saturn", "Jupiter") for c in conjoined)
        and dispositor_info["dignity"] != "debilitated"
    )
    gomed_verdict = {
        "recommended": gomed_allowed,
        "verdict_en": (
            "Conditionally Permissible (Trial Only): Rahu is clean in an Upachaya house with strong dispositor — even then, test 3–7 days and remove immediately if anxiety/insomnia rises."
            if gomed_allowed
            else "STRICTLY AVOID GOMED (HESSONITE): Wearing Gomed here will amplify Rahu's illusion, anxiety, sudden volatility, or affliction rather than curing it."
        ),
        "verdict_hi": (
            "केवल अनुभवी जाँच के बाद सीमित परीक्षण संभव (यदि नींद या बेचैनी बढ़े तो तुरंत उतार दें) — वैसे सात्त्विक उपाय अधिक सुरक्षित हैं।"
            if gomed_allowed
            else "गोमेद (Gomed) बिल्कुल न पहनें: आपकी कुंडली में गोमेद पहनने से राहु का भ्रम, बेचैनी और अस्थिरता कम होने की बजाय और बढ़ सकती है।"
        ),
    }

    sattvika_upayas = {
        "primary_deity_upasana": "माँ दुर्गा (दुर्गा चालीसा / कवच) एवं भगवान शिव (रुद्राभिषेक / 'ॐ नमः शिवाय') की नियमित उपासना — राहु के भ्रम को शांत करने का सर्वश्रेष्ठ शास्त्रीय मार्ग।",
        "vedic_mantra": "ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः (संध्या समय 108 बार, शनिवार या बुधवार से प्रारंभ)",
        "practical_seva_dana": "सफाई कर्मियों का सम्मान व सहायता, पक्षियों को सात अनाज (सतनाजा) डालना, तथा शनिवार को जरूरतमंदों को भोजन/कंबल दान।",
        "behavioral_guardrails": [
            "शॉर्टकट कमाई, सट्टा/F&O/क्रिप्टो टिप्स और बिना कागजात वाले लेन-देन से 100% दूर रहें।",
            "कोई भी बड़ा करियर, निवेश या रिश्ते का फैसला आवेश में न लें — 48 घंटे का कूलिंग-ऑफ नियम अपनाएँ।",
            "नींद का समय निश्चित रखें, देर रात स्क्रीन कम करें और रोज़ 15 मिनट प्राणायाम/ध्यान करें।",
            "अहंकार, झूठ और छिपाव राहु को तुरंत बिगाड़ते हैं — पारदर्शिता ही राहु महादशा में सबसे बड़ी ढाल है।",
        ],
    }

    # 9. Optional Vedic Numerology Number-4 Cross-Check
    num_cross = None
    if include_numerology and HAS_NUMEROLOGY:
        try:
            local_sr = chart_data.get("panchanga", {}).get("local_sunrise", "06:00")
            num_data = numerology.run(
                name=person.get("name", ""),
                dob=person["dob"],
                tob=person.get("tob"),
                sunrise=local_sr,
                gender=person.get("gender", "male"),
                chart_data=chart_data,
            )
            mulank = num_data.get("birth_number", {}).get("value")
            bhagyank = num_data.get("life_path", {}).get("value")
            rahu_friendly_nums = {4, 5, 6, 7, 8}
            num_cross = {
                "mulank": mulank,
                "mulank_ruler": num_data.get("birth_number", {}).get("ruler"),
                "bhagyank": bhagyank,
                "bhagyank_ruler": num_data.get("life_path", {}).get("ruler"),
                "rahu_number_4_synergy": (
                    "Direct Rahu Number (4) Resonance" if 4 in (mulank, bhagyank)
                    else ("Friendly to Rahu (4)" if mulank in rahu_friendly_nums or bhagyank in rahu_friendly_nums
                          else "Friction with Rahu (4) — extra grounding needed")
                ),
            }
        except Exception:
            num_cross = None

    # 10. Plain Common-Man Hindi Summary (aam_bhasha_saransh_hi)
    best_ad_names = ", ".join(f"राहु–{a['antardasha_lord_hi']} ({a['start'][:4]}–{a['end'][:4]})" for a in best_ads)
    caution_ad_names = ", ".join(f"राहु–{a['antardasha_lord_hi']} ({a['start'][:4]}–{a['end'][:4]})" for a in caution_ads)
    md_window_hi = (
        f"{lifecycle.get('rahu_mahadasha_start', '')} से {lifecycle.get('rahu_mahadasha_end', '')}"
        if rahu_md else "उपलब्ध 120-वर्षीय चक्र में नहीं"
    )
    aam_bhasha_hi = (
        f"आपकी कुंडली में राहु {rahu_house}वें भाव ({rahu.get('sign_hi', rahu_sign)}) में स्थित है "
        f"और इसका राशि स्वामी {PLANET_HI.get(dispositor, dispositor)} {dispositor_info['house']}वें भाव में है। "
        f"राहु महादशा ({md_window_hi}) का कुल शास्त्रीय स्कोर {total_score}/100 है — निष्कर्ष: {verdict_hi}। "
        f"{hp['theme_hi']} "
        f"सबसे अच्छे अवसर वाले दौर: {best_ad_names}। "
        f"सबसे ज़्यादा सावधानी वाले दौर: {caution_ad_names}। "
        f"{gomed_verdict['verdict_hi']} "
        f"सीधी बात: राहु महादशा में जो व्यक्ति शॉर्टकट, लालच और जल्दबाज़ी से बचकर साफ-सुथरी मेहनत करता है, उसे राहु अचानक बड़ी ऊँचाई देता है।"
    )

    return {
        "brand": "Astro DevAish Rahu Mahadasha",
        "skill": "rahu-mahadasha",
        "shastric_basis": "BPHS Ch. 34, 47 & 55 (Rahu Dasha Phala), Phaladeepika Ch. 19–20, Uttara Kalamrita Ch. 6, Swiss Ephemeris (Lahiri)",
        "person": {
            "name": person.get("name", ""),
            "dob": person.get("dob"),
            "tob": person.get("tob"),
            "place": person.get("place", ""),
            "lagna": lagna_sign,
            "lagna_hi": asc_info.get("sign_hi", lagna_sign),
            "moon_sign": moon.get("sign"),
            "moon_nakshatra": moon.get("nakshatra"),
        },
        "rahu_mahadasha_lifecycle": lifecycle,
        "rahu_natal_audit": {
            "sign": rahu_sign,
            "sign_hi": rahu.get("sign_hi", rahu_sign),
            "degree": rahu_deg,
            "house": rahu_house,
            "chalit_house": rahu_chalit_house,
            "chalit_shifted": bool(rahu.get("chalit_shifted")),
            "house_category": hp["category"],
            "classical_sign_dignity": dig_code,
            "classical_sign_dignity_hi": dig_hi,
            "nakshatra": rahu_nak,
            "nakshatra_pada": rahu.get("pada"),
            "nakshatra_lord": rahu_nak_lord,
            "kp_sub_lord": rahu.get("kp_sub_lord"),
            "d9_sign": rahu_d9_sign,
            "d10_sign": rahu_d10_sign,
            "vargottama": bool(rahu.get("vargottama")),
            "rashi_sandhi": bool(rahu.get("rashi_sandhi")),
            "gandanta": bool(rahu.get("gandanta")),
            "rahu_house_sav_bindus": rahu_house_sav,
            "rahu_aspects_houses": rahu_aspected_houses,
            "bphs_ch34_yogakaraka_rahu": {
                "formed": yogakaraka_rahu,
                "reason": yogakaraka_reason,
            },
            "ketu_opposite_house": ketu.get("house"),
            "ketu_sign": ketu.get("sign"),
            "kaal_sarp_dosha_present": ksd_present,
        },
        "bphs_ch47_shadow_agency": {
            "dispositor_rashipati": dispositor_info,
            "nakshatra_lord": nak_lord_info,
            "conjoined_planets": conjoined,
            "aspecting_planets": aspecting_rahu,
            "special_yogas_and_afflictions": special_yogas_afflictions,
        },
        "favorability_score": {
            "total_score_out_of_100": total_score,
            "verdict_en": verdict_en,
            "verdict_hi": verdict_hi,
            "pillar_breakdown": {
                "house_and_yogakaraka_25": p1,
                "dispositor_strength_25": p2,
                "conjunctions_and_aspects_20": p3,
                "sign_d9_d10_alignment_15": p4,
                "nakshatra_and_sav_10": p5,
                "mental_stability_and_dosha_5": p6,
            },
        },
        "nine_antardasha_roadmap": antardasha_roadmap,
        "best_antardasha_windows": [
            {"lord": a["antardasha_lord"], "start": a["start"], "end": a["end"], "score": a["score"], "verdict": a["verdict"]}
            for a in best_ads
        ],
        "high_caution_antardasha_windows": [
            {"lord": a["antardasha_lord"], "start": a["start"], "end": a["end"], "score": a["score"], "verdict": a["verdict"], "flags": a["risk_flags"]}
            for a in caution_ads
        ],
        "life_domain_impact": life_domains,
        "nodal_cycles_and_gochara": {
            "nodal_cycles": nodal_cycles,
            "upcoming_rahu_transits": rahu_transits,
        },
        "gomed_gemstone_safety": gomed_verdict,
        "bphs_sattvika_upayas": sattvika_upayas,
        "vedic_numerology_cross_check": num_cross,
        "aam_bhasha_saransh_hi": aam_bhasha_hi,
    }


def cli_main():
    ap = argparse.ArgumentParser(
        description="AstroDevAish Rahu Mahadasha — Shastric 18-Year Rahu Mahadasha & 9-Antardasha Engine"
    )
    ap.add_argument("--input", default=None, help="Path to person.json")
    ap.add_argument("--name", default="", help="Full Name")
    ap.add_argument("--dob", default=None, help="Date of Birth YYYY-MM-DD")
    ap.add_argument("--tob", default="12:00", help="Time of Birth HH:MM")
    ap.add_argument("--lat", type=float, default=28.6139, help="Latitude (default 28.6139 New Delhi)")
    ap.add_argument("--lon", type=float, default=77.2090, help="Longitude (default 77.2090 New Delhi)")
    ap.add_argument("--tz", type=float, default=5.5, help="UTC offset hours (default 5.5 IST)")
    ap.add_argument("--place", default="India", help="Birth place name")
    ap.add_argument("--gender", default="male", help="male or female")
    ap.add_argument("--at", default=datetime.now().date().isoformat(), help="Target date YYYY-MM-DD")
    ap.add_argument("--no-numerology", action="store_true", help="Skip Vedic Numerology cross-check")
    ap.add_argument("--out", default=None, help="Optional output JSON path")
    a = ap.parse_args()

    if a.input:
        with open(a.input) as f:
            person = json.load(f)
    elif a.dob:
        person = {
            "name": a.name,
            "dob": a.dob,
            "tob": a.tob,
            "lat": a.lat,
            "lon": a.lon,
            "tz": a.tz,
            "place": a.place,
            "gender": a.gender,
            "birth_time_accuracy": "exact",
        }
    else:
        ap.error("Provide --input person.json or --dob YYYY-MM-DD")
        return

    res = compute_rahu_mahadasha(person, at_date=a.at, include_numerology=not a.no_numerology)
    out_str = json.dumps(res, indent=2, default=str, ensure_ascii=False)
    if a.out:
        with open(a.out, "w") as f:
            f.write(out_str)
    else:
        print(out_str)


if __name__ == "__main__":
    cli_main()
