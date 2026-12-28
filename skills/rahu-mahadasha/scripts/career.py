#!/usr/bin/env python3
"""AstroDevAish Career — Genuine Shastric Career & 12-Role Fit Engine.

Grounded in Brihat Parashara Hora Shastra (BPHS Ch. 10, 21, 24), Brihat Jataka (Ch. 10 Karmajiva),
Phaladeepika (Ch. 5), Jaimini Sutras (Amatyakaraka, Karakamsha, A10 Rajyapada), and Saravali.

Replaces simplistic "one D1 house = one team" gimmicks with a transparent 6-pillar Shastric score:
  1. D10 Dasamsha Chart (30%): D10 Lagna, D10 10th house/lord, D10 occupants & dignity
  2. BPHS Ch. 10 Livelihood Rule (20%): D1 10th lord's Navamsha (D9) dispositor + Lagna/Moon/Sun 10th axis
  3. Jaimini Career Triad (15%): Amatyakaraka (AmK), 10th from Karakamsha (D9 of AK), A10 Rajyapada
  4. 7-Varga BPHS Shadbala & Ishta/Kashta (15%): True planetary delivery strength & Dig Bala
  5. 337 Ashtakavarga SAV/BAV (10%): House-wise support vs friction (2H/6H/10H/11H/12H)
  6. Active & Upcoming 5-Year Vimshottari Dasha (10%): Role activation, job-switch & burnout caution windows

Also computes:
  - Authentic Job (Naukari) vs Business (Vyapar) vs Hybrid Verdict (D10 H6 vs H7 + D1 H6/H7/H11)
  - Burnout Traps & Bottom-3 Roles to Avoid (Zero Sugarcoating)
  - D10 Cusp / Birth-Time Sensitivity Guard
  - Optional Vedic Anka-Jyotish (Numerology) Career Cross-Check
  - Simple Common-Man Hindi Interpretation (aam_bhasha_saransh_hi)

Usage:
  python3 career.py --name "Devendra" --dob 1995-12-15 --tob 14:55 --lat 26.8467 --lon 80.9462 --place "Lucknow"
  python3 career.py --input person.json --at 2026-12-22
"""
import argparse
import json
from datetime import datetime, timedelta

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

# Classical BPHS Ch. 10 / Brihat Jataka Navamsha-dispositor-of-10th-lord livelihood signatures
BPHS_D9_10L_LIVELIHOOD = {
    "Sun": ("Authority, leadership, government/public institutions, product/executive governance, medicine/pharma",
            "नेतृत्व, प्रशासन, सरकारी/उच्च प्रबंधन, प्रोडक्ट/संगठन कमान या चिकित्सा क्षेत्र"),
    "Moon": ("Public-facing services, hospitality, customer care, wellness, food/travel, media & empathetic roles",
             "जनसंपर्क, कस्टमर केयर, हॉस्पिटैलिटी, मीडिया, स्वास्थ्य/वेलनेस या खान-पान/यात्रा क्षेत्र"),
    "Mars": ("Engineering, technical systems, machinery, defense, surgery, real estate, operations & high-energy execution",
             "इंजीनियरिंग, तकनीक, मशीनरी, ऑपरेशंस, प्रॉपर्टी, सुरक्षा या तेज़ निष्पादन वाले कार्य"),
    "Mercury": ("Software/logic, finance/accounting, content/media, data/analytics, commerce, trade & consulting",
                "सॉफ्टवेयर/लॉजिक, फाइनेंस/अकाउंटिंग, कंटेंट/लेखन, डेटा एनालिटिक्स, व्यापार व कंसल्टिंग"),
    "Jupiter": ("Strategy, advisory, finance/wealth, education/training, law, brand philosophy & senior mentoring",
                "रणनीति, सलाहकार (कंसल्टिंग), फाइनेंस, शिक्षा/ट्रेनिंग, कानून व वरिष्ठ मार्गदर्शन"),
    "Venus": ("Design, UI/UX, creative arts, brand/aesthetics, partnerships, luxury, hospitality & client relations",
              "डिज़ाइन, क्रिएटिव/कला, ब्रांडिंग, पार्टनरशिप, लग्ज़री व क्लाइंट रिलेशनशिप"),
    "Saturn": ("Core systems engineering, manufacturing, quality/compliance/law, long-term operations, research & structured execution",
               "कोर सिस्टम इंजीनियरिंग, क्वालिटी/कंप्लायंस/कानून, ऑपरेशंस, मैन्युफैक्चरिंग व अनुशासित ढाँचागत काम"),
}

# 12 Authentic Corporate & Career Roles — strictly symmetric (3 primary planets, 2 secondary planets, 3 primary houses, 2 secondary houses)
# Explicitly corrects simplistic "House 1 = Engineering / House 12 = HR" marketing gimmicks and eliminates cardinality bias.
CAREER_ROLES = [
    {
        "id": "engineering_tech",
        "name": "Engineering & Core Tech",
        "name_hi": "इंजीनियरिंग एवं कोर टेक्नोलॉजी",
        "primary_planets": ["Mars", "Saturn", "Rahu"],
        "secondary_planets": ["Mercury", "Ketu"],
        "primary_houses": [3, 6, 10],
        "secondary_houses": [8, 11],
        "shastric_basis": "Mars (technical execution), Saturn (systems/architecture), Rahu (modern/cutting-edge tech) + Mercury/Ketu (code/logic) across 3H/6H/10H & D10.",
        "common_man_hi": "सॉफ्टवेयर, कोडिंग, मशीनरी, सिस्टम बनाना और तकनीकी समस्याएँ सुलझाना।",
    },
    {
        "id": "finance_treasury",
        "name": "Finance, Banking & Wealth",
        "name_hi": "फाइनेंस, बैंकिंग एवं धन-प्रबंधन",
        "primary_planets": ["Jupiter", "Mercury", "Venus"],
        "secondary_planets": ["Saturn", "Moon"],
        "primary_houses": [2, 5, 11],
        "secondary_houses": [9, 10],
        "shastric_basis": "Dhana Bhava (2H), Investments (5H), Labha (11H) + Jupiter (wealth karaka), Mercury (accounting/numbers), Venus (treasury/capital).",
        "common_man_hi": "पैसों का हिसाब-किताब, बैंकिंग, निवेश, CA/फाइनेंस, बजट और संपत्ति प्रबंधन।",
    },
    {
        "id": "content_media",
        "name": "Content, Media & Communication",
        "name_hi": "कंटेंट, मीडिया एवं लेखन/संवाद",
        "primary_planets": ["Mercury", "Moon", "Venus"],
        "secondary_planets": ["Rahu", "Jupiter"],
        "primary_houses": [3, 2, 5],
        "secondary_houses": [10, 11],
        "shastric_basis": "Sahaja/Communication (3H), Vak/Speech (2H), Creativity (5H) + Mercury (writing/editing), Moon (audience pulse), Venus (storytelling/media).",
        "common_man_hi": "लेखन, पत्रकारिता, सोशल मीडिया कंटेंट, वीडियो/पॉडकास्ट, कॉपीराइटिंग और संवाद से जुड़ा काम।",
    },
    {
        "id": "customer_delight",
        "name": "Customer Success, Care & Hospitality",
        "name_hi": "कस्टमर केयर, सेवा एवं हॉस्पिटैलिटी",
        "primary_planets": ["Moon", "Venus", "Jupiter"],
        "secondary_planets": ["Mercury", "Sun"],
        "primary_houses": [4, 6, 7],
        "secondary_houses": [2, 10],
        "shastric_basis": "Sukha/Comfort (4H), Seva/Service (6H), Client-facing (7H) + Moon (empathy), Venus (hospitality/diplomacy), Jupiter (trust/care).",
        "common_man_hi": "ग्राहक सेवा, कस्टमर सपोर्ट, हॉस्पिटैलिटी, होटल/ट्रैवल और लोगों को संतुष्ट रखने वाला काम।",
    },
    {
        "id": "design_creative",
        "name": "Design, UI/UX & Creative Arts",
        "name_hi": "डिज़ाइन, क्रिएटिव एवं कला/UI-UX",
        "primary_planets": ["Venus", "Moon", "Mercury"],
        "secondary_planets": ["Rahu", "Mars"],
        "primary_houses": [5, 3, 1],
        "secondary_houses": [2, 10],
        "shastric_basis": "Buddhi/Creativity (5H), Skill of Hands (3H), Self-expression (1H) + Venus (aesthetics/beauty), Moon (imagination), Mercury (craft/UX).",
        "common_man_hi": "ग्राफिक/प्रोडक्ट डिज़ाइन, UI/UX, आर्किटेक्चर, फैशन, कला और सुंदर चीज़ें बनाने का काम।",
    },
    {
        "id": "quality_ops_legal",
        "name": "Quality, Operations & Legal/Compliance",
        "name_hi": "क्वालिटी, ऑपरेशंस एवं कानून/कंप्लायंस",
        "primary_planets": ["Saturn", "Mars", "Mercury"],
        "secondary_planets": ["Jupiter", "Sun"],
        "primary_houses": [6, 10, 3],
        "secondary_houses": [8, 11],
        "shastric_basis": "Shadripu/Debugging/Litigation (6H) + Karma (10H) + Saturn (discipline/law/audits), Mars (enforcement/QA), Mercury (detail inspection).",
        "common_man_hi": "काम की गुणवत्ता (QA), ऑपरेशंस संभालना, ऑडिट, कानून/कंप्लायंस और सिस्टम की गलतियाँ पकड़ना।",
    },
    {
        "id": "partnerships_sales",
        "name": "Partnerships, Sales & Business Dev",
        "name_hi": "पार्टनरशिप, सेल्स एवं बिज़नेस डेवलपमेंट",
        "primary_planets": ["Venus", "Mercury", "Sun"],
        "secondary_planets": ["Rahu", "Mars"],
        "primary_houses": [7, 3, 11],
        "secondary_houses": [2, 10],
        "shastric_basis": "Trade & Contracts (7H), Outreach/Effort (3H), Gains (11H) + Venus (rapport), Mercury (negotiation/commerce), Sun (executive closing).",
        "common_man_hi": "क्लाइंट डील, सेल्स, B2B पार्टनरशिप, बातचीत से काम निकालना और व्यापार बढ़ाना।",
    },
    {
        "id": "data_science_research",
        "name": "Data Science, AI & Deep Research",
        "name_hi": "डेटा साइंस, एआई एवं गहन शोध (R&D)",
        "primary_planets": ["Ketu", "Rahu", "Mercury"],
        "secondary_planets": ["Saturn", "Jupiter"],
        "primary_houses": [8, 5, 12],
        "secondary_houses": [10, 6],
        "shastric_basis": "Randhra/Hidden Patterns & Forensics (8H), Intelligence (5H), Deep R&D (12H) + Ketu (deep pattern insight), Rahu (AI/unconventional data), Mercury (math/stats).",
        "common_man_hi": "डेटा एनालिसिस, AI/मशीन लर्निंग, साइबर सिक्योरिटी, रिसर्च और छिपे पैटर्न ढूँढने का काम।",
    },
    {
        "id": "brand_strategy_advisory",
        "name": "Brand Strategy, Consulting & Education",
        "name_hi": "ब्रांड स्ट्रैटेजी, सलाहकार एवं शिक्षा/नेतृत्व",
        "primary_planets": ["Jupiter", "Sun", "Venus"],
        "secondary_planets": ["Mercury", "Moon"],
        "primary_houses": [9, 1, 5],
        "secondary_houses": [10, 2],
        "shastric_basis": "Dharma/Vision/Publishing (9H), Identity (1H), Wisdom (5H) + Jupiter (counsel/teaching/ethics), Sun (brand authority), Venus (brand image).",
        "common_man_hi": "कंसल्टिंग, ब्रांड विज़न, शिक्षा/ट्रेनिंग, पब्लिक स्पीकिंग और बड़े फैसलों में मार्गदर्शन देना।",
    },
    {
        "id": "product_management",
        "name": "Product, Leadership & General Management",
        "name_hi": "प्रोडक्ट मैनेजमेंट, नेतृत्व एवं प्रशासन",
        "primary_planets": ["Sun", "Mars", "Saturn"],
        "secondary_planets": ["Mercury", "Jupiter"],
        "primary_houses": [10, 1, 11],
        "secondary_houses": [9, 5],
        "shastric_basis": "Karma Bhava (10H), Lagna/Executive Will (1H), Outcomes (11H) + Sun (authority/ownership), Mars (roadmap defense/execution), Saturn (sustained responsibility).",
        "common_man_hi": "प्रोडक्ट मैनेजमेंट, टीम/प्रोजेक्ट लीड करना, प्रशासन और पूरे काम की ज़िम्मेदारी संभालना।",
    },
    {
        "id": "growth_marketing",
        "name": "Growth, Digital Marketing & Monetization",
        "name_hi": "ग्रोथ, डिजिटल मार्केटिंग एवं बिज़नेस स्केल",
        "primary_planets": ["Rahu", "Mercury", "Venus"],
        "secondary_planets": ["Mars", "Jupiter"],
        "primary_houses": [11, 3, 10],
        "secondary_houses": [7, 2],
        "shastric_basis": "Labha/Networks & Scale (11H), Campaigns/Outreach (3H), Public Reach (10H) + Rahu (mass/viral amplification), Mercury (funnels/analytics), Venus (appeal).",
        "common_man_hi": "डिजिटल मार्केटिंग, ग्रोथ हैकिंग, ब्रांड प्रचार, नेटवर्क बढ़ाना और कंपनी की कमाई (Revenue) स्केल करना।",
    },
    {
        "id": "global_people_culture",
        "name": "Global/Remote Ops, HR & Wellness",
        "name_hi": "ग्लोबल/रिमोट ऑपरेशंस, HR एवं पीपल-कल्चर",
        "primary_planets": ["Moon", "Jupiter", "Ketu"],
        "secondary_planets": ["Rahu", "Venus"],
        "primary_houses": [12, 4, 9],
        "secondary_houses": [6, 7],
        "shastric_basis": "Foreign/MNC/Behind-the-scenes (12H), Workplace Harmony (4H), Ethics (9H) + Moon/Jupiter (people empathy & culture) & Ketu/Rahu (foreign/remote ties).",
        "common_man_hi": "विदेशी/MNC या रिमोट काम, HR/टीम कल्चर संभालना, काउंसलिंग, वेलनेस या पर्दे के पीछे से संगठन चलाना।",
    },
]


def _planet_aspects_house(planet, planet_house, target_house):
    """True if planet in planet_house (1..12) casts classical Parashari Graha Drishti on target_house (1..12)."""
    if planet_house == target_house:
        return True
    dist = ((target_house - planet_house) % 12) + 1
    if dist == 7:
        return True
    if planet == "Mars" and dist in (4, 8):
        return True
    if planet == "Jupiter" and dist in (5, 9):
        return True
    if planet == "Saturn" and dist in (3, 10):
        return True
    if planet in ("Rahu", "Ketu") and dist in (5, 9):
        return True
    return False


def _dignity_weight(dig_str):
    if not dig_str:
        return 1.0
    d = str(dig_str).lower()
    if "exalted" in d:
        return 1.35
    if "moolatrikona" in d:
        return 1.25
    if "own" in d:
        return 1.20
    if "friendly" in d or "friend" in d:
        return 1.08
    if "enemy" in d:
        return 0.85
    if "debilitated" in d:
        return 0.60
    return 1.0


def _planet_delivery_power(pl, chart_data, P):
    """Combine BPHS 7-varga Shadbala ratio, Ishta/Kashta dominance, dignity, and combustion into a 0.35..1.55 multiplier."""
    if pl in ("Rahu", "Ketu"):
        # Nodes derive strength from their sign dispositor + D1 house placement
        disp = SIGNLORD[jyotish.sign(P[pl])]
        sb_d = chart_data["shadbala_and_avasthas"].get(disp, {})
        ratio = sb_d.get("shadbala_ratio", 1.0)
        return max(0.55, min(1.35, 0.85 + 0.35 * (ratio - 0.8)))

    sb = chart_data["shadbala_and_avasthas"].get(pl, {})
    ratio = sb.get("shadbala_ratio", 1.0)
    ishta = sb.get("ishta_phala_virupas", 25.0)
    kashta = sb.get("kashta_phala_virupas", 25.0)
    pinfo = chart_data["planets"][pl]
    dig_w = _dignity_weight(pinfo.get("dignity", ""))
    power = (0.55 * min(1.5, ratio) + 0.45 * dig_w)
    if ishta > kashta + 10:
        power += 0.12
    elif kashta > ishta + 20:
        power -= 0.14
    if pinfo.get("combust"):
        power -= 0.15
    if pinfo.get("vargottama"):
        power += 0.12
    return round(max(0.35, min(1.55, power)), 3)


def _compute_d10_chart(P, asc):
    """Compute complete D10 Dasamsha chart (Lagna, planets, houses, dignities, 6H vs 7H)."""
    d10_asc_sign = jyotish.d10(asc)
    d10_l1 = SIGNLORD[d10_asc_sign]
    d10_l10 = SIGNLORD[(d10_asc_sign + 9) % 12]
    d10_l6 = SIGNLORD[(d10_asc_sign + 5) % 12]
    d10_l7 = SIGNLORD[(d10_asc_sign + 6) % 12]
    d10_planets = {}
    house_occ = {h: [] for h in range(1, 13)}
    for pl, lon in P.items():
        s_idx = jyotish.d10(lon)
        h_num = (s_idx - d10_asc_sign) % 12 + 1
        dig = jyotish.dignity(pl, s_idx) if pl not in ("Rahu", "Ketu") else ""
        d10_planets[pl] = {
            "sign": SIGNS[s_idx],
            "sign_hi": SIGNS_HI[s_idx],
            "sign_idx": s_idx,
            "house": h_num,
            "dignity": dig or "neutral",
        }
        house_occ[h_num].append(pl)

    # Check D10 cusp sensitivity (each Dasamsha is 3.0° -> ~12 min of clock time; ±0.35° is ~1.5 min!)
    rem3 = asc % 3.0
    near_d10_cusp = (rem3 <= 0.35 or rem3 >= 2.65)
    rem30 = asc % 30.0
    near_d1_cusp = (rem30 <= 1.5 or rem30 >= 28.5)

    return {
        "d10_lagna_sign": SIGNS[d10_asc_sign],
        "d10_lagna_sign_hi": SIGNS_HI[d10_asc_sign],
        "d10_lagna_sign_idx": d10_asc_sign,
        "d10_lagna_lord": d10_l1,
        "d10_tenth_lord": d10_l10,
        "d10_sixth_lord": d10_l6,
        "d10_seventh_lord": d10_l7,
        "d10_planets": d10_planets,
        "d10_house_occupants": house_occ,
        "near_d10_cusp": near_d10_cusp,
        "near_d1_cusp": near_d1_cusp,
        "d10_cusp_margin_deg": round(min(rem3, 3.0 - rem3), 2),
    }


def _scan_career_dasha_windows(chart_data, d10_data, at_date_str, years=5):
    """Scan active & upcoming Vimshottari Antardashas over the next `years` years for career triggers & caution periods."""
    at_dt = datetime.strptime(at_date_str, "%Y-%m-%d").date()
    end_dt = at_dt + timedelta(days=int(round(years * 365.25)))

    la = jyotish.SIGNS.index(chart_data["ascendant"]["sign"])
    l10 = SIGNLORD[(la + 9) % 12]
    l11 = SIGNLORD[(la + 10) % 12]
    l9 = SIGNLORD[(la + 8) % 12]
    l1 = SIGNLORD[la]
    l6 = SIGNLORD[(la + 5) % 12]
    l8 = SIGNLORD[(la + 7) % 12]
    l12 = SIGNLORD[(la + 11) % 12]
    amk = chart_data["jaimini_system"]["chara_karakas"]["AmK"]["planet"]
    d10_l10 = d10_data["d10_tenth_lord"]
    d10_l1 = d10_data["d10_lagna_lord"]

    windows = []
    for md in chart_data.get("dasha", []):
        md_lord = md["lord"]
        for ad in md.get("antardashas", []):
            ad_start = datetime.strptime(ad["start"], "%Y-%m-%d").date()
            ad_end = datetime.strptime(ad["end"], "%Y-%m-%d").date()
            if ad_end < at_dt or ad_start > end_dt:
                continue
            ad_lord = ad["lord"]
            pinfo = chart_data["planets"][ad_lord]
            d1_h = pinfo["house"]
            d10_h = d10_data["d10_planets"][ad_lord]["house"]
            dig = pinfo.get("dignity", "")
            sb = chart_data["shadbala_and_avasthas"].get(ad_lord, {})
            sb_ratio = sb.get("shadbala_ratio", 1.0)

            positives = []
            cautions = []
            score = 0
            if ad_lord in (l10, d10_l10, amk):
                score += 3
                positives.append(f"{ad_lord} is key career significator (10L/D10-10L/AmK)")
            if ad_lord in (l1, l9, l11, d10_l1):
                score += 2
                positives.append(f"{ad_lord} links Lagna/Bhagya/Labha")
            if d1_h in (1, 10, 11, 9) or d10_h in (1, 10, 11, 9):
                score += 2
                positives.append(f"Strong career house placement (D1 H{d1_h}, D10 H{d10_h})")
            if dig in ("exalted", "moolatrikona", "own sign"):
                score += 2
                positives.append(f"Dignified in D1 ({dig})")
            if d1_h in (6, 8, 12):
                score -= 2
                cautions.append(f"{ad_lord} sits in D1 Dusthana H{d1_h}")
            if d10_h in (6, 8, 12):
                score -= 1
                cautions.append(f"{ad_lord} sits in D10 H{d10_h} (workload/transition stress)")
            if dig == "debilitated" or pinfo.get("combust") or sb_ratio < 0.85:
                score -= 2
                cautions.append(f"Weak/combust/debilitated delivery ({dig or 'low Shadbala'})")
            if {md_lord, ad_lord} == {"Rahu", "Ketu"}:
                score -= 3
                cautions.append("Rahu–Ketu nodal axis period — abrupt job/role disruption or forced pivot risk")

            if score >= 3 and not cautions:
                tag = "Promotion / Strong Career Expansion (पदोन्नति व बड़ी तरक्की)"
            elif score >= 2:
                tag = "Good Job-Switch / Growth Window (नौकरी बदलाव व अवसर)"
            elif score <= -2:
                tag = "High-Stress / Burnout / Caution Window (सावधानी — जल्दबाज़ी में इस्तीफ़ा न दें)"
            else:
                tag = "Steady Execution / Skill-Building Phase (स्थिर मेहनत व कौशल निर्माण)"

            is_current = (ad_start <= at_dt <= ad_end)
            windows.append({
                "period": f"{md_lord} MD – {ad_lord} AD",
                "start": ad["start"],
                "end": ad["end"],
                "is_current": is_current,
                "d1_house": d1_h,
                "d10_house": d10_h,
                "verdict": tag,
                "positives": positives,
                "cautions": cautions,
            })
    return windows


def compute_career_profile(person, at_date=None, include_numerology=True):
    """
    Compute the complete AstroDevAish Shastric Career & 12-Role Fit Profile:
      D1 + D10 Dasamsha + BPHS Ch.10 (10L D9 Dispositor) + Jaimini (AmK, Karakamsha, A10) +
      7-Varga BPHS Shadbala + 337 SAV/BAV + Active & 5-Year Dasha + Job vs Business + Burnout Traps.
    """
    if at_date is None:
        at_date = datetime.now().date().isoformat()

    chart_data = jyotish.chart(person)
    _, _, P, _, asc, _, _ = jyotish.raw_chart(person)
    dasha_now = jyotish.dasha_at(person, at_date)
    d10_data = _compute_d10_chart(P, asc)

    la = jyotish.sign(asc)
    H1 = lambda pl: (jyotish.sign(P[pl]) - la) % 12 + 1
    sav_h = chart_data["ashtakavarga"]["sarvashtakavarga_houses"]

    # Core Classical Career Anchors
    l10 = SIGNLORD[(la + 9) % 12]
    l10_d9_sign = jyotish.d9(P[l10])
    l10_d9_lord = SIGNLORD[l10_d9_sign]
    l10_d10_sign = d10_data["d10_planets"][l10]["sign_idx"]
    l10_d10_house = d10_data["d10_planets"][l10]["house"]

    # Karmajiva Triad: 10th from Lagna, 10th from Moon, 10th from Sun
    moon_10_sign = (jyotish.sign(P["Moon"]) + 9) % 12
    sun_10_sign = (jyotish.sign(P["Sun"]) + 9) % 12
    moon_10_lord = SIGNLORD[moon_10_sign]
    sun_10_lord = SIGNLORD[sun_10_sign]

    d1_h10_occupants = [pl for pl in P if H1(pl) == 10]
    d1_h10_aspectors = [pl for pl in P if pl not in d1_h10_occupants and _planet_aspects_house(pl, H1(pl), 10)]

    # Jaimini Career Triad
    jaimini = chart_data["jaimini_system"]
    amk = jaimini["chara_karakas"]["AmK"]["planet"]
    ak = jaimini["chara_karakas"]["AK"]["planet"]
    karakamsha_sign = jyotish.d9(P[ak])
    k10_sign = (karakamsha_sign + 9) % 12
    k10_lord = SIGNLORD[k10_sign]
    k10_d9_occupants = [pl for pl in P if jyotish.d9(P[pl]) == k10_sign]
    a10 = jaimini["key_padas"]["A10_rajyapada"]
    a10_lord = a10["lord_of_arudha"]
    a10_occ = a10.get("occupants", [])

    # Planetary Delivery Power Map (0.35 .. 1.55)
    p_power = {pl: _planet_delivery_power(pl, chart_data, P) for pl in P}
    strongest_planets = sorted(
        [pl for pl in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")],
        key=lambda x: (p_power[x], chart_data["shadbala_and_avasthas"][x]["shadbala_ratio"]),
        reverse=True,
    )
    weakest_planets = list(reversed(strongest_planets))

    # Active Dasha Lords
    md_lord = dasha_now.get("maha")
    ad_lord = dasha_now.get("antar")

    # -----------------------------------------------------------------------
    # SCORE ALL 12 AUTHENTIC SHASTRIC ROLES (6 WEIGHTED LAYERS -> 0..100)
    # -----------------------------------------------------------------------
    # Weights: D10 (30) + BPHS 10L-D9/Karmajiva (20) + Jaimini (15) + Shadbala (15) + SAV (10) + Dasha (10) = 100
    role_results = []
    for role in CAREER_ROLES:
        prim_p = set(role["primary_planets"])
        sec_p = set(role["secondary_planets"])
        prim_h = set(role["primary_houses"])
        sec_h = set(role["secondary_houses"])
        reasons = []
        risks = []

        def p_match_w(pl):
            if pl in prim_p:
                return 1.0
            if pl in sec_p:
                return 0.55
            return 0.0

        # LAYER 1: D10 Dasamsha (max 30.0)
        d10_raw = 0.0
        d10_l10 = d10_data["d10_tenth_lord"]
        d10_l1 = d10_data["d10_lagna_lord"]
        d10_occ10 = d10_data["d10_house_occupants"][10]
        d10_occ1 = d10_data["d10_house_occupants"][1]

        # 1a. D10 10th lord & D10 Lagna lord craft match
        w_d10_l10 = p_match_w(d10_l10)
        if w_d10_l10 > 0:
            dig_m = _dignity_weight(d10_data["d10_planets"][d10_l10]["dignity"])
            d10_raw += 8.0 * w_d10_l10 * dig_m
            reasons.append(f"D10 10th lord {d10_l10} (H{d10_data['d10_planets'][d10_l10]['house']}, {d10_data['d10_planets'][d10_l10]['dignity']})")
        w_d10_l1 = p_match_w(d10_l1)
        if w_d10_l1 > 0:
            d10_raw += 4.5 * w_d10_l1 * _dignity_weight(d10_data["d10_planets"][d10_l1]["dignity"])
            reasons.append(f"D10 Lagna lord {d10_l1}")

        # 1b. D10 10th & 1st house occupants craft match
        for pl in d10_occ10:
            mw = p_match_w(pl)
            if mw > 0:
                d10_raw += 7.5 * mw * _dignity_weight(d10_data["d10_planets"][pl]["dignity"])
                reasons.append(f"{pl} occupies D10 10th house")
        for pl in d10_occ1:
            mw = p_match_w(pl)
            if mw > 0:
                d10_raw += 4.0 * mw * _dignity_weight(d10_data["d10_planets"][pl]["dignity"])
                reasons.append(f"{pl} occupies D10 Lagna")

        # 1c. D10 arena house occupancy by role's craft planets & D10 10L placement
        if d10_data["d10_planets"][d10_l10]["house"] in prim_h:
            d10_raw += 4.0
        if l10_d10_house in prim_h:
            d10_raw += 4.0
            reasons.append(f"D1 10th lord {l10} sits in D10 H{l10_d10_house}")
        for pl in role["primary_planets"]:
            dh = d10_data["d10_planets"][pl]["house"]
            if dh in prim_h or dh in (1, 10):
                d10_raw += 2.5 * _dignity_weight(d10_data["d10_planets"][pl]["dignity"])
            if d10_data["d10_planets"][pl]["dignity"] == "debilitated":
                d10_raw -= 2.5
                risks.append(f"Primary craft planet {pl} debilitated in D10")
        d10_score = round(max(0.0, min(30.0, d10_raw)), 1)

        # LAYER 2: BPHS Ch. 10 Livelihood (10L D9 Dispositor) + D1 10th Axis (max 20.0)
        bphs_raw = 0.0
        if p_match_w(l10_d9_lord) > 0:
            bphs_raw += 7.5 * p_match_w(l10_d9_lord) * p_power[l10_d9_lord]
            reasons.append(f"BPHS 10L Navamsha dispositor = {l10_d9_lord} ({SIGNS[l10_d9_sign]})")
        if p_match_w(l10) > 0:
            bphs_raw += 5.5 * p_match_w(l10) * p_power[l10]
            reasons.append(f"D1 10th lord = {l10} (H{H1(l10)})")
        if H1(l10) in prim_h:
            bphs_raw += 3.5
            reasons.append(f"D1 10th lord sits in role arena H{H1(l10)}")
        elif H1(l10) in sec_h:
            bphs_raw += 1.5
        for pl in d1_h10_occupants:
            mw = p_match_w(pl)
            if mw > 0:
                bphs_raw += 5.0 * mw * p_power[pl]
                reasons.append(f"{pl} occupies D1 10th house")
        for pl in d1_h10_aspectors:
            mw = p_match_w(pl)
            if mw > 0:
                bphs_raw += 2.0 * mw * p_power[pl]
        # Moon-10th & Sun-10th lords (classical Karmajiva triad)
        for ref_lbl, rl in (("Moon-10L", moon_10_lord), ("Sun-10L", sun_10_lord)):
            if rl in prim_p:
                bphs_raw += 2.0
        bphs_score = round(max(0.0, min(20.0, bphs_raw)), 1)

        # LAYER 3: Jaimini Career Triad — AmK, Karakamsha-10th, A10 Rajyapada (max 15.0)
        jai_raw = 0.0
        if p_match_w(amk) > 0:
            jai_raw += 7.5 * p_match_w(amk) * p_power[amk]
            reasons.append(f"Jaimini Amatyakaraka (AmK) = {amk}")
        if H1(amk) in prim_h or d10_data["d10_planets"][amk]["house"] in prim_h:
            jai_raw += 2.5
        if p_match_w(k10_lord) > 0:
            jai_raw += 3.5 * p_match_w(k10_lord)
            reasons.append(f"10th from Karakamsha ruled by {k10_lord}")
        for pl in k10_d9_occupants:
            if p_match_w(pl) > 0:
                jai_raw += 3.0 * p_match_w(pl)
                reasons.append(f"{pl} in 10th from Karakamsha (D9)")
        if p_match_w(a10_lord) > 0:
            jai_raw += 2.5 * p_match_w(a10_lord)
        for pl in a10_occ:
            if p_match_w(pl) > 0:
                jai_raw += 2.0 * p_match_w(pl)
        jaimini_score = round(max(0.0, min(15.0, jai_raw)), 1)

        # LAYER 4: Authentic 7-Varga BPHS Shadbala + Ishta/Kashta + Dig Bala (max 15.0)
        prim_powers = [p_power[pl] for pl in role["primary_planets"]]
        sec_powers = [p_power[pl] for pl in role["secondary_planets"]]
        avg_prim = sum(prim_powers) / len(prim_powers)
        avg_sec = sum(sec_powers) / len(sec_powers) if sec_powers else 1.0
        # Map weighted power (~0.5..1.45) to 0..15 cleanly
        combined_pwr = 0.72 * avg_prim + 0.28 * avg_sec
        shadbala_raw = (combined_pwr - 0.45) * 14.5
        # Dig Bala bonus for key craft planets
        for pl in role["primary_planets"]:
            if pl in chart_data["shadbala_and_avasthas"]:
                sb_p = chart_data["shadbala_and_avasthas"][pl]
                if sb_p.get("dig_bala", 0) >= 45.0:
                    shadbala_raw += 1.2
                if chart_data["planets"][pl].get("dignity") == "debilitated":
                    risks.append(f"Key role planet {pl} debilitated in D1 (extra effort/burnout risk)")
                elif chart_data["planets"][pl].get("combust"):
                    risks.append(f"Key role planet {pl} combust in D1 (delayed recognition)")
                elif not sb_p.get("meets_bphs_threshold", True):
                    risks.append(f"Key role planet {pl} below BPHS Shadbala threshold ({sb_p.get('shadbala_ratio')}x)")
        shadbala_score = round(max(0.0, min(15.0, shadbala_raw)), 1)

        # LAYER 5: 337 Ashtakavarga SAV Arena Strength (max 10.0)
        arena_savs = [sav_h[h] for h in role["primary_houses"]]
        avg_sav = sum(arena_savs) / len(arena_savs)
        # Normal SAV ~28; range 20..36 -> map linearly to 1..10
        sav_score = round(max(0.5, min(10.0, (avg_sav - 19.0) * (9.5 / 16.0))), 1)
        if avg_sav >= 30.5:
            reasons.append(f"High Ashtakavarga support in arena houses (avg {avg_sav:.1f} SAV)")
        elif avg_sav <= 24.5:
            risks.append(f"Low Ashtakavarga support in arena houses (avg {avg_sav:.1f} SAV — higher friction)")

        # LAYER 6: Active Vimshottari Mahadasha & Antardasha Alignment (max 10.0)
        dasha_raw = 2.0  # neutral baseline
        if md_lord:
            mw = p_match_w(md_lord)
            if mw > 0:
                dasha_raw += 4.5 * mw
                reasons.append(f"Active {md_lord} Mahadasha directly energizes this domain")
            if H1(md_lord) in prim_h or d10_data["d10_planets"][md_lord]["house"] in prim_h:
                dasha_raw += 1.5
        if ad_lord:
            mw = p_match_w(ad_lord)
            if mw > 0:
                dasha_raw += 3.0 * mw
                reasons.append(f"Current {ad_lord} Antardasha favors this track")
            if H1(ad_lord) in prim_h or d10_data["d10_planets"][ad_lord]["house"] in prim_h:
                dasha_raw += 1.0
        dasha_score = round(max(0.0, min(10.0, dasha_raw)), 1)

        total_score = round(d10_score + bphs_score + jaimini_score + shadbala_score + sav_score + dasha_score, 1)

        role_results.append({
            "rank": 0,
            "id": role["id"],
            "role": role["name"],
            "role_hi": role["name_hi"],
            "total_score_100": total_score,
            "fit_tier": (
                "Prime Natural Fit (सर्वश्रेष्ठ मेल)" if total_score >= 62.0
                else "Strong Fit (मज़बूत विकल्प)" if total_score >= 50.0
                else "Moderate / Workable (मध्यम — प्रयास से संभव)" if total_score >= 38.0
                else "Low Fit / Burnout Trap (कमज़ोर मेल — थकान/असंतोष का जोखिम)"
            ),
            "score_breakdown": {
                "d10_dasamsha_30": d10_score,
                "bphs_10l_d9_karmajiva_20": bphs_score,
                "jaimini_amk_karakamsha_15": jaimini_score,
                "shadbala_delivery_15": shadbala_score,
                "ashtakavarga_sav_10": sav_score,
                "active_dasha_10": dasha_score,
            },
            "supporting_factors": reasons[:5],
            "risk_and_burnout_flags": risks[:4],
            "shastric_basis": role["shastric_basis"],
            "common_man_hi": role["common_man_hi"],
        })

    role_results.sort(key=lambda x: (-x["total_score_100"], -x["score_breakdown"]["d10_dasamsha_30"]))
    for idx, rr in enumerate(role_results, 1):
        rr["rank"] = idx

    # -----------------------------------------------------------------------
    # JOB (NAUKARI) vs BUSINESS (VYAPAR) vs HYBRID VERDICT (Classical D10 H6 vs H7)
    # -----------------------------------------------------------------------
    d10_h6_occ = d10_data["d10_house_occupants"][6]
    d10_h7_occ = d10_data["d10_house_occupants"][7]
    d10_l6 = d10_data["d10_sixth_lord"]
    d10_l7 = d10_data["d10_seventh_lord"]
    l6 = SIGNLORD[(la + 5) % 12]
    l7 = SIGNLORD[(la + 6) % 12]
    l11 = SIGNLORD[(la + 10) % 12]

    job_pts = 0.0
    biz_pts = 0.0
    job_reasons = []
    biz_reasons = []

    # D10 H6 = Service/Naukari, D10 H7 = Independent Business/Consulting
    if d10_h6_occ:
        job_pts += 2.0 * len(d10_h6_occ)
        job_reasons.append(f"D10 6th house (Seva/Naukari) occupied by {', '.join(d10_h6_occ)}")
    if d10_h7_occ:
        biz_pts += 2.0 * len(d10_h7_occ)
        biz_reasons.append(f"D10 7th house (Vyapar/Independence) occupied by {', '.join(d10_h7_occ)}")

    if d10_data["d10_planets"][l10]["house"] == 6:
        job_pts += 2.5
        job_reasons.append(f"D1 10th lord {l10} sits in D10 6th house (structured salaried career)")
    elif d10_data["d10_planets"][l10]["house"] in (7, 1, 11):
        biz_pts += 2.0
        biz_reasons.append(f"D1 10th lord {l10} in D10 H{d10_data['d10_planets'][l10]['house']} favors autonomy/scale")

    if p_power[l6] > p_power[l7] + 0.12:
        job_pts += 2.0
        job_reasons.append(f"D1 6th lord {l6} stronger than 7th lord {l7} ({p_power[l6]} vs {p_power[l7]})")
    elif p_power[l7] > p_power[l6] + 0.12:
        biz_pts += 2.0
        biz_reasons.append(f"D1 7th lord {l7} stronger than 6th lord {l6} ({p_power[l7]} vs {p_power[l6]})")

    if sav_h[6] > sav_h[7] + 2:
        job_pts += 1.8
        job_reasons.append(f"D1 6th house SAV ({sav_h[6]}) exceeds 7th house SAV ({sav_h[7]})")
    elif sav_h[7] > sav_h[6] + 2:
        biz_pts += 1.8
        biz_reasons.append(f"D1 7th house SAV ({sav_h[7]}) exceeds 6th house SAV ({sav_h[6]})")

    if sav_h[11] >= 30 and p_power["Mercury"] >= 0.95:
        biz_pts += 1.8
        biz_reasons.append(f"Strong 11th house SAV ({sav_h[11]}) + capable Mercury support commercial risk")
    if p_power["Saturn"] >= 1.05:
        job_pts += 1.5
        job_reasons.append("Strong Saturn favors steady institutional growth / long-term climb")
    if H1(l7) in (6, 8, 12) or chart_data["planets"][l7].get("dignity") == "debilitated":
        job_pts += 1.5
        biz_pts -= 1.0
        job_reasons.append(f"7th lord {l7} stressed in D1 H{H1(l7)} — risky for untested partnerships; salaried/solo safer")

    diff_jb = round(job_pts - biz_pts, 2)
    if diff_jb >= 2.0:
        jb_verdict = "Salaried Job / Institutional Career Primary (नौकरी / कॉर्पोरेट करियर सर्वश्रेष्ठ)"
        jb_hi = "आपकी कुंडली (खासकर D10 का छठा भाव व षष्ठेश) स्थिर नौकरी, कॉर्पोरेट या सरकारी/संस्थागत करियर में ज्यादा मजबूत है। बिना बड़े बैकअप के साझेदारी वाले बिज़नेस में जोखिम न लें।"
    elif diff_jb <= -2.0:
        jb_verdict = "Business / Independent Consulting / Startup Primary (स्वयं का व्यवसाय / कंसल्टिंग सर्वश्रेष्ठ)"
        jb_hi = "आपकी कुंडली (D10 का सप्तम भाव, 11वाँ लाभ भाव व व्यापार कारक) स्वतंत्र काम, कंसल्टिंग या खुद के बिज़नेस में बड़ी ग्रोथ दिखाती है — नौकरी को केवल सीखने की सीढ़ी मानें।"
    else:
        jb_verdict = "Hybrid Path — Strong Job + Side Business / Consulting (नौकरी के साथ साइड बिज़नेस / स्वतंत्र कंसल्टिंग)"
        jb_hi = "आपकी कुंडली में नौकरी और स्वतंत्र काम दोनों का संतुलन है — शुरुआत स्थिर नौकरी से करके अनुभव के साथ कंसल्टिंग, लीडरशिप या अपना वेंचर खड़ा करना सबसे सुरक्षित व लाभदायक रहेगा।"

    # -----------------------------------------------------------------------
    # 5-YEAR CAREER TIMING WINDOWS & BIRTH-TIME SENSITIVITY GUARD
    # -----------------------------------------------------------------------
    dasha_windows = _scan_career_dasha_windows(chart_data, d10_data, at_date, years=5)

    bt_warnings = []
    if person.get("birth_time_accuracy", "exact") != "exact":
        bt_warnings.append("Birth time marked non-exact: D10 Dasamsha changes every ~12 minutes — treat house-level scores as approximate.")
    if d10_data["near_d10_cusp"]:
        bt_warnings.append(f"CRITICAL D10 CUSP SENSITIVITY: Ascendant is within {d10_data['d10_cusp_margin_deg']}° of a 3° Dasamsha boundary (~1.5–2 minutes clock time). Even a 3-minute birth-time error shifts your entire D10 chart!")
    if d10_data["near_d1_cusp"]:
        bt_warnings.append("D1 Lagna sits within 1.5° of a sign boundary (Rashi Sandhi) — confirm birth time with hospital record.")

    # Optional Vedic Numerology Career Cross-Check
    num_cross = None
    if include_numerology and HAS_NUMEROLOGY and person.get("dob"):
        try:
            local_sr = chart_data.get("panchanga", {}).get("local_sunrise", "06:00")
            ndata = numerology.run(
                name=person.get("name", ""),
                dob=person["dob"],
                tob=person.get("tob"),
                sunrise=local_sr,
                gender=person.get("gender", "male"),
                chart_data=chart_data,
            )
            num_cross = {
                "mulank": ndata["birth_number"]["value"],
                "mulank_ruler": ndata["birth_number"]["ruler"],
                "bhagyank": ndata["life_path"]["value"],
                "bhagyank_ruler": ndata["life_path"]["ruler"],
                "driver_conductor_code": ndata["driver_conductor_synergy"]["combination_code"],
                "archetype": ndata["driver_conductor_synergy"]["archetype_title"],
                "bridge_number": ndata["driver_conductor_synergy"]["bridge_number"]["value"],
                "age_35_transition": ndata["life_path"].get("age_35_transition"),
            }
        except Exception:
            num_cross = None

    # -----------------------------------------------------------------------
    # SIMPLE COMMON-MAN HINDI SUMMARY (ZERO SUGARCOATING, JARGON-FREE)
    # -----------------------------------------------------------------------
    top3 = role_results[:3]
    bottom3 = list(reversed(role_results[-3:]))
    curr_win = next((w for w in dasha_windows if w["is_current"]), None)
    caution_wins = [w for w in dasha_windows if "Caution" in w["verdict"]]

    roi_note_hi = (
        f"कमाई बनाम मेहनत (अष्टकवर्ग): लाभ भाव ({sav_h[11]}) और कर्म भाव ({sav_h[10]}) संतुलित हैं — सही दिशा में मेहनत का अच्छा पैसा मिलेगा।"
        if sav_h[11] >= sav_h[10] and sav_h[11] > sav_h[12] else
        f"कड़वा सच (मेहनत बनाम बचत): व्यय/12वाँ भाव ({sav_h[12]}) या 6ठा भाव ({sav_h[6]}) भारी है — पैसा आएगा लेकिन खर्च/रिसाव रोकने के लिए सख्त बजट और MNC/दूरस्थ अवसर पर ध्यान देना होगा।"
        if sav_h[12] >= sav_h[11] else
        f"कमाई बनाम मेहनत: कर्म भाव ({sav_h[10]}) मज़बूत है, लेकिन लाभ ({sav_h[11]}) धीरे-धीरे अनुभव और सीनियरिटी के साथ बढ़ेगा — रातोंरात शॉर्टकट न खोजें।"
    )

    common_man_hi = [
        "ईमानदार बात (अस्वीकरण): कुंडली केवल आपकी प्राकृतिक ताकत, सही दिशा और अच्छा/कठिन समय बताती है — यह कभी आपके असली हुनर, पढ़ाई, मेहनत या रिज़्यूमे की जगह नहीं ले सकती।",
        f"आपके लिए टॉप 3 सबसे सही करियर रोल: (1) {top3[0]['role_hi']} [{top3[0]['total_score_100']}/100], (2) {top3[1]['role_hi']} [{top3[1]['total_score_100']}/100], (3) {top3[2]['role_hi']} [{top3[2]['total_score_100']}/100]।",
        f"नौकरी बनाम बिज़नेस: {jb_hi}",
        roi_note_hi,
        f"इन कामों से बचें (थकान और असंतोष का खतरा): {bottom3[0]['role_hi']} ({bottom3[0]['total_score_100']}/100) और {bottom3[1]['role_hi']} ({bottom3[1]['total_score_100']}/100) आपकी कुंडली के स्वभाव से कम मेल खाते हैं — इनमें ज़्यादा मेहनत के बाद भी कम संतुष्टि मिल सकती है।",
    ]
    if curr_win:
        common_man_hi.append(f"अभी का करियर समय ({curr_win['period']}, {curr_win['start']} से {curr_win['end']}): {curr_win['verdict']}।")
    if caution_wins:
        cw = caution_wins[0]
        common_man_hi.append(f"आने वाला सावधानी वाला समय: {cw['period']} ({cw['start']} से {cw['end']}) में ऑफिस पॉलिटिक्स, थकान या अचानक बदलाव का दबाव रह सकता है — बिना नया ऑफर हाथ में लिए नौकरी न छोड़ें।")
    if bt_warnings:
        common_man_hi.append("जन्म समय की सावधानी: आपका दशमांश (D10) लग्न सीमा के बहुत पास है — यदि जन्म समय 3–5 मिनट भी आगे-पीछे है तो रोल रैंकिंग बदल सकती है।")

    return {
        "brand": "AstroDevAish Career",
        "module": "Shastric Career & 12-Role Fit Engine (v1.0 — D1 + D10 + BPHS 10L-D9 + Jaimini AmK + Shadbala + SAV + Dasha)",
        "person": person,
        "target_date": at_date,
        "honest_disclaimer_hi": "कुंडली केवल आपकी प्राकृतिक क्षमता, झुकाव और सही समय (Aptitude & Timing) बताती है — यह कभी आपके असली हुनर, स्किल, मेहनत या रिज़्यूमे की जगह नहीं ले सकती।",
        "shastric_career_pillars": {
            "d1_lagna": f"{chart_data['ascendant']['sign']} {chart_data['ascendant']['deg']}°",
            "d1_tenth_house_sign": SIGNS[(la + 9) % 12],
            "d1_tenth_lord": l10,
            "d1_tenth_lord_house": H1(l10),
            "d1_tenth_occupants": d1_h10_occupants,
            "d1_tenth_aspectors": d1_h10_aspectors,
            "bphs_10th_lord_d9_sign": SIGNS[l10_d9_sign],
            "bphs_10th_lord_d9_dispositor": l10_d9_lord,
            "bphs_livelihood_indication": BPHS_D9_10L_LIVELIHOOD[l10_d9_lord][0],
            "bphs_livelihood_indication_hi": BPHS_D9_10L_LIVELIHOOD[l10_d9_lord][1],
            "karmajiva_triad_10th_lords": {"from_lagna": l10, "from_moon": moon_10_lord, "from_sun": sun_10_lord},
            "d10_dasamsha": {
                "lagna": d10_data["d10_lagna_sign"],
                "lagna_lord": d10_data["d10_lagna_lord"],
                "tenth_lord": d10_data["d10_tenth_lord"],
                "tenth_house_occupants": d10_data["d10_house_occupants"][10],
                "sixth_house_occupants_job": d10_data["d10_house_occupants"][6],
                "seventh_house_occupants_biz": d10_data["d10_house_occupants"][7],
                "d1_10th_lord_in_d10": f"House {l10_d10_house} ({SIGNS[l10_d10_sign]}, {d10_data['d10_planets'][l10]['dignity']})",
                "all_planets": {k: {"sign": v["sign"], "house": v["house"], "dignity": v["dignity"]} for k, v in d10_data["d10_planets"].items()},
            },
            "jaimini_career_triad": {
                "amatyakaraka_amk": amk,
                "amk_d1_house": H1(amk),
                "amk_d10_house": d10_data["d10_planets"][amk]["house"],
                "karakamsha_sign": SIGNS[karakamsha_sign],
                "tenth_from_karakamsha_sign": SIGNS[k10_sign],
                "tenth_from_karakamsha_lord": k10_lord,
                "tenth_from_karakamsha_occupants_d9": k10_d9_occupants,
                "a10_rajyapada": a10,
            },
            "shadbala_top_3_craft_planets": [
                {"planet": pl, "delivery_power": p_power[pl], "shadbala_ratio": chart_data["shadbala_and_avasthas"][pl]["shadbala_ratio"], "dignity": chart_data["planets"][pl]["dignity"]}
                for pl in strongest_planets[:3]
            ],
            "shadbala_weakest_2_planets": [
                {"planet": pl, "delivery_power": p_power[pl], "shadbala_ratio": chart_data["shadbala_and_avasthas"][pl]["shadbala_ratio"], "dignity": chart_data["planets"][pl]["dignity"]}
                for pl in weakest_planets[:2]
            ],
            "ashtakavarga_career_sav": {
                "H2_wealth": sav_h[2], "H6_service": sav_h[6], "H7_business": sav_h[7],
                "H10_karma": sav_h[10], "H11_gains": sav_h[11], "H12_outflow_foreign": sav_h[12],
            },
        },
        "top_3_role_fits": top3,
        "secondary_hybrid_fits": role_results[3:5],
        "burnout_traps_avoid": bottom3,
        "all_12_roles_ranked": role_results,
        "job_vs_business_verdict": {
            "verdict": jb_verdict,
            "job_score": round(job_pts, 2),
            "business_score": round(biz_pts, 2),
            "job_factors": job_reasons,
            "business_factors": biz_reasons,
            "guidance_hi": jb_hi,
        },
        "career_dasha_timeline_5yr": dasha_windows,
        "birth_time_sensitivity_warnings": bt_warnings,
        "numerology_career_cross_check": num_cross,
        "aam_bhasha_saransh_hi": common_man_hi,
    }


def cli_main():
    ap = argparse.ArgumentParser(description="AstroDevAish Career — Shastric Career & 12-Role Fit Engine")
    ap.add_argument("--input", help="Path to person.json (optional if --dob is passed)")
    ap.add_argument("--name", default="", help="Full Name")
    ap.add_argument("--dob", help="Date of Birth YYYY-MM-DD")
    ap.add_argument("--tob", default="12:00", help="Time of Birth HH:MM")
    ap.add_argument("--lat", type=float, default=28.6139, help="Latitude (default 28.6139 New Delhi)")
    ap.add_argument("--lon", type=float, default=77.2090, help="Longitude (default 77.2090 New Delhi)")
    ap.add_argument("--tz", type=float, default=5.5, help="UTC offset hours (default 5.5 IST)")
    ap.add_argument("--place", default="India", help="Birth place name")
    ap.add_argument("--gender", default="male", help="male or female")
    ap.add_argument("--accuracy", default="exact", help="exact or approximate")
    ap.add_argument("--at", default=datetime.now().date().isoformat(), help="Target date YYYY-MM-DD for active Dasha & 5-yr forecast")
    ap.add_argument("--no-numerology", action="store_true", help="Skip Vedic Numerology cross-check")
    ap.add_argument("--out", default=None, help="Optional output JSON path")
    a = ap.parse_args()

    if a.input:
        with open(a.input) as f:
            person = json.load(f)
    elif a.dob:
        person = {
            "name": a.name, "dob": a.dob, "tob": a.tob,
            "lat": a.lat, "lon": a.lon, "tz": a.tz,
            "place": a.place, "gender": a.gender,
            "birth_time_accuracy": a.accuracy,
        }
    else:
        ap.error("Provide --input person.json or --dob YYYY-MM-DD")
        return

    res = compute_career_profile(person, at_date=a.at, include_numerology=not a.no_numerology)
    formatted = json.dumps(res, indent=2, default=str, ensure_ascii=False)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(formatted)
    else:
        print(formatted)


if __name__ == "__main__":
    cli_main()
