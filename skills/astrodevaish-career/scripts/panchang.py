#!/usr/bin/env python3
"""Authentic Classical Indian Vedic Daily Panchang & Muhurta Engine — Astro DevAish Edition.

Grounded in Surya Siddhanta, Muhurta Chintamani, Brihat Samhita & Drik Siddhanta (Lahiri Chitrapaksha).
Uses Swiss Ephemeris (pyswisseph) with automatic fallback to jyotish.py's pure-Python ephemeris.

Usage:
  python3 panchang.py --date 2026-12-15 --lat 26.8467 --lon 80.9462 --tz 5.5 --place "Lucknow"
  python3 panchang.py --date 2026-12-15 --lat 29.9695 --lon 76.8783 --place "Kurukshetra" --janma-rashi Cancer --janma-nakshatra Ashlesha
"""
import argparse
import json
import math
from datetime import datetime, timedelta

import jyotish

swe = jyotish.swe
FL = jyotish.FL

SIGNS = jyotish.SIGNS
SIGNS_HI = jyotish.SIGNS_HI
NAK = jyotish.NAK
NAK_HI = jyotish.NAK_HI

VARA_INFO = [
    {"en": "Monday", "hi": "सोमवार (Somavara)", "lord": "Moon", "lord_hi": "चंद्र", "anka": 2,
     "disha_shool": "East (पूर्व)", "disha_parihara_hi": "दर्पण देखकर या थोड़ा दूध/चावल ग्रहण कर यात्रा प्रारंभ करें।"},
    {"en": "Tuesday", "hi": "मंगलवार (Mangalavara)", "lord": "Mars", "lord_hi": "मंगल", "anka": 9,
     "disha_shool": "North (उत्तर)", "disha_parihara_hi": "गुड़ या धनिया खाकर यात्रा प्रारंभ करें।"},
    {"en": "Wednesday", "hi": "बुधवार (Budhavara)", "lord": "Mercury", "lord_hi": "बुध", "anka": 5,
     "disha_shool": "North (उत्तर)", "disha_parihara_hi": "हरा धनिया या तिल खाकर यात्रा प्रारंभ करें।"},
    {"en": "Thursday", "hi": "गुरुवार (Guruvara)", "lord": "Jupiter", "lord_hi": "गुरु", "anka": 3,
     "disha_shool": "South (दक्षिण)", "disha_parihara_hi": "दही या जीरा ग्रहण कर यात्रा प्रारंभ करें।"},
    {"en": "Friday", "hi": "शुक्रवार (Shukravara)", "lord": "Venus", "lord_hi": "शुक्र", "anka": 6,
     "disha_shool": "West (पश्चिम)", "disha_parihara_hi": "जौ या दही खाकर यात्रा प्रारंभ करें।"},
    {"en": "Saturday", "hi": "शनिवार (Shanivara)", "lord": "Saturn", "lord_hi": "शनि", "anka": 8,
     "disha_shool": "East (पूर्व)", "disha_parihara_hi": "अदरक या उड़द ग्रहण कर यात्रा प्रारंभ करें।"},
    {"en": "Sunday", "hi": "रविवार (Ravivara)", "lord": "Sun", "lord_hi": "सूर्य", "anka": 1,
     "disha_shool": "West (पश्चिम)", "disha_parihara_hi": "दलिया या घी/पान खाकर यात्रा प्रारंभ करें।"},
]

TITHI_NAMES = [
    "Pratipada (प्रतिपदा)", "Dwitiya (द्वितीया)", "Tritiya (तृतीया)", "Chaturthi (चतुर्थी)", "Panchami (पंचमी)",
    "Shashthi (षष्ठी)", "Saptami (सप्तमी)", "Ashtami (अष्टमी)", "Navami (नवमी)", "Dashami (दशमी)",
    "Ekadashi (एकादशी)", "Dwadashi (द्वादशी)", "Trayodashi (त्रयोदशी)", "Chaturdashi (चतुर्दशी)", "Purnima (पूर्णिमा)",
    "Pratipada (प्रतिपदा)", "Dwitiya (द्वितीया)", "Tritiya (तृतीया)", "Chaturthi (चतुर्थी)", "Panchami (पंचमी)",
    "Shashthi (षष्ठी)", "Saptami (सप्तमी)", "Ashtami (अष्टमी)", "Navami (नवमी)", "Dashami (दशमी)",
    "Ekadashi (एकादशी)", "Dwadashi (द्वादशी)", "Trayodashi (त्रयोदशी)", "Chaturdashi (चतुर्दशी)", "Amavasya (अमावस्या)",
]

TITHI_GROUP = {
    1: ("Nanda (नंदा)", "शुभ — आनंद व प्रारंभ"),
    2: ("Bhadra (भद्रा)", "शुभ — कल्याणकारी व स्थिर"),
    3: ("Jaya (जया)", "शुभ — विजय व सफलता"),
    4: ("Rikta (रिक्ता)", "त्याज्य — शुभ नए कार्य से बचें"),
    5: ("Purna (पूर्णा)", "अति शुभ — पूर्णता व समृद्धि"),
}

YOGA_NAMES = [
    "Vishkambha (विष्कुम्भ)", "Preeti (प्रीति)", "Ayushman (आयुष्मान)", "Saubhagya (सौभाग्य)", "Shobhana (शोभन)",
    "Atiganda (अतिगण्ड)", "Sukarma (सुकर्मा)", "Dhriti (धृति)", "Shoola (शूल)", "Ganda (गण्ड)",
    "Vriddhi (वृद्धि)", "Dhruva (ध्रुव)", "Vyaghata (व्याघात)", "Harshana (हर्षण)", "Vajra (वज्र)",
    "Siddhi (सिद्धि)", "Vyatipata (व्यतिपात)", "Variyan (वरीयान)", "Parigha (परिघ)", "Shiva (शिव)",
    "Siddha (सिद्ध)", "Sadhya (साध्य)", "Shubha (शुभ)", "Shukla (शुक्ल)", "Brahma (ब्रह्म)",
    "Indra (इन्द्र)", "Vaidhriti (वैधृति)",
]

INAUSPICIOUS_YOGAS = {0, 5, 8, 9, 12, 14, 16, 18, 26}  # 0-indexed

KARANA_MOVABLE = [
    "Bava (बव)", "Balava (बालव)", "Kaulava (कौलव)", "Taitila (तैतिल)",
    "Gara (गर)", "Vanija (वणिज)", "Vishti / Bhadra (विष्टि/भद्रा)",
]

NAK_CATEGORY = {
    "Rohini": ("Dhruva / Fixed (ध्रुव)", "संपत्ति, गृह प्रवेश, विवाह व स्थायी कार्य"),
    "Uttara Phalguni": ("Dhruva / Fixed (ध्रुव)", "संपत्ति, गृह प्रवेश, विवाह व स्थायी कार्य"),
    "Uttara Ashadha": ("Dhruva / Fixed (ध्रुव)", "संपत्ति, गृह प्रवेश, विवाह व स्थायी कार्य"),
    "Uttara Bhadrapada": ("Dhruva / Fixed (ध्रुव)", "संपत्ति, गृह प्रवेश, विवाह व स्थायी कार्य"),
    "Ashwini": ("Kshipra / Swift (क्षिप्र)", "व्यापार प्रारंभ, चिकित्सा, क्रय-विक्रय, यात्रा"),
    "Pushya": ("Kshipra / Swift (क्षिप्र)", "सर्वश्रेष्ठ मुहूर्त — व्यवसाय, स्वर्ण, शिक्षा, निवेश"),
    "Hasta": ("Kshipra / Swift (क्षिप्र)", "हस्तशिल्प, व्यापार, अनुबंध, चिकित्सा"),
    "Punarvasu": ("Chara / Movable (चर)", "वाहन, यात्रा, परिवर्तन व नवीनीकरण"),
    "Swati": ("Chara / Movable (चर)", "व्यापार, यात्रा, वाहन व संवाद"),
    "Shravana": ("Chara / Movable (चर)", "शिक्षा, यात्रा, नौकरी व जनसंपर्क"),
    "Dhanishta": ("Chara / Movable (चर)", "संगीत, संपत्ति, यात्रा व वाहन"),
    "Shatabhisha": ("Chara / Movable (चर)", "चिकित्सा, शोध, यात्रा व तकनीक"),
    "Mrigashira": ("Mridu / Soft (मृदु)", "मित्रता, कला, वस्त्र, विवाह व सौम्य कार्य"),
    "Chitra": ("Mridu / Soft (मृदु)", "डिज़ाइन, आभूषण, निर्माण व सौंदर्य"),
    "Anuradha": ("Mridu / Soft (मृदु)", "साझेदारी, मित्रता, यात्रा व साधना"),
    "Revati": ("Mridu / Soft (मृदु)", "यात्रा, विवाह, कला व शुभ प्रारंभ"),
    "Krittika": ("Mishra / Mixed (मिश्र)", "अग्नि, प्रशासन व तकनीकी कार्य"),
    "Vishakha": ("Mishra / Mixed (मिश्र)", "लक्ष्य-साधन, प्रतिस्पर्धा व अनुष्ठान"),
    "Bharani": ("Ugra / Fierce (उग्र)", "कठोर निर्णय, विवाद निपटान — सौम्य प्रारंभ से बचें"),
    "Magha": ("Ugra / Fierce (उग्र)", "पितृ कार्य, प्रशासन व अधिकार — नए सौम्य कार्य में सावधानी"),
    "Purva Phalguni": ("Ugra / Fierce (उग्र)", "कला/मनोरंजन हेतु ठीक; बड़े स्थायी अनुबंध में सावधानी"),
    "Purva Ashadha": ("Ugra / Fierce (उग्र)", "प्रतिस्पर्धा व साहसिक कार्य"),
    "Purva Bhadrapada": ("Ugra / Fierce (उग्र)", "शोध व आध्यात्मिक कार्य; नए शुभ कार्य टालें"),
    "Ardra": ("Tikshna / Sharp (तीक्ष्ण)", "शल्य चिकित्सा, शोध व कानूनी कार्य; शुभ प्रारंभ टालें"),
    "Ashlesha": ("Tikshna / Sharp (तीक्ष्ण)", "रणनीति व चिकित्सा; शुभ अनुबंध से बचें"),
    "Jyeshtha": ("Tikshna / Sharp (तीक्ष्ण)", "प्रशासन व कठोर निर्णय; सौम्य प्रारंभ टालें"),
    "Mula": ("Tikshna / Sharp (तीक्ष्ण)", "शोध, जड़ से बदलाव; विवाह/गृह प्रवेश हेतु त्याज्य"),
}

# Weekday (Python Monday=0..Sunday=6) -> 1-indexed 8th-part slot of daytime
RAHU_SLOT = {0: 2, 1: 7, 2: 5, 3: 6, 4: 4, 5: 3, 6: 8}
YAMAGANDA_SLOT = {0: 4, 1: 3, 2: 2, 3: 1, 4: 7, 5: 6, 6: 5}
GULIKA_SLOT = {0: 6, 1: 5, 2: 4, 3: 3, 4: 2, 5: 1, 6: 7}

# Classical Durmuhurta slots (1-indexed out of 15 daytime Muhurtas, each = Dinamana/15)
DURMUHURTA_SLOTS = {
    0: [9, 12],      # Monday
    1: [4],          # Tuesday (+ night slot noted separately)
    2: [8],          # Wednesday (Abhijit slot is Durmuhurta on Wednesday)
    3: [6, 12],      # Thursday
    4: [4, 9],       # Friday
    5: [1, 2],       # Saturday
    6: [14],         # Sunday
}

# Choghadiya sequence (7-item cycle: Udveg, Char, Labh, Amrit, Kaal, Shubh, Rog)
CHOGHADIYA_ORDER = [
    ("Udveg (उद्वेग)", "Inauspicious (अशुभ — सरकारी कार्य छोड़ अन्य टालें)"),
    ("Char (चर)", "Good / Movable (सामान्य शुभ — यात्रा व गतिशील कार्य)"),
    ("Labh (लाभ)", "Auspicious (अति शुभ — व्यापार, शिक्षा व धन लाभ)"),
    ("Amrit (अमृत)", "Best (सर्वश्रेष्ठ — सभी शुभ कार्य)"),
    ("Kaal (काल)", "Inauspicious (अशुभ — नए कार्य त्याज्य)"),
    ("Shubh (शुभ)", "Auspicious (अति शुभ — विवाह, पूजा व मंगल कार्य)"),
    ("Rog (रोग)", "Inauspicious (अशुभ — स्वास्थ्य/वाद-विवाद का भय)"),
]
# Day Choghadiya starting index in CHOGHADIYA_ORDER for Mon(0)..Sun(6)
DAY_CHOG_START = {6: 0, 0: 3, 1: 6, 2: 2, 3: 5, 4: 1, 5: 4}
# Night Choghadiya starting index in CHOGHADIYA_ORDER for Mon(0)..Sun(6)
NIGHT_CHOG_START = {6: 5, 0: 1, 1: 4, 2: 0, 3: 3, 4: 6, 5: 2}
# Standard Day Choghadiya step is +1 in CHOGHADIYA_ORDER; Night Choghadiya step is +5 (mod 7)
# Verify: Sun night: Shubh(5), Amrit(3), Char(1), Rog(6), Kaal(4), Labh(2), Udveg(0), Shubh(5) -> step = -2 == +5 mod 7!

HINDU_MASAS = [
    "Chaitra (चैत्र)", "Vaishakha (वैशाख)", "Jyeshtha (ज्येष्ठ)", "Ashadha (आषाढ़)",
    "Shravana (श्रावण)", "Bhadrapada (भाद्रपद)", "Ashwin (आश्विन)", "Kartika (कार्तिक)",
    "Margashirsha (मार्गशीर्ष)", "Pausha (पौष)", "Magha (माघ)", "Phalguna (फाल्गुन)",
]

RITU_BY_MASA = {
    0: "Vasanta (वसंत ऋतु)", 1: "Vasanta (वसंत ऋतु)",
    2: "Grishma (ग्रीष्म ऋतु)", 3: "Grishma (ग्रीष्म ऋतु)",
    4: "Varsha (वर्षा ऋतु)", 5: "Varsha (वर्षा ऋतु)",
    6: "Sharad (शरद ऋतु)", 7: "Sharad (शरद ऋतु)",
    8: "Hemanta (हेमंत ऋतु)", 9: "Hemanta (हेमंत ऋतु)",
    10: "Shishira (शिशिर ऋतु)", 11: "Shishira (शिशिर ऋतु)",
}

# Sarvartha Siddhi Yoga (Muhurta Chintamani): Python weekday (Mon=0..Sun=6) -> 0-indexed Nakshatra set
SARVARTHA_SIDDHI_NAKS = {
    6: {0, 7, 11, 12, 18, 20, 25},  # Sunday: Ashwini, Pushya, U.Phalguni, Hasta, Mula, U.Ashadha, U.Bhadrapada
    0: {3, 4, 7, 16, 21},           # Monday: Rohini, Mrigashira, Pushya, Anuradha, Shravana
    1: {0, 2, 8, 20},               # Tuesday: Ashwini, Krittika, Ashlesha, U.Ashadha
    2: {2, 3, 4, 12, 16},           # Wednesday: Krittika, Rohini, Mrigashira, Hasta, Anuradha
    3: {0, 6, 7, 16, 26},           # Thursday: Ashwini, Punarvasu, Pushya, Anuradha, Revati
    4: {0, 6, 16, 21, 26},          # Friday: Ashwini, Punarvasu, Anuradha, Shravana, Revati
    5: {3, 14},                     # Saturday: Rohini, Swati
}

TARA_NAMES = {
    1: ("Janma Tara (जन्म तारा)", "Neutral / Caution (मध्यम — शारीरिक सतर्कता)"),
    2: ("Sampat Tara (संपत तारा)", "Very Auspicious (अति शुभ — धन व समृद्धि)"),
    3: ("Vipat Tara (विपत तारा)", "Inauspicious (अशुभ — अड़चन व हानि से बचें)"),
    4: ("Kshema Tara (क्षेम तारा)", "Auspicious (शुभ — सुख, सुरक्षा व स्थिरता)"),
    5: ("Pratyak Tara (प्रत्यक तारा)", "Inauspicious (अशुभ — विलंब व विरोध)"),
    6: ("Sadhaka Tara (साधक तारा)", "Very Auspicious (अति शुभ — कार्य सिद्धि)"),
    7: ("Naidhana / Vadha Tara (नैधन/वध तारा)", "Highly Inauspicious (अत्यंत अशुभ — बड़ा कार्य टालें)"),
    8: ("Mitra Tara (मित्र तारा)", "Auspicious (शुभ — सहयोग व मित्र लाभ)"),
    9: ("Parama Mitra Tara (परम मित्र तारा)", "Best (सर्वश्रेष्ठ — सौभाग्य व पूर्ण सफलता)"),
}


def _jd_to_local_dt(jd, tz):
    y, m, d, h = swe.revjul(jd + tz / 24.0)
    sec_total = int(round(h * 3600))
    base = datetime(y, m, d) + timedelta(seconds=sec_total)
    return base


def _fmt_time(dt, ref_date):
    s = dt.strftime("%I:%M %p")
    if dt.date() > ref_date:
        s += " (+1 दिन)"
    elif dt.date() < ref_date:
        s += " (-1 दिन)"
    return s


def _sunrise_sunset_jd(date_obj, lat, lon, tz):
    """Compute true Vedic upper-limb Sunrise and Sunset with atmospheric refraction (1013.25 mbar, 15°C)."""
    jd_midnight_ut = swe.julday(date_obj.year, date_obj.month, date_obj.day, 0.0) - tz / 24.0
    sr_jd = None
    ss_jd = None
    try:
        r1 = swe.rise_trans(jd_midnight_ut, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 1013.25, 15.0)
        if r1[0] >= 0 and r1[1][0] > 0:
            sr_jd = r1[1][0]
        r2 = swe.rise_trans(sr_jd or (jd_midnight_ut + 0.25), swe.SUN, getattr(swe, "CALC_SET", 2), (lon, lat, 0.0), 1013.25, 15.0)
        if r2[0] >= 0 and r2[1][0] > 0:
            ss_jd = r2[1][0]
    except Exception:
        pass

    if sr_jd is None or ss_jd is None:
        # Astronomical NOAA solar declination / hour-angle calculation (upper limb + refraction 90.833°)
        doy = date_obj.timetuple().tm_yday
        gamma = 2.0 * math.pi / 365.0 * (doy - 1)
        eqtime = 229.18 * (0.000075 + 0.001868 * math.cos(gamma) - 0.032077 * math.sin(gamma)
                           - 0.014615 * math.cos(2 * gamma) - 0.040849 * math.sin(2 * gamma))
        decl = (0.006918 - 0.399912 * math.cos(gamma) + 0.070257 * math.sin(gamma)
                - 0.006758 * math.cos(2 * gamma) + 0.000907 * math.sin(2 * gamma)
                - 0.002697 * math.cos(3 * gamma) + 0.00148 * math.sin(3 * gamma))
        lat_r = math.radians(lat)
        cos_ha = (math.cos(math.radians(90.833)) / (math.cos(lat_r) * math.cos(decl))) - math.tan(lat_r) * math.tan(decl)
        cos_ha = max(-0.999, min(0.999, cos_ha))
        ha_deg = math.degrees(math.acos(cos_ha))
        snoon_min = 720.0 - 4.0 * lon - eqtime + tz * 60.0
        sr_min = snoon_min - 4.0 * ha_deg
        ss_min = snoon_min + 4.0 * ha_deg
        sr_jd = jd_midnight_ut + sr_min / 1440.0
        ss_jd = jd_midnight_ut + ss_min / 1440.0
    return sr_jd, ss_jd


def _sun_moon_lon(jd):
    sun = swe.calc_ut(jd, 0, FL)[0][0] % 360.0
    moon = swe.calc_ut(jd, 1, FL)[0][0] % 360.0
    return sun, moon


def _find_amavasya_near(jd_approx):
    """Find exact Julian Day of New Moon (Moon - Sun = 0 deg) near jd_approx using secant/Newton refinement."""
    jd = jd_approx
    for _ in range(10):
        s, m = _sun_moon_lon(jd)
        diff = ((m - s + 180.0) % 360.0) - 180.0  # signed degrees away from 0
        if abs(diff) < 1e-4:
            break
        jd -= diff / 12.19075
    return jd


def _compute_lunar_masa(sr_jd, tithi_idx):
    """Compute exact Surya Siddhanta / Drik Panchang Amanta, Purnimanta, Adhika & Kshaya Lunar Month."""
    s_sr, m_sr = _sun_moon_lon(sr_jd)
    phase = (m_sr - s_sr) % 360.0
    # Step back to previous Amavasya and forward to next Amavasya
    prev_am = _find_amavasya_near(sr_jd - (phase / 12.19075))
    while prev_am > sr_jd:
        prev_am = _find_amavasya_near(prev_am - 29.53059)
    next_am = _find_amavasya_near(prev_am + 29.53059)
    while next_am <= sr_jd:
        prev_am = next_am
        next_am = _find_amavasya_near(prev_am + 29.53059)

    s_prev = int(_sun_moon_lon(prev_am)[0] // 30.0)
    s_next = int(_sun_moon_lon(next_am)[0] // 30.0)

    is_adhika = (s_prev == s_next)
    is_kshaya = (((s_next - s_prev) % 12) == 2)

    if is_adhika:
        amanta_idx = (s_prev + 1) % 12
        amanta_name = f"Adhika {HINDU_MASAS[amanta_idx]} (अधिक मास)"
        purnimanta_name = amanta_name
    else:
        amanta_idx = s_next
        purnimanta_idx = (amanta_idx + 1) % 12 if tithi_idx >= 15 else amanta_idx
        amanta_name = HINDU_MASAS[amanta_idx] + (" (क्षय मास संयोग)" if is_kshaya else "")
        purnimanta_name = HINDU_MASAS[purnimanta_idx] + (" (क्षय मास संयोग)" if is_kshaya else "")
    return amanta_idx, amanta_name, purnimanta_name, is_adhika, is_kshaya


def _bhadra_vaas(moon_sign_idx):
    """Determine classical Bhadra Loka (Swarga / Patala / Prithvi) from Moon's sidereal sign."""
    if moon_sign_idx in (3, 4, 10, 11):  # Cancer, Leo, Aquarius, Pisces
        return ("Prithvi Loka (पृथ्वी / मृत्युलोक)", False, "पृथ्वी लोक की भद्रा अशुभ है — सभी शुभ/नए कार्य टालें।")
    if moon_sign_idx in (0, 1, 2, 7):    # Aries, Taurus, Gemini, Scorpio
        return ("Swarga Loka (स्वर्गलोक)", True, "स्वर्गलोक की भद्रा पृथ्वी पर अहानिकर/शुभ मानी जाती है।")
    return ("Patala Loka (पाताललोक)", True, "पाताललोक की भद्रा पृथ्वी पर अहानिकर व धनदायक मानी जाती है।")


def _find_boundary_jd(start_jd, value_fn, step_deg, max_days=1.5):
    """Binary search for the exact JD when a monotonically increasing angular quantity crosses the next multiple of step_deg."""
    v0 = value_fn(start_jd) % 360.0
    cur_idx = int(v0 // step_deg)
    target = ((cur_idx + 1) * step_deg) % 360.0

    def dist_to_target(jd):
        v = value_fn(jd) % 360.0
        # Signed forward distance remaining to target in (-180, 180]
        rem = (target - v + 180.0) % 360.0 - 180.0
        return rem

    lo = start_jd
    hi = start_jd + 0.05
    while hi - start_jd < max_days and dist_to_target(hi) > 0:
        lo = hi
        hi += 0.05
    if dist_to_target(hi) > 0:
        return None
    for _ in range(28):
        mid = 0.5 * (lo + hi)
        if dist_to_target(mid) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _karana_name(k_idx):
    """k_idx in 0..59 (half-tithi index)."""
    if k_idx == 0:
        return "Kimstughna (किंस्तुघ्न)"
    if k_idx == 57:
        return "Shakuni (शकुनि)"
    if k_idx == 58:
        return "Chatushpada (चतुष्पद)"
    if k_idx == 59:
        return "Nagava (नागव)"
    return KARANA_MOVABLE[(k_idx - 1) % 7]


def _resolve_rashi_idx(val):
    if val is None:
        return None
    if isinstance(val, int) and 1 <= val <= 12:
        return val - 1
    s = str(val).strip().lower()
    if s.isdigit() and 1 <= int(s) <= 12:
        return int(s) - 1
    for i, nm in enumerate(SIGNS):
        if nm.lower().startswith(s) or s in SIGNS_HI[i].lower():
            return i
    return None


def _resolve_nak_idx(val):
    if val is None:
        return None
    if isinstance(val, int) and 1 <= val <= 27:
        return val - 1
    s = str(val).strip().lower()
    if s.isdigit() and 1 <= int(s) <= 27:
        return int(s) - 1
    for i, nm in enumerate(NAK):
        if nm.lower().startswith(s) or s in NAK_HI[i].lower():
            return i
    return None


def compute_panchang(date_str, lat=28.6139, lon=77.2090, tz=5.5, place="New Delhi, India",
                     janma_rashi=None, janma_nakshatra=None):
    """Compute a complete traditional Vedic Daily Panchang & Muhurta schedule for the given date and place."""
    dt_day = datetime.strptime(date_str, "%Y-%m-%d").date()
    next_day = dt_day + timedelta(days=1)

    sr_jd, ss_jd = _sunrise_sunset_jd(dt_day, lat, lon, tz)
    next_sr_jd, _ = _sunrise_sunset_jd(next_day, lat, lon, tz)

    sr_dt = _jd_to_local_dt(sr_jd, tz)
    ss_dt = _jd_to_local_dt(ss_jd, tz)

    dinamana_jd = ss_jd - sr_jd
    ratrimana_jd = next_sr_jd - ss_jd
    noon_jd = 0.5 * (sr_jd + ss_jd)

    # 1. Vara
    wd = dt_day.weekday()
    vara = VARA_INFO[wd]

    # 2. Core positions at Sunrise (Udaya-vyapini Panchanga)
    sun_sr, moon_sr = _sun_moon_lon(sr_jd)

    # Tithi
    tithi_angle = (moon_sr - sun_sr) % 360.0
    tithi_idx = int(tithi_angle // 12.0)  # 0..29
    paksha = "Shukla Paksha (शुक्ल पक्ष)" if tithi_idx < 15 else "Krishna Paksha (कृष्ण पक्ष)"
    t_mod5 = ((tithi_idx % 15) % 5) + 1
    t_group, t_quality_hi = TITHI_GROUP[t_mod5]
    tithi_end_jd = _find_boundary_jd(sr_jd, lambda j: (_sun_moon_lon(j)[1] - _sun_moon_lon(j)[0]) % 360.0, 12.0)
    next_tithi_idx = (tithi_idx + 1) % 30

    # Nakshatra
    nak_idx = int(moon_sr // (360.0 / 27.0))
    nak_pada = int((moon_sr % (360.0 / 27.0)) // (360.0 / 108.0)) + 1
    nak_end_jd = _find_boundary_jd(sr_jd, lambda j: _sun_moon_lon(j)[1], 360.0 / 27.0)
    next_nak_idx = (nak_idx + 1) % 27
    nak_cat, nak_use_hi = NAK_CATEGORY.get(NAK[nak_idx], ("General", "सामान्य कार्य"))

    # Nitya Yoga
    yoga_angle = (sun_sr + moon_sr) % 360.0
    yoga_idx = int(yoga_angle // (360.0 / 27.0))
    yoga_end_jd = _find_boundary_jd(sr_jd, lambda j: (_sun_moon_lon(j)[0] + _sun_moon_lon(j)[1]) % 360.0, 360.0 / 27.0)
    next_yoga_idx = (yoga_idx + 1) % 27

    # Karana & Bhadra Vaas
    kar_idx = int(tithi_angle // 6.0)  # 0..59
    kar_end_jd = _find_boundary_jd(sr_jd, lambda j: (_sun_moon_lon(j)[1] - _sun_moon_lon(j)[0]) % 360.0, 6.0)
    next_kar_idx = (kar_idx + 1) % 60
    next_kar_end_jd = _find_boundary_jd(kar_end_jd + 0.001, lambda j: (_sun_moon_lon(j)[1] - _sun_moon_lon(j)[0]) % 360.0, 6.0) if kar_end_jd else None
    bhadra_active = (kar_idx > 0 and kar_idx < 57 and (kar_idx - 1) % 7 == 6)

    # Sun & Moon Signs + Panchaka
    sun_sign_idx = int(sun_sr // 30.0)
    moon_sign_idx = int(moon_sr // 30.0)
    moon_sign_end_jd = _find_boundary_jd(sr_jd, lambda j: _sun_moon_lon(j)[1], 30.0, max_days=2.6)
    moon_changes_today = (moon_sign_end_jd is not None and moon_sign_end_jd < next_sr_jd)

    bhadra_loka, bhadra_harmless, bhadra_note_hi = _bhadra_vaas(moon_sign_idx)
    panchaka_active = (moon_sr >= (22 * 360.0 / 27.0 + 2 * 360.0 / 108.0))  # Dhanishta Pada 3..Revati (293.333°..360°)
    sarvartha_siddhi = (nak_idx in SARVARTHA_SIDDHI_NAKS[wd])

    # 3. Exact Hindu Calendar Metadata (Amavasya-based Masa, Adhika/Kshaya, Chaitra Shukla 1 Samvat, Lunar Ritu)
    amanta_idx, masa_amanta_str, masa_purnimanta_str, is_adhika, is_kshaya = _compute_lunar_masa(sr_jd, tithi_idx)
    if dt_day.month <= 2:
        vikram_samvat = dt_day.year + 56
    elif dt_day.month <= 4:
        # Advances strictly on Chaitra Shukla Pratipada (amanta_idx == 0)
        vikram_samvat = dt_day.year + 57 if amanta_idx in (0, 1) else dt_day.year + 56
    else:
        vikram_samvat = dt_day.year + 57
    shaka_samvat = vikram_samvat - 135
    ayana = "Uttarayana (उत्तरायण)" if sun_sign_idx in (9, 10, 11, 0, 1, 2) else "Dakshinayana (दक्षिणायन)"
    ritu = RITU_BY_MASA[amanta_idx]

    # 4. Auspicious & Inauspicious Muhurta Timings
    part8 = dinamana_jd / 8.0
    muhurta15 = dinamana_jd / 15.0
    night_muhurta15 = ratrimana_jd / 15.0

    def slot_window(base_jd, span_jd, slot_1idx):
        s_dt = _jd_to_local_dt(base_jd + (slot_1idx - 1) * span_jd, tz)
        e_dt = _jd_to_local_dt(base_jd + slot_1idx * span_jd, tz)
        return f"{_fmt_time(s_dt, dt_day)} – {_fmt_time(e_dt, dt_day)}"

    brahma_start = sr_dt - timedelta(minutes=96)
    brahma_end = sr_dt - timedelta(minutes=48)
    abhijit_half = timedelta(days=muhurta15 / 2.0)
    noon_dt = _jd_to_local_dt(noon_jd, tz)
    abhijit_str = f"{_fmt_time(noon_dt - abhijit_half, dt_day)} – {_fmt_time(noon_dt + abhijit_half, dt_day)}"
    if wd == 2:
        abhijit_str += " (बुधवार को अभिजित त्याज्य माना जाता है)"

    vijaya_str = slot_window(sr_jd, muhurta15, 11)
    godhuli_str = f"{_fmt_time(ss_dt - timedelta(minutes=12), dt_day)} – {_fmt_time(ss_dt + timedelta(minutes=12), dt_day)}"
    durmuhurta_list = [slot_window(sr_jd, muhurta15, sl) for sl in DURMUHURTA_SLOTS[wd]]
    if wd == 1:  # Tuesday also has classical 7th night Muhurta Durmuhurta
        durmuhurta_list.append(slot_window(ss_jd, night_muhurta15, 7) + " (रात्रि दुर्मुहूर्त)")

    # 5. Day & Night Choghadiya
    day_chog = []
    d_start = DAY_CHOG_START[wd]
    for i in range(8):
        cname, cqual = CHOGHADIYA_ORDER[(d_start + i) % 7]
        day_chog.append({
            "slot": i + 1,
            "name": cname,
            "quality": cqual,
            "window": slot_window(sr_jd, part8, i + 1),
        })

    night_part8 = ratrimana_jd / 8.0
    night_chog = []
    n_start = NIGHT_CHOG_START[wd]
    for i in range(8):
        cname, cqual = CHOGHADIYA_ORDER[(n_start + i * 5) % 7]
        night_chog.append({
            "slot": i + 1,
            "name": cname,
            "quality": cqual,
            "window": slot_window(ss_jd, night_part8, i + 1),
        })

    # 6. Personalized Tara Bala & Chandra Bala (if Janma Rashi / Nakshatra supplied)
    personal_check = None
    jr_idx = _resolve_rashi_idx(janma_rashi)
    jn_idx = _resolve_nak_idx(janma_nakshatra)
    if jr_idx is not None or jn_idx is not None:
        personal_check = {}
        if jr_idx is not None:
            cb_house = ((moon_sign_idx - jr_idx) % 12) + 1
            cb_good = cb_house in (1, 3, 6, 7, 10, 11)
            chandrashtama = (cb_house == 8)
            personal_check["chandra_bala"] = {
                "janma_rashi": SIGNS_HI[jr_idx],
                "transit_moon_rashi": SIGNS_HI[moon_sign_idx],
                "house_from_janma_rashi": cb_house,
                "is_favorable": cb_good,
                "is_chandrashtama": chandrashtama,
                "verdict_hi": (
                    "चंद्राष्टम (8वाँ चंद्र) सक्रिय — आज बड़े वित्तीय सौदे, यात्रा या महत्वपूर्ण निर्णय टालें।"
                    if chandrashtama else
                    f"चंद्र बल शुभ ({cb_house}वाँ भाव) — मानसिक स्पष्टता व कार्य सिद्धि के लिए अनुकूल।"
                    if cb_good else
                    f"चंद्र बल मध्यम/कमज़ोर ({cb_house}वाँ भाव) — धैर्य और सतर्कता के साथ कार्य करें।"
                ),
            }
        if jn_idx is not None:
            dist_nak = ((nak_idx - jn_idx) % 27) + 1
            tara_num = ((dist_nak - 1) % 9) + 1
            t_name, t_qual = TARA_NAMES[tara_num]
            personal_check["tara_bala"] = {
                "janma_nakshatra": f"{NAK[jn_idx]} ({NAK_HI[jn_idx]})",
                "today_nakshatra": f"{NAK[nak_idx]} ({NAK_HI[nak_idx]})",
                "tara_number": tara_num,
                "tara_name": t_name,
                "is_favorable": tara_num in (2, 4, 6, 8, 9),
                "verdict_hi": t_qual,
            }

    # 7. Overall Daily Verdict in Hindi
    cautions = []
    if t_mod5 == 4 or tithi_idx == 29:
        cautions.append(f"तिथि {TITHI_NAMES[tithi_idx]} (रिक्ता/अमावस्या)")
    if yoga_idx in INAUSPICIOUS_YOGAS:
        cautions.append(f"{YOGA_NAMES[yoga_idx]} योग")
    if bhadra_active and not bhadra_harmless:
        cautions.append(f"पृथ्वी लोक की भद्रा ({bhadra_loka})")
    if panchaka_active:
        cautions.append("पंचक काल (लकड़ी/छत/दक्षिण यात्रा में सावधानी)")

    if not cautions:
        daily_verdict_hi = (
            f"आज {vara['hi']}, {paksha} {TITHI_NAMES[tithi_idx]} व {NAK[nak_idx]} ({NAK_HI[nak_idx]}) नक्षत्र "
            + ("तथा सर्वार्थ सिद्धि योग " if sarvartha_siddhi else "")
            + f"का शुभ संयोग है। राहुकाल ({slot_window(sr_jd, part8, RAHU_SLOT[wd])}) को छोड़कर "
            f"अभिजित मुहूर्त या शुभ/लाभ/अमृत चौघड़िया में महत्वपूर्ण कार्य करना अत्यंत फलदायी रहेगा।"
        )
    else:
        daily_verdict_hi = (
            f"आज {', '.join(cautions)} का प्रभाव होने के कारण बड़े नए अनुबंध या मंगल प्रारंभ में सतर्कता रखें। "
            f"अत्यावश्यक कार्य केवल शुभ/अमृत चौघड़िया अथवा अभिजित मुहूर्त में (राहुकाल से बचकर) करें।"
        )

    din_h = int(dinamana_jd * 24)
    din_m = int(round((dinamana_jd * 24 - din_h) * 60))

    out = {
        "date": date_str,
        "place": place,
        "coordinates": {"lat": lat, "lon": lon, "tz": tz},
        "ephemeris_mode": "swisseph-moshier" if getattr(jyotish, "HAS_SWISSEPH", True) else "pure-python-jpl-meeus-lahiri",
        "sun_moon_timings": {
            "sunrise": _fmt_time(sr_dt, dt_day),
            "sunset": _fmt_time(ss_dt, dt_day),
            "dinamana": f"{din_h} घंटे {din_m} मिनट",
            "madhyahna_solar_noon": _fmt_time(noon_dt, dt_day),
            "sun_sign": SIGNS_HI[sun_sign_idx],
            "moon_sign": SIGNS_HI[moon_sign_idx],
            "moon_sign_change": (
                f"{SIGNS_HI[(moon_sign_idx + 1) % 12]} में प्रवेश: {_fmt_time(_jd_to_local_dt(moon_sign_end_jd, tz), dt_day)}"
                if moon_changes_today else "संपूर्ण दिन इसी राशि में"
            ),
        },
        "hindu_calendar": {
            "vikram_samvat": vikram_samvat,
            "shaka_samvat": shaka_samvat,
            "ayana": ayana,
            "ritu": ritu,
            "masa_purnimanta": masa_purnimanta_str,
            "masa_amanta": masa_amanta_str,
            "is_adhika_masa": is_adhika,
            "is_kshaya_masa": is_kshaya,
            "paksha": paksha,
        },
        "panchanga_five_limbs": {
            "vara": vara,
            "tithi": {
                "index": tithi_idx + 1,
                "name": TITHI_NAMES[tithi_idx],
                "paksha": paksha,
                "group": t_group,
                "quality_hi": t_quality_hi,
                "ends_at": _fmt_time(_jd_to_local_dt(tithi_end_jd, tz), dt_day) if tithi_end_jd else "Full Day",
                "next_tithi": TITHI_NAMES[next_tithi_idx],
            },
            "nakshatra": {
                "index": nak_idx + 1,
                "name": f"{NAK[nak_idx]} ({NAK_HI[nak_idx]})",
                "pada": nak_pada,
                "category": nak_cat,
                "best_for_hi": nak_use_hi,
                "ends_at": _fmt_time(_jd_to_local_dt(nak_end_jd, tz), dt_day) if nak_end_jd else "Full Day",
                "next_nakshatra": f"{NAK[next_nak_idx]} ({NAK_HI[next_nak_idx]})",
            },
            "yoga": {
                "index": yoga_idx + 1,
                "name": YOGA_NAMES[yoga_idx],
                "is_auspicious": yoga_idx not in INAUSPICIOUS_YOGAS,
                "ends_at": _fmt_time(_jd_to_local_dt(yoga_end_jd, tz), dt_day) if yoga_end_jd else "Full Day",
                "next_yoga": YOGA_NAMES[next_yoga_idx],
            },
            "karana": {
                "name": _karana_name(kar_idx),
                "is_bhadra": bhadra_active,
                "bhadra_vaas": bhadra_loka if bhadra_active else None,
                "bhadra_harmless_on_earth": bhadra_harmless if bhadra_active else True,
                "bhadra_note_hi": bhadra_note_hi if bhadra_active else "सूर्योदय पर भद्रा अनुपस्थित।",
                "ends_at": _fmt_time(_jd_to_local_dt(kar_end_jd, tz), dt_day) if kar_end_jd else "Full Day",
                "next_karana": _karana_name(next_kar_idx),
                "next_karana_ends_at": _fmt_time(_jd_to_local_dt(next_kar_end_jd, tz), dt_day) if next_kar_end_jd else None,
            },
        },
        "special_yogas_and_checks": {
            "sarvartha_siddhi_yoga": sarvartha_siddhi,
            "panchaka_active": panchaka_active,
            "panchaka_note_hi": "पंचक सक्रिय (धनिष्ठा चरण 3 से रेवती तक चंद्र) — छत डलवाना, चारपाई/ईंधन संग्रह व दक्षिण यात्रा टालें।" if panchaka_active else "पंचक अनुपस्थित (शुभ)।",
        },
        "muhurta_and_kaal": {
            "brahma_muhurta": f"{_fmt_time(brahma_start, dt_day)} – {_fmt_time(brahma_end, dt_day)}",
            "abhijit_muhurta": abhijit_str,
            "vijaya_muhurta": vijaya_str,
            "godhuli_muhurta": godhuli_str,
            "rahu_kaal": slot_window(sr_jd, part8, RAHU_SLOT[wd]),
            "yamaganda": slot_window(sr_jd, part8, YAMAGANDA_SLOT[wd]),
            "gulika_kaal": slot_window(sr_jd, part8, GULIKA_SLOT[wd]),
            "durmuhurta": durmuhurta_list,
            "disha_shool": vara["disha_shool"],
            "disha_shool_parihara_hi": vara["disha_parihara_hi"],
        },
        "choghadiya": {
            "day": day_chog,
            "night": night_chog,
        },
        "daily_verdict_hi": daily_verdict_hi,
    }
    if personal_check:
        out["personal_tara_chandra_bala"] = personal_check
    return out


def cli_main():
    ap = argparse.ArgumentParser(description="Astro DevAish Vedic Daily Panchang & Muhurta Engine")
    ap.add_argument("--date", default=datetime.now().date().isoformat(), help="Date YYYY-MM-DD (default today)")
    ap.add_argument("--lat", type=float, default=28.6139, help="Latitude (default 28.6139 New Delhi)")
    ap.add_argument("--lon", type=float, default=77.2090, help="Longitude (default 77.2090 New Delhi)")
    ap.add_argument("--tz", type=float, default=5.5, help="UTC offset hours (default 5.5 IST)")
    ap.add_argument("--place", default="New Delhi, India", help="Place name")
    ap.add_argument("--janma-rashi", default=None, help="Optional Birth Moon Sign (1-12 or English/Hindi name) for Chandra Bala")
    ap.add_argument("--janma-nakshatra", default=None, help="Optional Birth Nakshatra (1-27 or English/Hindi name) for Tara Bala")
    a = ap.parse_args()
    res = compute_panchang(
        a.date, lat=a.lat, lon=a.lon, tz=a.tz, place=a.place,
        janma_rashi=a.janma_rashi, janma_nakshatra=a.janma_nakshatra,
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    cli_main()
