#!/usr/bin/env python3
"""Astro DevAish All-in-One Standalone Engine for Gemini Gems (Zero External Dependencies Required!).

Version: 3.2.0 (Includes Shastric Career & 12-Role Fit Engine — astrodevaish-career)
Contains:
  1. Complete Classical Vedic Jyotish Engine (Parashari, Jaimini, KP, D1-D60, Shadbala, Avasthas, Mangal/Kaal Sarp/Full Natal Dosha Suite, Strict Couple Matching + Papasamya + D1/D9 Integrity Audit, 337 SAV/BAV, Ratna-Vigyan & Upayas)
  2. Complete 12-Pillar Vedic Anka-Jyotish (Numerology) Engine + Mobile Number Audit
  3. Complete Vedic Daily Panchang & Muhurta Engine (Upper-limb Sunrise/Sunset, Amavasya-based Lunar Masa + Adhika/Kshaya, Bhadra Vaas, Panchaka, Sarvartha Siddhi)
  4. Complete Shastric Career & 12-Role Fit Engine (D1 + D10 Dasamsha + BPHS Ch. 10 10L-D9 + Jaimini AmK/Karakamsha/A10 + Shadbala + SAV + 5-Yr Dasha + Job vs Business + Burnout Traps)

Usage:
  python3 astro_devaish_gem.py --name "Devendra" --dob 1995-12-15 --tob 14:55 --lat 26.8467 --lon 80.9462 --place "Lucknow"
  python3 astro_devaish_gem.py --career --name "Devendra" --dob 1995-12-15 --tob 14:55 --lat 26.8467 --lon 80.9462 --place "Lucknow"
  python3 astro_devaish_gem.py --panchang --at 2026-12-22 --lat 26.8467 --lon 80.9462 --place "Lucknow"
  python3 astro_devaish_gem.py --match --bride bride.json --groom groom.json
"""
import argparse
import json
import sys
import types
from datetime import datetime

numerology = types.ModuleType("numerology")
_NUM_SRC = """
#!/usr/bin/env python3
\"\"\"Authentic Indian Vedic Anka-Jyotish & Comparative Numerology Engine (Astro DevAish Edition).

Implements all 12 Vedic Anka-Jyotish upgrades:
  1. Navagraha Graha-Anka Mapping (1=Surya..9=Mangala) & Compound Birth-Date Sub-Personalities (10-31)
  2. Sunrise Mulank Rule (Surya Siddhanta Savana Dina: pre-sunrise births flagged with Vedic vs Civil Mulank)
  3. Bhagyank (Conductor / Destiny) 3-cycle reduction + Master/Karmic Debt tags + Age-35 Transition Rule
  4. All 81 Driver-Conductor (Mulank-Bhagyank) Combinations & Bridge Number (|M - B|)
  5. Friendly, Neutral & Anti (Enemy) Numbers Table (Mulank, Bhagyank & Combined Intersection)
  6. Century-Free Vedic Surya Grid (3-1-9 / 6-7-5 / 2-8-4) without century digits + Dasha overlay
  7. 37 Vedic Anka-Jyotish Grid Yogas (8 Primary 3-Number Planes + 29 Classical Graha-Anka Yogas)
  8. 45-Year Vedic Mahadasha & Antardasha Cycle (Sun 1y..Mars 9y) + Weekday-Linked Annual Dasha (Varshaphal)
  9. First Name vs Full Name Audit with Complete 10-52 Chaldean Compound Dictionary
 10. Lo Shu Grid (4-9-2 / 3-5-7 / 8-1-6) with 1x/2x/3x/4x+ Over-Repetition Diagnostics & Remedies
 11. Katapayadi Sankhya (Sanskrit Phonetic Encoding) & Svara Shastra / Avakahada 108-Pada Nama-Akshara
 12. Pythagorean Core (Expression/Soul Urge/Personality), 4 Pinnacles/Challenges, Kua, Personal Years/Months
     + Optional Natal Chart Graha-Anka Cross-Verification (--chart-json)

Usage:
  python3 numerology.py --name "Chandan Singh Bisht" --dob 1995-08-26 [--tob 22:35] [--sunrise 05:56] [--gender male] [--chart-json chart.json]
\"\"\"
import argparse
import json
import math
from datetime import date, datetime, timedelta

# ---------------------------------------------------------------------------
# 1. NAVAGRAHA GRAHA-ANKA MAPPING & PLANETARY FRIENDSHIP TABLE
# ---------------------------------------------------------------------------
RULER = {
    1: "Sun",
    2: "Moon",
    3: "Jupiter",
    4: "Rahu",
    5: "Mercury",
    6: "Venus",
    7: "Ketu",
    8: "Saturn",
    9: "Mars",
}

RULER_HI = {
    1: "सूर्य (Surya)",
    2: "चंद्र (Chandra)",
    3: "गुरु / बृहस्पति (Guru)",
    4: "राहु (Rahu)",
    5: "बुध (Budha)",
    6: "शुक्र (Shukra)",
    7: "केतु (Ketu)",
    8: "शनि (Shani)",
    9: "मंगल (Mangala)",
}

GRAHA_PROFILE = {
    1: {
        "sanskrit": "Surya (सूर्य)",
        "tatva": "Agni (Fire)",
        "guna": "Sattva",
        "varna": "Kshatriya (Royal)",
        "direction": "East (पूर्व)",
        "archetype_en": "Sovereign Authority, Leadership, Initiative, Independent Will",
        "archetype_hi": "नेतृत्व, आत्मबल, स्वाभिमान, प्रशासनिक क्षमता और स्वतंत्र निर्णय",
    },
    2: {
        "sanskrit": "Chandra (चंद्र)",
        "tatva": "Jala (Water)",
        "guna": "Sattva",
        "varna": "Vaishya (Nurturing)",
        "direction": "North-West (वायव्य)",
        "archetype_en": "Emotional Intelligence, Adaptability, Empathy, Public Connection",
        "archetype_hi": "संवेदनशीलता, कल्पनाशीलता, जन-संपर्क, मातृत्व और मानसिक लचीलापन",
    },
    3: {
        "sanskrit": "Guru / Brihaspati (गुरु)",
        "tatva": "Akasha (Ether)",
        "guna": "Sattva",
        "varna": "Brahmana (Sage/Advisor)",
        "direction": "North-East (ईशान)",
        "archetype_en": "Dharma, Wisdom, Teaching, Expansion, Ethical Counsel",
        "archetype_hi": "ज्ञान, धर्म, शिक्षण, परामर्श, नैतिक अनुशासन और दूरदर्शिता",
    },
    4: {
        "sanskrit": "Rahu (राहु)",
        "tatva": "Vayu/Chhaya (Air/Shadow)",
        "guna": "Tamas",
        "varna": "Out-of-Box / Reformer",
        "direction": "South-West (नैऋत्य)",
        "archetype_en": "Unconventional Innovation, Systems Engineering, Disruption, Foreign Reach",
        "archetype_hi": "तकनीकी नवाचार, लीक से हटकर सोच, आकस्मिक परिवर्तन और व्यावहारिक तर्क",
    },
    5: {
        "sanskrit": "Budha (बुध)",
        "tatva": "Prithvi (Earth)",
        "guna": "Rajas",
        "varna": "Vaishya (Commerce/Intellect)",
        "direction": "North (उत्तर)",
        "archetype_en": "Analytical Intelligence, Commerce, Communication, Agility, Balance",
        "archetype_hi": "बुद्धि, व्यापार कौशल, वाक्पटुता, गणना और त्वरित अनुकूलन",
    },
    6: {
        "sanskrit": "Shukra (शुक्र)",
        "tatva": "Jala (Water)",
        "guna": "Rajas",
        "varna": "Brahmana (Art/Diplomacy)",
        "direction": "South-East (आग्नेय)",
        "archetype_en": "Harmony, Aesthetics, Prosperity, Diplomacy, Family Devotion",
        "archetype_hi": "सौंदर्य, कला, भौतिक सुख-सुविधा, कूटनीति और पारिवारिक सामंजस्य",
    },
    7: {
        "sanskrit": "Ketu (केतु)",
        "tatva": "Agni/Chhaya (Mystic Fire)",
        "guna": "Tamas/Moksha",
        "varna": "Tapasvi (Researcher/Seeker)",
        "direction": "North-East / Zenith",
        "archetype_en": "Deep Research, Intuition, Detachment, Root-Cause Diagnostics, Spirituality",
        "archetype_hi": "गहन शोध, अंतर्ज्ञान, आध्यात्मिकता, सूक्ष्म विश्लेषण और वैराग्य",
    },
    8: {
        "sanskrit": "Shani (शनि)",
        "tatva": "Vayu (Air)",
        "guna": "Tamas",
        "varna": "Sevaka / Nyayadhisha (Judge/Builder)",
        "direction": "West (पश्चिम)",
        "archetype_en": "Karmic Justice, Endurance, Long-Term Architecture, Discipline, Realism",
        "archetype_hi": "कर्मफल, न्याय, धैर्य, दीर्घकालिक संघर्ष से स्थायी सफलता और अनुशासन",
    },
    9: {
        "sanskrit": "Mangala (मंगल)",
        "tatva": "Agni (Fire)",
        "guna": "Tamas/Kshatra",
        "varna": "Kshatriya (Commander)",
        "direction": "South (दक्षिण)",
        "archetype_en": "Courage, Execution, Protection, High Energy, Decisive Action",
        "archetype_hi": "साहस, पराक्रम, त्वरित क्रियान्वयन, नेतृत्व और संकट में अडिग ऊर्जा",
    },
}

# Friendly, Neutral, and Anti (Enemy) Numbers in Vedic Anka-Jyotish
NUMBER_RELATIONS = {
    1: {"friendly": [1, 2, 3, 5, 9], "neutral": [4, 7], "anti": [6, 8]},
    2: {"friendly": [1, 2, 3, 5], "neutral": [6, 7, 9], "anti": [4, 8]},
    3: {"friendly": [1, 2, 3, 5, 9], "neutral": [4, 7, 8], "anti": [6]},
    4: {"friendly": [1, 5, 6, 7, 8], "neutral": [3], "anti": [2, 4, 9]},
    5: {"friendly": [1, 2, 3, 5, 6], "neutral": [4, 7, 8, 9], "anti": []},
    6: {"friendly": [4, 5, 6, 7, 8], "neutral": [2, 9], "anti": [1, 3]},
    7: {"friendly": [1, 2, 3, 4, 5, 6], "neutral": [7, 8, 9], "anti": []},
    8: {"friendly": [4, 5, 6, 7, 8], "neutral": [3], "anti": [1, 2, 9]},
    9: {"friendly": [1, 2, 3, 5, 9], "neutral": [6, 7], "anti": [4, 8]},
}

# ---------------------------------------------------------------------------
# 2. COMPOUND BIRTH-DATE SUB-PERSONALITIES (DAYS 1 TO 31)
# ---------------------------------------------------------------------------
BIRTH_DAY_SUBPERSONALITIES = {
    1: {"mulank": 1, "title": "Pure Solar Pioneer (शुद्ध सूर्य नेतृत्व)", "blend": "1 (Sun)", "note_hi": "स्वतंत्र इच्छाशक्ति, सीधा नेतृत्व और किसी के अधीन न झुकने वाला स्वभाव।", "note_en": "Direct, unmediated solar authority; pioneering independence and strong personal identity."},
    2: {"mulank": 2, "title": "Pure Lunar Mirror (शुद्ध चंद्र संवेदनशीलता)", "blend": "2 (Moon)", "note_hi": "कोमल हृदय, सहयोगी स्वभाव, भावनात्मक गहराई और कलात्मक अभिरुचि।", "note_en": "Gentle, cooperative, emotionally perceptive, needs harmony and supportive environment."},
    3: {"mulank": 3, "title": "Pure Brihaspati Counselor (शुद्ध गुरु ज्ञान)", "blend": "3 (Jupiter)", "note_hi": "स्वाभाविक शिक्षक, अनुशासित, ज्ञान-प्रिय और सिद्धांतवादी मार्गदर्शक।", "note_en": "Orthodox wisdom, ethical ambition, structured expansion, natural teacher and advisor."},
    4: {"mulank": 4, "title": "Pure Rahu Rebel-Builder (शुद्ध राहु सुधारक)", "blend": "4 (Rahu)", "note_hi": "व्यावहारिक, लीक से हटकर सोचने वाला, सिस्टम और तकनीक में दक्ष।", "note_en": "Unconventional builder, challenges status quo, practical problem-solver with sudden shifts."},
    5: {"mulank": 5, "title": "Pure Budha Strategist (शुद्ध बुध बुद्धि)", "blend": "5 (Mercury)", "note_hi": "तीव्र गणना, व्यापारिक समझ, संवाद कौशल और त्वरित निर्णय क्षमता।", "note_en": "Quick-witted communicator, versatile, commercial acumen and mental agility."},
    6: {"mulank": 6, "title": "Pure Shukra Harmonizer (शुद्ध शुक्र आकर्षण)", "blend": "6 (Venus)", "note_hi": "सौंदर्य-प्रिय, परिवार-केंद्रित, आकर्षक व्यक्तित्व और संसाधन-संपन्न।", "note_en": "Magnetism, aesthetic taste, relational warmth, caregiving and material comfort."},
    7: {"mulank": 7, "title": "Pure Ketu Seeker (शुद्ध केतु अन्वेषक)", "blend": "7 (Ketu)", "note_hi": "अंतर्मुखी शोधकर्ता, गहन अंतर्ज्ञान, आध्यात्मिक और सत्य का खोजी।", "note_en": "Introspective philosopher, strong intuition, analytical depth and detachment from superficiality."},
    8: {"mulank": 8, "title": "Pure Shani Architect (शुद्ध शनि कर्मयोगी)", "blend": "8 (Saturn)", "note_hi": "गंभीर, न्यायप्रिय, कठिन परिश्रम से स्थायी साम्राज्य खड़ा करने वाला।", "note_en": "Deep sense of duty, slow-burn endurance, institutional builder, tested early by responsibility."},
    9: {"mulank": 9, "title": "Pure Mangala Commander (शुद्ध मंगल सेनापति)", "blend": "9 (Mars)", "note_hi": "साहसी, स्पष्टवादी, संकट में आगे बढ़कर रक्षा करने वाला कर्मठ व्यक्तित्व।", "note_en": "Fearless action, protective discipline, humanitarian drive and high physical/mental stamina."},
    10: {"mulank": 1, "title": "Amplified Solar Wheel (1+0 -> 1: चक्रवर्ती सूर्य)", "blend": "1 (Sun) + 0 (Infinite Potential)", "note_hi": "1 की तुलना में अधिक लचीला और भाग्यशाली नेतृत्व; उतार-चढ़ाव के बाद उच्च पद।", "note_en": "Softer yet wider reach than Day 1; cyclic rise to prominence through self-reliance."},
    11: {"mulank": 2, "title": "Master Intuitive Dynamo (1+1 -> 2: मास्टर अंतर्ज्ञान)", "blend": "1 (Sun) + 1 (Sun) -> 2 (Moon) [Master 11]", "note_hi": "दो सूर्यों की ऊर्जा से बना चंद्रमा: तीव्र अंतर्ज्ञान, पर भीतर द्वंद्व या बेचैनी से बचना आवश्यक।", "note_en": "Master number 11: double Sun feeding Moon gives electric intuition, visionary insight, and high sensitivity."},
    12: {"mulank": 3, "title": "Solar-Lunar Guru (1+2 -> 3: सृजनात्मक गुरु)", "blend": "1 (Sun) + 2 (Moon) -> 3 (Jupiter)", "note_hi": "नेतृत्व (1) और संवेदना (2) के मेल से बना ज्ञान (3); दूसरों के लिए त्याग करने की प्रवृत्ति से संतुलन रखें।", "note_en": "Blends initiative (1) and empathy (2) into wisdom (3); must avoid sacrificing own goals for others' plans."},
    13: {"mulank": 4, "title": "Karmic Transformer (1+3 -> 4: कर्म-रूपांतरण राहु)", "blend": "1 (Sun) + 3 (Jupiter) -> 4 (Rahu) [Karmic 13/4]", "note_hi": "सूर्य और गुरु के अनुशासन से नियंत्रित राहु; कड़ी मेहनत और ढांचागत बदलाव से बड़ी सफलता।", "note_en": "Karmic 13/4: Sun+Jupiter discipline channels Rahu into methodical engineering and transformative rebuilding."},
    14: {"mulank": 5, "title": "Dynamic Reformer-Merchant (1+4 -> 5: गतिशील बुध)", "blend": "1 (Sun) + 4 (Rahu) -> 5 (Mercury) [Karmic 14/5]", "note_hi": "मीडिया, तकनीक, जन-संपर्क और व्यापार में तीव्र गति; जोखिम और आवेग पर नियंत्रण आवश्यक।", "note_en": "Karmic 14/5: High-speed adaptability in tech, media, and trade; thrives through moderation and grounding."},
    15: {"mulank": 6, "title": "Alchemical Magnet (1+5 -> 6: वाक्-सिद्ध शुक्र)", "blend": "1 (Sun) + 5 (Mercury) -> 6 (Venus)", "note_hi": "सूर्य के तेज और बुध की बुद्धि से युक्त शुक्र; वाणी, कला, प्रबंधन और धन-आकर्षण में अत्यंत शुभ।", "note_en": "Sun+Mercury producing Venus: persuasive charisma, financial resourcefulness, and artistic/executive talent."},
    16: {"mulank": 7, "title": "Awakened Mystic Analyst (1+6 -> 7: आत्म-जागृति केतु)", "blend": "1 (Sun) + 6 (Venus) -> 7 (Ketu) [Karmic 16/7]", "note_hi": "अहं (1) और भोग (6) के पार जाकर गूढ़ सत्य (7) को समझने वाला; शोध व आध्यात्मिक अंतर्दृष्टि में श्रेष्ठ।", "note_en": "Karmic 16/7: Ego (1) and attachment (6) refined into deep spiritual and technical insight (7)."},
    17: {"mulank": 8, "title": "Mystic Star of Saturn (1+7 -> 8: आध्यात्मिक-राजयोग शनि)", "blend": "1 (Sun) + 7 (Ketu) -> 8 (Saturn)", "note_hi": "8 के समूह में सबसे सौम्य व अंतर्ज्ञानी; प्रारंभिक संघर्ष के बाद स्थायी नाम और उच्च अधिकार।", "note_en": "Most spiritually protected 8: Sun (1) + Ketu (7) give integrity, research depth, and lasting legacy."},
    18: {"mulank": 9, "title": "Dharma-Sangharsha Warrior (1+8 -> 9: संघर्ष-विजयी मंगल)", "blend": "1 (Sun) + 8 (Saturn) -> 9 (Mars)", "note_hi": "सूर्य (1) और शनि (8) के घर्षण से निकला मंगल (9); व्यवस्थागत चुनौतियों को जीतकर नेतृत्व स्थापित करता है।", "note_en": "Sun (1) + Saturn (8) forging Mars (9): forged through institutional friction, excels in law, defense, and reform."},
    19: {"mulank": 1, "title": "Sovereign Karmic Sun (1+9 -> 10 -> 1: राज-तेज सूर्य)", "blend": "1 (Sun) + 9 (Mars) -> 1 (Sun) [Karmic 19/1]", "note_hi": "सूर्य और मंगल का द्विगुणित अग्नि-तेज; उच्च आत्मनिर्भरता, सम्मान और साहसिक नेतृत्व।", "note_en": "Sun (1) + Mars (9) -> 1: commanding royal fire; achieves honour when power is used with humility."},
    20: {"mulank": 2, "title": "Awakened Counselor Moon (2+0 -> 2: भावनात्मक जागृति)", "blend": "2 (Moon) + 0", "note_hi": "शांत कूटनीति, परामर्श और सामूहिक कार्यों में सफलता; जीवन के मध्य भाग में विशेष उन्नति।", "note_en": "Peacemaker and intuitive coordinator; blossoms through collaborative and advisory roles."},
    21: {"mulank": 3, "title": "Crowned Jupiterian Achiever (2+1 -> 3: राजमुकुट गुरु)", "blend": "2 (Moon) + 1 (Sun) -> 3 (Jupiter)", "note_hi": "संवेदना (2) के बाद नेतृत्व (1) से बना गुरु (3); शिक्षा, प्रबंधन और सम्मान प्राप्ति के लिए अत्यंत शुभ।", "note_en": "Harmonious blend of adaptability (2) and ambition (1) culminating in Jupiterian honour (3)."},
    22: {"mulank": 4, "title": "Master Architect (2+2 -> 4: मास्टर निर्माता)", "blend": "2 (Moon) + 2 (Moon) -> 4 (Rahu) [Master 22]", "note_hi": "कल्पना (2+2) को ठोस धरातल (4) पर उतारने की क्षमता; भ्रम से बचकर व्यावहारिक रहने पर बड़ी उपलब्धि।", "note_en": "Master number 22: turns visionary intuition into large-scale practical structures when grounded."},
    23: {"mulank": 5, "title": "Royal Star of Mercury (2+3 -> 5: राज-कृपा बुध)", "blend": "2 (Moon) + 3 (Jupiter) -> 5 (Mercury)", "note_hi": "चंद्रमा और गुरु (गजकेसरी) के योग से बना बुध; उच्च अधिकारियों का सहयोग, तीक्ष्ण बुद्धि और व्यावसायिक उन्नति।", "note_en": "Moon (2) + Jupiter (3) -> Mercury (5): favored by mentors and authority; exceptional professional versatility."},
    24: {"mulank": 6, "title": "Fortunate Patron Venus (2+4 -> 6: सौभाग्यशाली शुक्र)", "blend": "2 (Moon) + 4 (Rahu) -> 6 (Venus)", "note_hi": "परिवार, कला, प्रशासन और आर्थिक उन्नति में वरिष्ठों व विपरीत लिंग से विशेष सहयोग।", "note_en": "Magnetic and diplomatic 6; attracts institutional backing, domestic prosperity, and executive grace."},
    25: {"mulank": 7, "title": "Experiential Sage Ketu (2+5 -> 7: अनुभव-सिद्ध केतु)", "blend": "2 (Moon) + 5 (Mercury) -> 7 (Ketu)", "note_hi": "चंद्रमा की संवेदना और बुध के तर्क से परिपक्व केतु; जीवन के प्रत्यक्ष अनुभवों से उच्च विवेक और विशेषज्ञता।", "note_en": "Moon (2) + Mercury (5) -> Ketu (7): discernment forged through lived experience; diagnostic and research mastery."},
    26: {"mulank": 8, "title": "Karmic Diplomat-Realist (2+6 -> 8: भावनात्मक-व्यावहारिक शनि)", "blend": "2 (Moon) + 6 (Venus) -> 8 (Saturn)", "note_hi": "भीतर से संवेदनशील (2) और परिवार-निष्ठ (6), पर बाहर से शनि (8) का कठोर कर्तव्य-भार। साझेदारी और धन लेन-देन में लिखित स्पष्टता रखें; 35 वर्ष बाद बड़ी स्थिरता।", "note_en": "Moon (2) + Venus (6) -> Saturn (8): inwardly caring and aesthetic, outwardly carrying heavy karmic duty; requires due diligence in partnerships and finances."},
    27: {"mulank": 9, "title": "Spiritual Sceptre Mars (2+7 -> 9: विवेकशील मंगल)", "blend": "2 (Moon) + 7 (Ketu) -> 9 (Mars)", "note_hi": "अंतर्ज्ञान (2+7) से संचालित मंगल (9); केवल बल नहीं बल्कि सूक्ष्म रणनीति और नैतिक साहस से विजय।", "note_en": "Moon (2) + Ketu (7) -> Mars (9): intuitive commander; combines perceptive wisdom with decisive courage."},
    28: {"mulank": 1, "title": "Tested Sovereign Sun (2+8 -> 10 -> 1: संघर्ष-तपा सूर्य)", "blend": "2 (Moon) + 8 (Saturn) -> 1 (Sun)", "note_hi": "चंद्रमा (2) और शनि (8) के अनुभवों से तपा हुआ सूर्य (1); दूसरों पर अंध-विश्वास न कर स्वयं के नियंत्रण से बड़ी सफलता।", "note_en": "Moon (2) + Saturn (8) -> Sun (1): resilient leader who learns to rely on self-governance and legal foresight."},
    29: {"mulank": 2, "title": "Intense Karmic Moon (2+9 -> 11 -> 2: ऊर्जावान चंद्र)", "blend": "2 (Moon) + 9 (Mars) -> 11 -> 2 (Moon)", "note_hi": "चंद्रमा (2) और मंगल (9) के लक्ष्मी-योग से युक्त पर भावनात्मक उतार-चढ़ाव वाला; स्पष्ट लक्ष्य रखने पर असाधारण सफलता।", "note_en": "Moon (2) + Mars (9) -> 11/2: passionate emotional drive; requires calm emotional anchoring to harness Master-11 intuition."},
    30: {"mulank": 3, "title": "Focused Sage Jupiter (3+0 -> 3: एकाग्र बृहस्पति)", "blend": "3 (Jupiter) + 0", "note_hi": "उच्च बौद्धिक क्षमता, शिक्षा, लेखन और नीति-निर्माण में स्वतंत्र पहचान।", "note_en": "High mental command and philosophical clarity; excels in advisory, academic, and strategic spheres."},
    31: {"mulank": 4, "title": "Self-Contained Specialist (3+1 -> 4: स्वावलंबी विशेषज्ञ राहु)", "blend": "3 (Jupiter) + 1 (Sun) -> 4 (Rahu)", "note_hi": "गुरु (3) के ज्ञान और सूर्य (1) के आत्मबल से युक्त राहु (4); अपनी अलग तकनीकी या प्रशासनिक राह खुद बनाने वाला।", "note_en": "Jupiter (3) + Sun (1) -> Rahu (4): independent technical/institutional specialist who builds enduring original systems."},
}

# ---------------------------------------------------------------------------
# 3. COMPLETE 81 DRIVER-CONDUCTOR (MULANK-BHAGYANK) COMBINATIONS
# ---------------------------------------------------------------------------
# Ratings (out of 5.0) and classical synergy notes for all 81 (M, B) pairs
DRIVER_CONDUCTOR_RATINGS = {
    (1, 1): (4.5, "Double Solar Command (द्विगुणित सूर्य तेज)", "उच्च नेतृत्व, स्वतंत्र पहचान और प्रशासनिक प्रभुत्व; अहं के टकराव से बचें।"),
    (1, 2): (4.0, "Raja-Rani Harmony (सूर्य-चंद्र संतुलन)", "नेतृत्व (1) और भावनात्मक समझ (2) का सुंदर मेल; जन-संपर्क व प्रबंधन में श्रेष्ठ।"),
    (1, 3): (4.5, "Surya-Guru Rajayoga (सूर्य-गुरु धर्म-राजयोग)", "अधिकार और ज्ञान का श्रेष्ठ संगम; शिक्षा, प्रशासन, नीति और परामर्श में उच्च सम्मान।"),
    (1, 4): (3.5, "Solar-Rahu Political/Tech Drive (सूर्य-राहु नवाचार योग)", "परंपरा और आधुनिक तकनीक का मेल; अचानक उतार-चढ़ाव के बाद विशिष्ट पहचान।"),
    (1, 5): (5.0, "Budhaditya Commercial Apex (बुधादित्य व्यापार-प्रशासन योग)", "नेतृत्व और तीव्र बुद्धि का सर्वोच्च योग; वित्त, व्यवसाय और उच्च पद में अत्यंत सफल।"),
    (1, 6): (3.0, "Royal-Aesthetic Tension (सूर्य-शुक्र स्वाभिमान-सौंदर्य द्वंद्व)", "अनुशासन (1) और विलासिता/कला (6) में संतुलन आवश्यक; रिश्तों में लचीलापन रखें।"),
    (1, 7): (4.0, "Solar-Mystic Research Authority (सूर्य-केतु शोध-नेतृत्व)", "बाहरी नेतृत्व और भीतरी अंतर्ज्ञान का संगम; तकनीकी शोध व गुप्त रणनीति में दक्ष।"),
    (1, 8): (2.0, "Surya-Shani Karmic Friction (सूर्य-शनि पिता-पुत्र संघर्ष योग)", "अधिकार (1) और कठोर कर्म-परीक्षा (8) का टकराव; धैर्य, पारदर्शिता और 35 वर्ष बाद बड़ी परिपक्वता।"),
    (1, 9): (5.0, "Surya-Mangal Commander Crest (सूर्य-मंगल सेनापति राजयोग)", "अदम्य साहस, प्रशासनिक शक्ति और निर्णायक क्रियान्वयन; रक्षा, प्रबंधन व उद्यम में शीर्ष।"),

    (2, 1): (4.5, "Lunar-Solar Ascent (चंद्र-सूर्य उन्नति योग)", "सहयोगी स्वभाव (2) से शुरू होकर मजबूत नेतृत्व (1) तक की यात्रा; वरिष्ठों का पूर्ण सहयोग।"),
    (2, 2): (3.0, "Double Lunar Sensitivity (द्विगुणित चंद्र संवेदना)", "उच्च कल्पनाशीलता और सहानुभूति, पर अति-सोच (overthinking) व मूड-स्विंग से बचाव आवश्यक।"),
    (2, 3): (4.0, "Gajakesari Wisdom Flow (चंद्र-गुरु गजकेसरी अंक-योग)", "संवेदना और ज्ञान का शुभ संगम; शिक्षण, परामर्श, वित्त और सामाजिक प्रतिष्ठा में उन्नति।"),
    (2, 4): (2.0, "Chandra-Rahu Grahan Tension (चंद्र-राहु मानसिक द्वंद्व योग)", "कल्पना (2) और भ्रम/अचानक बदलाव (4) का घर्षण; लिखित योजना और मानसिक ग्राउंडिंग अनिवार्य।"),
    (2, 5): (4.5, "Lunar-Mercurial Financial Grace (चंद्र-बुध वाणिज्य-चातुर्य योग)", "भावनात्मक समझ और व्यापारिक बुद्धि का श्रेष्ठ मेल; बैंकिंग, संचार व व्यापार में लाभ।"),
    (2, 6): (4.0, "Rasa-Saundarya Harmony (चंद्र-शुक्र कला-सौभाग्य योग)", "कला, आतिथ्य, परिवार और सौंदर्य के क्षेत्रों में सहज आकर्षण व सुख-समृद्धि।"),
    (2, 7): (3.5, "Mirrored Intuition (चंद्र-केतु अंतर्ज्ञान-शोध योग)", "तीव्र छठी इंद्री (6th sense) और सूक्ष्म विश्लेषण; भावनात्मक अलगाव के बजाय ध्यान व शोध में ऊर्जा लगाएं।"),
    (2, 8): (2.0, "Chandra-Shani Vish-Tapasya (चंद्र-शनि भावनात्मक-कर्म परीक्षा)", "कोमल मन (2) पर शनि (8) के कठोर यथार्थ का भार; भावनात्मक निर्णयों के बजाय अनुशासन से काम लें।"),
    (2, 9): (4.0, "Chandra-Mangal Lakshmi Drive (चंद्र-मंगल लक्ष्मी-साहस योग)", "संवेदना के साथ साहसिक कर्म; संपत्ति, प्रबंधन और सामाजिक कार्यों में प्रगति।"),

    (3, 1): (4.5, "Guru-Aditya Sovereign Counsel (गुरु-सूर्य राज-परामर्श योग)", "ज्ञान (3) से अधिकार (1) की प्राप्ति; उच्च प्रशासनिक, शैक्षणिक और नेतृत्व पदों में सफलता।"),
    (3, 2): (4.0, "Sage-Nurturer Balance (गुरु-चंद्र ज्ञान-करुणा योग)", "परामर्श, जन-कल्याण, शिक्षा और शांत नेतृत्व से स्थायी सम्मान।"),
    (3, 3): (4.0, "Double Brihaspati Orthodoxy (द्विगुणित गुरु विद्वत्ता)", "गहन ज्ञान, नैतिकता और शिक्षण क्षमता; व्यवहार में लचीलापन रखने से और बड़ी उन्नति।"),
    (3, 4): (3.0, "Guru-Rahu Chandal-Reform (गुरु-राहु परंपरा बनाम नवाचार)", "शास्त्रीय ज्ञान (3) को आधुनिक तकनीक (4) से जोड़ने पर विशेष सफलता; शॉर्टकट से बचें।"),
    (3, 5): (4.5, "Guru-Budha Saraswati-Vyapara (गुरु-बुध ज्ञान-वाणिज्य योग)", "गंभीर ज्ञान और व्यावहारिक संचार का उत्तम मेल; वित्त, कानून, आईटी व प्रबंधन में श्रेष्ठ।"),
    (3, 6): (2.5, "Deva-Daitya Guru Tension (गुरु-शुक्र सिद्धांत-भोग द्वंद्व)", "आदर्शवाद (3) और भौतिक आकर्षण (6) के बीच खिंचाव; वैवाहिक व वित्तीय संतुलन पर ध्यान दें।"),
    (3, 7): (4.5, "Guru-Ketu Moksha-Jnana Crest (गुरु-केतु उच्च शोध-प्रज्ञा योग)", "ज्ञान और अंतर्ज्ञान का सर्वोच्च संगम; गहन शोध, दर्शन, डेटा-साइंस और आध्यात्मिकता में शीर्ष।"),
    (3, 8): (3.5, "Dharma-Karma Judge (गुरु-शनि न्याय-व्यवस्था योग)", "नीति (3) और न्याय/परिश्रम (8) का गंभीर मेल; कानून, प्रशासन व दीर्घकालिक प्रोजेक्ट्स में स्थिरता।"),
    (3, 9): (5.0, "Guru-Mangal Dharma-Parakrama (गुरु-मंगल धर्म-पराक्रम राजयोग)", "ज्ञान और साहस का अजेय संगम; उच्च नेतृत्व, रणनीति और राष्ट्र/संस्थान निर्माण में सफलता।"),

    (4, 1): (4.0, "Rebel-to-Ruler Ascent (राहु-सूर्य व्यवस्था-निर्माण योग)", "लीक से हटकर तकनीकी/व्यावहारिक कौशल (4) जो आगे चलकर शीर्ष नेतृत्व (1) दिलाता है।"),
    (4, 2): (2.5, "Structure-Emotion Friction (राहु-चंद्र तर्क बनाम भावना)", "तर्कशील दिमाग (4) और संवेदनशील भाग्य (2); मानसिक चिंता छोड़कर नियमित दिनचर्या अपनाएं।"),
    (4, 3): (3.5, "Tech-Wisdom Integration (राहु-गुरु नवाचार-ज्ञान योग)", "आधुनिक कौशल (4) को नैतिक मार्गदर्शन (3) मिलने से करियर में स्थिर उन्नति।"),
    (4, 4): (2.5, "Double Rahu Disruption (द्विगुणित राहु अति-संघर्ष/नवाचार)", "अत्यधिक विद्रोही या आकस्मिक उतार-चढ़ाव; कठोर अनुशासन और पूर्ण पारदर्शिता से ही स्थिरता।"),
    (4, 5): (4.5, "Rahu-Budha Tech-Commerce Dynamo (राहु-बुध डिजिटल-व्यापार योग)", "तकनीक, कोडिंग, ट्रेडिंग, मीडिया और आधुनिक व्यवसाय में तीव्र सफलता।"),
    (4, 6): (4.5, "Rahu-Shukra Glamour & Wealth (राहु-शुक्र आधुनिक ऐश्वर्य योग)", "डिजाइन, मीडिया, विलासिता, सिनेमा और कॉर्पोरेट क्षेत्र में बड़ा भौतिक लाभ।"),
    (4, 7): (4.0, "Rahu-Ketu Axis Mastery (राहु-केतु गूढ़-तकनीकी सिद्धि)", "नेटवर्किंग (4) और डीप-रिसर्च (7) का अनूठा मेल; साइबर, ऑकल्ट व डायग्नोस्टिक्स में श्रेष्ठ।"),
    (4, 8): (2.0, "Rahu-Shani Shrapit-Engineering (राहु-शनि कठोर कर्म-संघर्ष योग)", "अत्यधिक परिश्रम और विलंब के बाद ही परिणाम; शॉर्टकट या क्रोध से बचें, तकनीकी/कानूनी अनुशासन रखें।"),
    (4, 9): (2.5, "Rahu-Mangal Angaraka Surge (राहु-मंगल आक्रामक-उद्यम योग)", "उच्च ऊर्जा और जोखिम लेने की प्रवृत्ति; जल्दबाजी व विवाद से बचकर ऊर्जा को इंजीनियरिंग/रक्षा में लगाएं।"),

    (5, 1): (5.0, "Mercurial-Solar Executive Crest (बुध-सूर्य राज-वाणिज्य योग)", "तीव्र बुद्धि (5) से शीर्ष अधिकार (1) की प्राप्ति; कॉर्पोरेट, प्रशासन व उद्यम में सर्वोच्च सफलता।"),
    (5, 2): (4.0, "Adaptive Diplomat (बुध-चंद्र संवाद-सौम्यता योग)", "व्यापारिक समझ और भावनात्मक जुड़ाव; जन-संपर्क, परामर्श व तरल धन प्रवाह में शुभ।"),
    (5, 3): (4.5, "Intellect-Wisdom Synergy (बुध-गुरु विद्वान-प्रबंधक योग)", "तर्क (5) और दूरदर्शिता (3) का संगम; शिक्षा, परामर्श, वित्त और नेतृत्व में निरंतर प्रगति।"),
    (5, 4): (4.0, "Agile Systems Architect (बुध-राहु स्मार्ट-टेक योग)", "पारंपरिक व्यापार को आधुनिक तकनीक से जोड़ने में माहिर।"),
    (5, 5): (4.5, "Double Mercury Velocity (द्विगुणित बुध तीव्र-बुद्धि योग)", "असाधारण मानसिक गति, बहुमुखी प्रतिभा और व्यापारिक सफलता; एक समय में एक लक्ष्य पर टिके रहें।"),
    (5, 6): (5.0, "Budha-Shukra Lakshmi-Kala Apex (बुध-शुक्र महालक्ष्मी-वाणिज्य योग)", "बुद्धि और सौभाग्य का अत्यंत शुभ संगम; धन, कला, कॉर्पोरेट और सुख-सुविधाओं में सहज उन्नति।"),
    (5, 7): (4.0, "Analytical Mystic (बुध-केतु डेटा-अंतर्ज्ञान योग)", "तर्क और अंतर्ज्ञान का मेल; अनुसंधान, लेखन, ऑडिट और विशेषज्ञता वाले क्षेत्रों में श्रेष्ठ।"),
    (5, 8): (3.5, "Pragmatic Institution Builder (बुध-शनि कॉर्पोरेट-संरचना योग)", "बुद्धि (5) और दीर्घकालिक धैर्य (8) का समन्वय; रियल-एस्टेट, वित्त व उद्योग में स्थायी लाभ।"),
    (5, 9): (4.0, "Tarka-Parakrama Strategist (बुध-मंगल रणनीतिक-साहस योग)", "तेज दिमाग और त्वरित एक्शन; प्रतिस्पर्धा, खेल, सर्जरी, इंजीनियरिंग व व्यापार में विजय।"),

    (6, 1): (3.5, "Diplomat-Leader Balance (शुक्र-सूर्य आकर्षण-अधिकार योग)", "कूटनीति (6) के माध्यम से नेतृत्व (1) तक पहुंच; रचनात्मक प्रबंधन में सफलता।"),
    (6, 2): (4.0, "Venus-Moon Harmony (शुक्र-चंद्र माधुर्य-सौभाग्य योग)", "पारिवारिक सुख, कलात्मकता, आतिथ्य और सामाजिक लोकप्रियता में शुभ।"),
    (6, 3): (3.0, "Aesthetic-Ethical Bridge (शुक्र-गुरु भौतिक-आध्यात्मिक संतुलन)", "भौतिक सुख (6) और नैतिक अनुशासन (3) दोनों का समन्वय करने पर सम्मानजनक प्रगति।"),
    (6, 4): (4.5, "Modern Media & Wealth Magnet (शुक्र-राहु आधुनिक-संपदा योग)", "क्रिएटिव टेक, ब्रांडिंग, फिल्म और आधुनिक व्यवसाय में तीव्र उन्नति।"),
    (6, 5): (5.0, "Shukra-Budha Prosperity Crest (शुक्र-बुध आकर्षण-व्यापार राजयोग)", "चुंबकीय व्यक्तित्व और तीक्ष्ण व्यापारिक समझ; वित्तीय समृद्धि व संबंधों में उत्कृष्ट।"),
    (6, 6): (4.0, "Double Venus Luxury & Charm (द्विगुणित शुक्र ऐश्वर्य योग)", "उच्च कलात्मकता, प्रेम और भौतिक सुख; अति-भोग या आलस्य से बचकर अनुशासन बनाए रखें।"),
    (6, 7): (4.0, "Refined Spiritual Artist (शुक्र-केतु सूक्ष्म-कला योग)", "सौंदर्य बोध और गहन अंतर्ज्ञान; हीलिंग, डिजाइन, दर्शन और सूक्ष्म कलाओं में विशिष्ट।"),
    (6, 8): (4.0, "Shukra-Shani Kala-Karma Alliance (शुक्र-शनि मित्र-संपदा योग)", "शुक्र और शनि की नैसर्गिक मित्रता; धैर्यपूर्ण परिश्रम से बड़ी संपत्ति और स्थायी वैभव।"),
    (6, 9): (3.5, "Passion & Action Fire-Water (शुक्र-मंगल आकर्षण-ऊर्जा योग)", "उच्च ऊर्जा, आकर्षण और महत्वाकांक्षा; भावनात्मक आवेग व खर्चों पर संतुलन रखें।"),

    (7, 1): (4.0, "Intuitive Leader (केतु-सूर्य प्रज्ञा-नेतृत्व योग)", "गहन शोध और अंतर्दृष्टि (7) जो आगे चलकर प्रामाणिक अधिकार (1) में बदलती है।"),
    (7, 2): (3.5, "Psychic Depth (केतु-चंद्र गूढ़-संवेदना योग)", "आध्यात्मिकता, मनोविज्ञान और रचनात्मक लेखन में गहराई; अकेलेपन या संशय से बचें।"),
    (7, 3): (4.5, "Ketu-Guru Spiritual Scholar (केतु-गुरु ध्वज-ज्ञान राजयोग)", "शास्त्रीय व तकनीकी शोध, शिक्षण और उच्च परामर्श में अद्वितीय प्रामाणिकता।"),
    (7, 4): (4.0, "Shadow-Tech Innovator (केतु-राहु अनुसंधान-तंत्र योग)", "जटिल समस्याओं की जड़ तक पहुंचने और नए सिस्टम बनाने में माहिर।"),
    (7, 5): (4.0, "Specialist Communicator (केतु-बुध सूक्ष्म-विश्लेषण योग)", "गूढ़ विषयों को सरल भाषा व व्यापारिक रूप में प्रस्तुत करने की क्षमता।"),
    (7, 6): (4.0, "Graceful Seeker (केतु-शुक्र सात्विक-सौभाग्य योग)", "आध्यात्मिक संतोष के साथ भौतिक सुख-सुविधाओं का सहज संतुलन।"),
    (7, 7): (3.0, "Double Ketu Hermit-Genius (द्विगुणित केतु अति-वैराग्य/शोध)", "असाधारण अंतर्ज्ञान और शोध क्षमता, पर सामाजिक कटाव व भ्रम से बचना आवश्यक।"),
    (7, 8): (3.0, "Tapasya & Endurance (केतु-शनि गहन-तपस्या योग)", "एकांत परिश्रम, कानून, पुरातत्व या डीप-टेक में धीमी पर ठोस उपलब्धि।"),
    (7, 9): (3.5, "Ketu-Mangal Precision Strike (केतु-मंगल लक्षित-पराक्रम योग)", "सूक्ष्म विश्लेषण के बाद सटीक प्रहार; सर्जरी, रक्षा, ऑडिट और संकट-प्रबंधन में दक्ष।"),

    (8, 1): (2.0, "Shani-Surya Authority Struggle (शनि-सूर्य कर्म-सत्ता संघर्ष)", "प्रारंभिक जीवन में कड़ा परिश्रम और वरिष्ठों से मतभेद; 35 वर्ष बाद स्व-अर्जित उच्च अधिकार।"),
    (8, 2): (2.0, "Shani-Chandra Duty vs Emotion (शनि-चंद्र कर्तव्य-संवेदना द्वंद्व)", "कठोर यथार्थ (8) और भावनात्मक अपेक्षाओं (2) में खिंचाव; धैर्य और मानसिक प्रसन्नता बनाए रखें।"),
    (8, 3): (4.0, "Shani-Guru Nyaya-Dharma (शनि-गुरु न्याय-धर्म संतुलन)", "शनि के परिश्रम को गुरु के ज्ञान का मार्गदर्शन; कानून, वित्त, शिक्षा व प्रशासन में उच्च सम्मान।"),
    (8, 4): (2.5, "Shani-Rahu Heavy Infrastructure (शनि-राहु जटिल-तंत्र संघर्ष)", "बड़े प्रोजेक्ट्स और तकनीकी/औद्योगिक कार्यों में क्षमता, पर कानूनी व वित्तीय पारदर्शिता अनिवार्य।"),
    (8, 5): (4.5, "Shani-Budha Strategic Empire (शनि-बुध दीर्घकालिक-वाणिज्य योग)", "शनि के धैर्य (8) और बुध की व्यावसायिक बुद्धि (5) का श्रेष्ठ संगम;35 वर्ष बाद बड़ी आर्थिक स्थिरता व प्रबंधन सफलता।"),
    (8, 6): (4.5, "Shani-Shukra Royal Material Rise (शनि-शुक्र स्थायी-ऐश्वर्य राजयोग)", "शनि और शुक्र की परम मित्रता; संघर्ष के बाद उच्च भौतिक सुख, संपत्ति और प्रतिष्ठित जीवन।"),
    (8, 7): (3.5, "Deep Structure Researcher (शनि-केतु गहन-संरचना शोध)", "तकनीकी गहराई, ऑडिट, खनन, डेटा या आध्यात्मिक अनुशासन में ठोस पहचान।"),
    (8, 8): (2.5, "Double Saturn Iron Karma (द्विगुणित शनि कठोर-तपस्या योग)", "अत्यधिक जिम्मेदारी और विलंब से सफलता; निराशा छोड़कर निरंतर न्यायपूर्ण कर्म करने पर विशाल उपलब्धि।"),
    (8, 9): (2.5, "Shani-Mangal Agni-Maruta Friction (शनि-मंगल धैर्य-आवेग संघर्ष)", "रोक (8) और वेग (9) का द्वंद्व; क्रोध व जल्दबाजी नियंत्रित करने पर इंजीनियरिंग/सेना/उद्योग में बड़ी जीत।"),

    (9, 1): (5.0, "Mangal-Surya Victorious Command (मंगल-सूर्य विजय-प्रभुत्व राजयोग)", "साहस (9) और राजसत्ता (1) का सर्वोच्च संगम; प्रशासन, रक्षा और उद्यम में अजेय नेतृत्व।"),
    (9, 2): (4.0, "Warrior-Protector Moon (मंगल-चंद्र रक्षक-संपदा योग)", "बाहर से साहसी और भीतर से करुणामय; जन-नेतृत्व और संपत्ति निर्माण में शुभ।"),
    (9, 3): (5.0, "Mangal-Guru Dharma-Senapati (मंगल-गुरु धर्म-सेनापति राजयोग)", "ऊर्जा (9) को ज्ञान व नीति (3) की दिशा; उच्च पद, सम्मान और सिद्धांतवादी विजय।"),
    (9, 4): (2.5, "Mangal-Rahu High-Voltage Risk (मंगल-राहु साहसिक-परिवर्तन योग)", "असाधारण साहस पर आकस्मिक विवाद/जोखिम की आशंका; शांत रणनीति से काम लें।"),
    (9, 5): (4.0, "Action-Intellect Precision (मंगल-बुध त्वरित-कौशल योग)", "साहस और व्यापारिक/तकनीकी बुद्धि का संतुलन; उद्यम व प्रतिस्पर्धा में सफलता।"),
    (9, 6): (3.5, "Valour-Grace Synthesis (मंगल-शुक्र पराक्रम-ऐश्वर्य योग)", "कठोर परिश्रम से सुख-साधनों और प्रतिष्ठित जीवनशैली का निर्माण।"),
    (9, 7): (4.0, "Spiritual Warrior (मंगल-केतु अंतर्ज्ञानी-योद्धा योग)", "निःस्वार्थ सेवा, गहन शोध और सटीक क्रियान्वयन से सम्मान।"),
    (9, 8): (2.5, "Mangal-Shani Tested Endurance (मंगल-शनि संघर्ष-विजय योग)", "तेज ऊर्जा (9) को शनि (8) के धैर्य की परीक्षा से गुजरना पड़ता है; संयम रखने पर स्थायी सफलता।"),
    (9, 9): (3.5, "Double Mars Blazing Courage (द्विगुणित मंगल प्रचंड-पराक्रम)", "असीम ऊर्जा और नेतृत्व क्षमता; क्रोध व आवेग को रचनात्मक लक्ष्यों में मोड़ना आवश्यक।"),
}

# ---------------------------------------------------------------------------
# 4. VEDIC SURYA GRID (3-1-9 / 6-7-5 / 2-8-4) & 37 VEDIC YOGAS
# ---------------------------------------------------------------------------
VEDIC_GRID_LAYOUT = [
    [3, 1, 9],  # Top Row: Guru (3) - Surya (1) - Mangala (9)
    [6, 7, 5],  # Middle Row: Shukra (6) - Ketu (7) - Budha (5)
    [2, 8, 4],  # Bottom Row: Chandra (2) - Shani (8) - Rahu (4)
]

# 37 Authentic Vedic Anka-Jyotish Yogas in the 3-1-9 / 6-7-5 / 2-8-4 Grid
VEDIC_37_YOGAS = [
    # --- A. 8 Primary 3-Number Planes (3 Rows, 3 Columns, 2 Diagonals) ---
    {"id": 1, "pattern": [3, 1, 9], "category": "Primary 3-Number Row (Top)", "name_en": "Guru-Surya-Mangal Rajayoga Plane", "name_hi": "गुरु-सूर्य-मंगल शीर्ष राजयोग पंक्ति (3-1-9)", "effect_hi": "बौद्धिक तेज, प्रशासनिक अधिकार, नेतृत्व और निर्णायक साहस का सर्वोच्च संगम।", "effect_en": "Intellectual sovereignty, administrative authority, leadership, and decisive courage."},
    {"id": 2, "pattern": [6, 7, 5], "category": "Primary 3-Number Row (Middle)", "name_en": "Shukra-Ketu-Budha Intuitive Commerce Plane", "name_hi": "शुक्र-केतु-बुध मध्य व्यवहार-अंतर्ज्ञान पंक्ति (6-7-5)", "effect_hi": "व्यापारिक समझ, कूटनीति, सूक्ष्म शोध और संसाधन-प्रबंधन का संतुलित योग।", "effect_en": "Commercial acumen, diplomacy, deep diagnostic intuition, and resource management."},
    {"id": 3, "pattern": [2, 8, 4], "category": "Primary 3-Number Row (Bottom)", "name_en": "Chandra-Shani-Rahu Grounded Karma Plane", "name_hi": "चंद्र-शनि-राहु धरातलीय संघर्ष-यथार्थ पंक्ति (2-8-4)", "effect_hi": "गहन जमीनी यथार्थ, तकनीकी/व्यवस्थागत पकड़ और कड़े संघर्ष से स्थायी निर्माण (अति-चिंता से बचें)।", "effect_en": "Deep grassroots realism, technical/systemic grip, and enduring construction through hard testing."},
    {"id": 4, "pattern": [3, 6, 2], "category": "Primary 3-Number Column (Left)", "name_en": "Guru-Shukra-Chandra Wisdom & Grace Column", "name_hi": "गुरु-शुक्र-चंद्र ज्ञान-सौम्यता स्तंभ (3-6-2)", "effect_hi": "शिक्षा, कला, सामाजिक लोकप्रियता, परामर्श और पारिवारिक सामंजस्य का शुभ स्तंभ।", "effect_en": "Counsel, aesthetics, social harmony, emotional intelligence, and family devotion."},
    {"id": 5, "pattern": [1, 7, 8], "category": "Primary 3-Number Column (Center)", "name_en": "Surya-Ketu-Shani Tapasya & Justice Axis", "name_hi": "सूर्य-केतु-शनि तपस्या-न्याय मध्य स्तंभ (1-7-8)", "effect_hi": "गंभीर आत्म-अनुशासन, कानून/शोध क्षमता और कठिन कर्म-परीक्षाओं के बाद प्रामाणिक सत्ता।", "effect_en": "Deep self-discipline, investigative/legal mastery, and authentic authority forged through trials."},
    {"id": 6, "pattern": [9, 5, 4], "category": "Primary 3-Number Column (Right)", "name_en": "Mangal-Budha-Rahu Action & Tech Execution Column", "name_hi": "मंगल-बुध-राहु क्रियान्वयन व तकनीकी रणनीति स्तंभ (9-5-4)", "effect_hi": "तीव्र गणना, तकनीकी नवाचार, साहसिक निर्णय और जटिल प्रोजेक्ट्स को पूरा करने की शक्ति।", "effect_en": "Rapid analytical execution, technical disruption, and bold tactical problem-solving."},
    {"id": 7, "pattern": [3, 7, 4], "category": "Primary 3-Number Diagonal (NW-SE)", "name_en": "Guru-Ketu-Rahu Occult & Research Diagonal", "name_hi": "गुरु-केतु-राहु गूढ़ शोध व नवाचार विकर्ण (3-7-4)", "effect_hi": "परंपरागत ज्ञान (3), अंतर्ज्ञान (7) और आधुनिक तकनीक (4) का अनूठा मेल; डीप-टेक व ज्योतिष/शोध में सिद्धि।", "effect_en": "Synthesis of classical wisdom (3), intuition (7), and unconventional tech/systems (4)."},
    {"id": 8, "pattern": [9, 7, 2], "category": "Primary 3-Number Diagonal (NE-SW)", "name_en": "Mangal-Ketu-Chandra Intuitive Courage Diagonal", "name_hi": "मंगल-केतु-चंद्र अंतर्ज्ञानी पराक्रम विकर्ण (9-7-2)", "effect_hi": "तीव्र छठी इंद्री, भावनात्मक गहराई और संकट में सटीक साहसिक निर्णय लेने की क्षमता।", "effect_en": "Penetrating sixth sense combined with emotional depth and protective courage."},

    # --- B. 4 Strategic 3-Number Triads ---
    {"id": 9, "pattern": [1, 5, 9], "category": "Royal Triad", "name_en": "Surya-Budha-Mangal Sovereign Execution Triad", "name_hi": "सूर्य-बुध-मंगल राज-वाणिज्य-पराक्रम त्रिकोण (1-5-9)", "effect_hi": "नेतृत्व (1), बुद्धि (5) और साहस (9) का पूर्ण राजयोग; प्रशासन व उद्यम में शीर्ष सफलता।", "effect_en": "Commanding leadership (1), sharp intellect (5), and decisive execution (9)."},
    {"id": 10, "pattern": [3, 5, 6], "category": "Prosperity Triad", "name_en": "Guru-Budha-Shukra Vidya-Lakshmi Triad", "name_hi": "गुरु-बुध-शुक्र विद्या-लक्ष्मी त्रिकोण (3-5-6)", "effect_hi": "ज्ञान, व्यापारिक कौशल और आर्थिक समृद्धि का अत्यंत शुभ समन्वय।", "effect_en": "Harmonious union of wisdom (3), commerce (5), and material prosperity (6)."},
    {"id": 11, "pattern": [2, 5, 6], "category": "Diplomatic Triad", "name_en": "Chandra-Budha-Shukra Public & Financial Grace Triad", "name_hi": "चंद्र-बुध-शुक्र जन-संपर्क व तरल संपदा योग (2-5-6)", "effect_hi": "मधुर संवाद, जन-आकर्षण, बैंकिंग/व्यापार और पारिवारिक सुख में सहज उन्नति।", "effect_en": "Liquid cash flow, persuasive diplomacy, hospitality, and social magnetism."},
    {"id": 12, "pattern": [4, 7, 8], "category": "Mastery Triad", "name_en": "Rahu-Ketu-Shani Deep Engineering & Karma Triad", "name_hi": "राहु-केतु-शनि गहन तकनीकी-कर्म त्रिकोण (4-7-8)", "effect_hi": "कठिन तकनीकी, औद्योगिक या शोध कार्यों में असाधारण पकड़; धैर्य से स्थायी निर्माण।", "effect_en": "Hardcore systems engineering, root-cause diagnostics, and long-term structural endurance."},

    # --- C. 25 Classical 2-Number Graha-Anka Yogas ---
    {"id": 13, "pattern": [1, 3], "category": "Surya-Guru Yoga", "name_en": "Guru-Aditya Dharma-Adhikara Yoga", "name_hi": "गुरु-आदित्य धर्म-अधिकार योग (1-3)", "effect_hi": "नैतिक नेतृत्व, वरिष्ठों का सम्मान और शिक्षा/प्रशासन में प्रामाणिक प्रतिष्ठा।", "effect_en": "Principled leadership, mentorship, and institutional respect."},
    {"id": 14, "pattern": [1, 9], "category": "Surya-Mangal Yoga", "name_en": "Aditya-Kuja Parakrama Rajayoga", "name_hi": "सूर्य-मंगल पराक्रम राजयोग (1-9)", "effect_hi": "प्रबल आत्मबल, साहसिक निर्णय और किसी भी चुनौती का सामना करने की क्षमता।", "effect_en": "High vitality, fearless initiative, and executive command."},
    {"id": 15, "pattern": [3, 9], "category": "Guru-Mangal Yoga", "name_en": "Guru-Mangala Dharma-Senapati Yoga", "name_hi": "गुरु-मंगल धर्म-सेनापति योग (3-9)", "effect_hi": "ज्ञान और ऊर्जा का संतुलित प्रयोग; न्यायपूर्ण नेतृत्व और रणनीतिक विजय।", "effect_en": "Righteous action guided by strategic wisdom."},
    {"id": 16, "pattern": [1, 5], "category": "Surya-Budha Yoga", "name_en": "Budhaditya Ganita-Prashasana Yoga", "name_hi": "बुधादित्य गणना-प्रशासन योग (1-5)", "effect_hi": "तीक्ष्ण बौद्धिक विश्लेषण, स्पष्ट संवाद और उच्च प्रबंधकीय दक्षता।", "effect_en": "Sharp administrative intelligence and articulate authority."},
    {"id": 17, "pattern": [3, 5], "category": "Guru-Budha Yoga", "name_en": "Guru-Budha Saraswati-Vidya Yoga", "name_hi": "गुरु-बुध सरस्वती-विद्या योग (3-5)", "effect_hi": "अध्ययन, लेखन, परामर्श, कानून और वित्तीय नियोजन में उत्कृष्टता।", "effect_en": "Academic excellence, advisory precision, and structured communication."},
    {"id": 18, "pattern": [5, 6], "category": "Budha-Shukra Yoga", "name_en": "Lakshmi-Vyapara Samriddhi Yoga", "name_hi": "बुध-शुक्र लक्ष्मी-व्यापार समृद्धि योग (5-6)", "effect_hi": "व्यापारिक चातुर्य, ब्रांडिंग, वित्तीय लाभ और सुख-सुविधाओं का आकर्षण।", "effect_en": "Commercial magnetism, financial diplomacy, and aesthetic refinement."},
    {"id": 19, "pattern": [2, 3], "category": "Chandra-Guru Yoga", "name_en": "Gajakesari Anka-Soumya Yoga", "name_hi": "चंद्र-गुरु गजकेसरी सौम्य योग (2-3)", "effect_hi": "संवेदनशील ज्ञान, सात्विक सोच और समाज में विश्वसनीय छवि।", "effect_en": "Compassionate wisdom, emotional maturity, and public trust."},
    {"id": 20, "pattern": [2, 5], "category": "Chandra-Budha Yoga", "name_en": "Chandra-Budha Vaani-Kushalata Yoga", "name_hi": "चंद्र-बुध वाणी-कुशलता योग (2-5)", "effect_hi": "व्यावहारिक कल्पनाशीलता, त्वरित अनुकूलन और मधुर संवाद से कार्य-सिद्धि।", "effect_en": "Adaptable communication, emotional tact, and commercial fluidity."},
    {"id": 21, "pattern": [2, 6], "category": "Chandra-Shukra Yoga", "name_en": "Rasa-Kala Saundarya Yoga", "name_hi": "चंद्र-शुक्र रस-कला सौंदर्य योग (2-6)", "effect_hi": "सहज स्नेह, कलात्मक अभिरुचि और पारिवारिक व सामाजिक सौहार्द।", "effect_en": "Emotional warmth, artistic sensibility, and relational harmony."},
    {"id": 22, "pattern": [2, 9], "category": "Chandra-Mangal Yoga", "name_en": "Chandra-Mangala Dhana-Udyama Yoga", "name_hi": "चंद्र-मंगल धन-उद्यम योग (2-9)", "effect_hi": "भावनात्मक संकल्प के साथ सक्रिय कर्म; संसाधन व संपत्ति अर्जन की ऊर्जा।", "effect_en": "Resourceful drive combining emotional care with proactive effort."},
    {"id": 23, "pattern": [5, 9], "category": "Budha-Mangal Yoga", "name_en": "Budha-Mangala Tarka-Kriya Yoga", "name_hi": "बुध-मंगल तर्क-क्रिया योग (5-9)", "effect_hi": "त्वरित निर्णय, तकनीकी/इंजीनियरिंग कौशल और प्रतिस्पर्धा में बढ़त।", "effect_en": "Fast tactical execution, debate/engineering skill, and competitive edge."},
    {"id": 24, "pattern": [6, 9], "category": "Shukra-Mangal Yoga", "name_en": "Shukra-Mangala Aishwarya-Utsaha Yoga", "name_hi": "शुक्र-मंगल ऐश्वर्य-उत्साह योग (6-9)", "effect_hi": "रचनात्मक ऊर्जा, आकर्षक व्यक्तित्व और महत्वाकांक्षी जीवनशैली।", "effect_en": "Passionate ambition, creative vitality, and magnetic presence."},
    {"id": 25, "pattern": [4, 5], "category": "Rahu-Budha Yoga", "name_en": "Rahu-Budha Chatura-Tech Yoga", "name_hi": "राहु-बुध चतुर-तकनीक योग (4-5)", "effect_hi": "आईटी, सॉफ्टवेयर, डेटा, ट्रेडिंग और आधुनिक संचार माध्यमों में विशेष दक्षता।", "effect_en": "Clever system optimization, digital/IT mastery, and unconventional business logic."},
    {"id": 26, "pattern": [4, 6], "category": "Rahu-Shukra Yoga", "name_en": "Rahu-Shukra Adhunika-Vaibhava Yoga", "name_hi": "राहु-शुक्र आधुनिक-वैभव योग (4-6)", "effect_hi": "मीडिया, डिजाइन, आधुनिक विलासिता और बड़े कॉर्पोरेट नेटवर्क से लाभ।", "effect_en": "Modern media/design flair and material amplification."},
    {"id": 27, "pattern": [3, 7], "category": "Guru-Ketu Yoga", "name_en": "Guru-Ketu Prana-Pragya Yoga", "name_hi": "गुरु-केतु सूक्ष्म-प्रज्ञा योग (3-7)", "effect_hi": "गहन अध्ययन, शोध, ज्योतिष/दर्शन और जटिल विषयों की मूल समझ।", "effect_en": "Deep scholarly intuition, research integrity, and spiritual insight."},
    {"id": 28, "pattern": [5, 7], "category": "Budha-Ketu Yoga", "name_en": "Budha-Ketu Sukshma-Vishleshana Yoga", "name_hi": "बुध-केतु सूक्ष्म-विश्लेषण योग (5-7)", "effect_hi": "डेटा-ऑडिट, कोड-डीबगिंग, लेखन और गुप्त पैटर्न पकड़ने की क्षमता।", "effect_en": "Diagnostic precision, pattern recognition, and investigative analysis."},
    {"id": 29, "pattern": [6, 7], "category": "Shukra-Ketu Yoga", "name_en": "Shukra-Ketu Sattvika-Kala Yoga", "name_hi": "शुक्र-केतु सात्विक-कला योग (6-7)", "effect_hi": "सौंदर्य में आध्यात्मिक गहराई, हीलिंग और सूक्ष्म रचनात्मकता।", "effect_en": "Detached elegance, healing aesthetics, and refined intuition."},
    {"id": 30, "pattern": [6, 8], "category": "Shukra-Shani Yoga", "name_en": "Shukra-Shani Sthira-Sampada Yoga", "name_hi": "शुक्र-शनि स्थायी-संपदा योग (6-8)", "effect_hi": "दीर्घकालिक परिश्रम और अनुशासन से स्थायी संपत्ति, वाहन व संस्थागत सफलता।", "effect_en": "Enduring asset creation through disciplined craftsmanship and loyalty."},
    {"id": 31, "pattern": [5, 8], "category": "Budha-Shani Yoga", "name_en": "Budha-Shani Vyavasaya-Niyamana Yoga", "name_hi": "बुध-शनि व्यवसाय-नियमन योग (5-8)", "effect_hi": "व्यावहारिक गणना, जोखिम-प्रबंधन और बड़े संगठनों में स्थिर कार्यक्षमता।", "effect_en": "Calculated risk management, compliance, and long-term commercial planning."},
    {"id": 32, "pattern": [1, 8], "category": "Surya-Shani Karmic Yoga", "name_en": "Surya-Shani Adhikara-Sangharsha Yoga", "name_hi": "सूर्य-शनि अधिकार-संघर्ष परीक्षा योग (1-8)", "effect_hi": "वरिष्ठों/व्यवस्था से वैचारिक घर्षण के बाद स्व-निर्मित अनुशासन से स्थायी नेतृत्व।", "effect_en": "Authority tested by institutional friction, forging self-made resilience."},
    {"id": 33, "pattern": [2, 8], "category": "Chandra-Shani Karmic Yoga", "name_en": "Chandra-Shani Gambhira-Tapasya Yoga", "name_hi": "चंद्र-शनि गंभीर-तपस्या (विष-संयम) योग (2-8)", "effect_hi": "भीतर भावनात्मक संवेदनशीलता और बाहर कठोर जिम्मेदारी; अति-चिंता छोड़कर कर्म पर ध्यान दें।", "effect_en": "Emotional sensitivity carrying heavy realism; requires mindfulness to prevent melancholy."},
    {"id": 34, "pattern": [4, 8], "category": "Rahu-Shani Karmic Yoga", "name_en": "Rahu-Shani Shrama-Tantra Yoga", "name_hi": "राहु-शनि कठोर श्रम-तंत्र योग (4-8)", "effect_hi": "अत्यधिक परिश्रम और बाधाओं को पार कर जटिल तकनीकी/कानूनी क्षेत्रों में महारत।", "effect_en": "Mastery over complex mechanical/legal systems through relentless perseverance."},
    {"id": 35, "pattern": [8, 9], "category": "Shani-Mangal Karmic Yoga", "name_en": "Shani-Mangala Dhairya-Shakti Yoga", "name_hi": "शनि-मंगल धैर्य-शक्ति संतुलन योग (8-9)", "effect_hi": "तीव्र ऊर्जा (9) और संयम (8) का एक साथ होना; धैर्य रखने पर कठिनतम कार्यों में विजय।", "effect_en": "High-pressure drive balanced by endurance; excels when impulse yields to strategy."},
    {"id": 36, "pattern": [2, 4], "category": "Chandra-Rahu Karmic Yoga", "name_en": "Chandra-Rahu Kalpana-Vistara Yoga", "name_hi": "चंद्र-राहु कल्पना-विस्तार (भ्रम-नियंत्रण) योग (2-4)", "effect_hi": "तीव्र कल्पनाशक्ति और लीक से हटकर सोच, पर निर्णय हमेशा तथ्यों व लिखित प्रमाण पर लें।", "effect_en": "Vivid out-of-the-box imagination; must anchor decisions in verified facts."},
    {"id": 37, "pattern": [2, 7], "category": "Chandra-Ketu Karmic Yoga", "name_en": "Chandra-Ketu Antardrishti Yoga", "name_hi": "चंद्र-केतु अंतर्दृष्टि-ध्यान योग (2-7)", "effect_hi": "गूढ़ मनोवैज्ञानिक समझ और पूर्वानुमान क्षमता; ध्यान व शोध से मानसिक स्पष्टता।", "effect_en": "Deep psychological intuition and clairvoyant sensitivity."},
]

# ---------------------------------------------------------------------------
# 5. CHALDEAN & PYTHAGOREAN TABLES + COMPLETE 10-52 CHALDEAN COMPOUNDS
# ---------------------------------------------------------------------------
CH = {
    **dict.fromkeys("AIJQY", 1),
    **dict.fromkeys("BKR", 2),
    **dict.fromkeys("CGLS", 3),
    **dict.fromkeys("DMT", 4),
    **dict.fromkeys("EHNX", 5),
    **dict.fromkeys("UVW", 6),
    **dict.fromkeys("OZ", 7),
    **dict.fromkeys("FP", 8),
}
PY = {c: (i % 9) + 1 for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}
VOWELS = set("AEIOU")

CHALDEAN_COMPOUNDS_10_52 = {
    10: {"title": "Wheel of Fortune (भाग्य-चक्र)", "status": "Auspicious", "hi": "सम्मान, आत्मविश्वास और उतार-चढ़ाव के बाद निश्चित उत्थान का अंक।", "en": "Honour, faith, and self-determined rise; cyclic turns leading to prominence."},
    11: {"title": "Hidden Trials & Master Intuition (गुप्त परीक्षा व अंतर्ज्ञान)", "status": "Caution / Master", "hi": "तीव्र अंतर्ज्ञान पर गुप्त विरोध या द्विविधा से सावधानी आवश्यक।", "en": "High psychic intuition, but warns of hidden opposition or dual loyalties if unfocused."},
    12: {"title": "The Sacrifice / Victim of Plans (त्याग व पर-हित चिंता)", "status": "Caution", "hi": "दूसरों की योजनाओं या बोझ के कारण मानसिक तनाव; अपने हितों की स्पष्ट सीमा बनाएं।", "en": "Intellectual wisdom, yet prone to carrying others' burdens or anxiety."},
    13: {"title": "Upheaval & Transformation (रचनात्मक रूपांतरण)", "status": "Transformative", "hi": "पुराने ढांचे को बदलकर नई शक्ति व अधिकार खड़ा करने वाला अंक; शॉर्टकट से बचें।", "en": "Power of reconstruction and deep change; demands strict ethical discipline."},
    14: {"title": "Magnetic Movement & Commerce (गतिशील व्यापार व जन-संपर्क)", "status": "Mixed / Fortunate with Caution", "hi": "मीडिया, व्यापार और जन-संपर्क में बड़ा आकर्षण; प्राकृतिक/वित्तीय जोखिम में संयम रखें।", "en": "Fortunate for communication, finance, and public dealings; guard against speculative excess."},
    15: {"title": "Alchemy of Grace & Eloquence (वाक्-सिद्धि व आकर्षण)", "status": "Highly Auspicious", "hi": "वाणी, कला, प्रबंधन और वरिष्ठों से धन-सहयोग प्राप्त करने के लिए अत्यंत शुभ।", "en": "eloquent magnetism, artistic charm, and material favour from others."},
    16: {"title": "The Shattered Citadel / Awakening (अहं-भंग व आत्म-जागृति)", "status": "Caution", "hi": "अति-आत्मविश्वास या गलत साझेदारी से अचानक झटका; विनम्रता व आध्यात्मिक सतर्कता रखें।", "en": "Warns against overconfidence in material status; calls for humility and foresight."},
    17: {"title": "Star of the Magi (अमर कीर्ति व आध्यात्मिक तारा)", "status": "Highly Auspicious", "hi": "प्रारंभिक संघर्ष के बाद स्थायी नाम, आध्यात्मिक सुरक्षा और उच्च सम्मान दिलाने वाला श्रेष्ठ अंक।", "en": "Spiritual protection, immortality of name, and triumph over early hardships."},
    18: {"title": "Spiritual-Material Conflict (धर्म-अर्थ संघर्ष)", "status": "Challenging", "hi": "कठोर प्रतिस्पर्धा, विवाद या अपनों से मतभेद से धन-अर्जन; शांत व न्यायपूर्ण रहें।", "en": "Material gain through fierce contest or institutional friction; requires calm integrity."},
    19: {"title": "Prince of Heaven (सूर्य-तेज व राज-सम्मान)", "status": "Highly Auspicious", "hi": "सूर्य और मंगल का विजय-अंक; सम्मान, सफलता, नेतृत्व और प्रगति।", "en": "Victory, happiness, honour, and self-earned administrative elevation."},
    20: {"title": "The Awakening of Purpose (उद्देश्य-जागृति)", "status": "Auspicious / Spiritual", "hi": "भौतिक लाभ से अधिक नई चेतना, परामर्श और जीवन के उत्तरार्ध में विशेष सम्मान।", "en": "New call to duty, regeneration, and spiritual/advisory maturity over pure materialism."},
    21: {"title": "Crown of the Magi (विजय-मुकुट)", "status": "Highly Auspicious", "hi": "लंबे प्रयास के बाद निश्चित उन्नति, शैक्षणिक/प्रशासनिक सम्मान और स्थायी प्रतिष्ठा।", "en": "Advancement, general honour, and crowning success after steady effort."},
    22: {"title": "Good Person in Illusion / Master Builder (भ्रम-सावधानी व निर्माण)", "status": "Caution / Master", "hi": "दूसरों पर अंध-विश्वास से हानि की आशंका; व्यावहारिक व सतर्क रहकर बड़े कार्य करें।", "en": "High structural potential, but warns against misplaced trust or daydreaming."},
    23: {"title": "Royal Star of the Lion (राज-सिंह तारा)", "status": "Supreme Auspicious", "hi": "उच्च अधिकारियों का संरक्षण, तीक्ष्ण बुद्धि और हर क्षेत्र में सफलता दिलाने वाला राजयोग अंक।", "en": "Protection from high authority, professional versatility, and assured success."},
    24: {"title": "Love, Money & Patronage (प्रेम, संपदा व वरिष्ठ-कृपा)", "status": "Highly Auspicious", "hi": "परिवार, प्रशासन और वरिष्ठों/विपरीत लिंग के सहयोग से निरंतर आर्थिक व सामाजिक उन्नति।", "en": "Gain through patrons, harmonious family life, and executive advancement."},
    25: {"title": "Strength Through Experience (अनुभव-जन्य प्रज्ञा)", "status": "Auspicious (After Early Trial)", "hi": "प्रारंभिक जीवन के प्रत्यक्ष अनुभवों व शोध से उच्च विवेक और विशेषज्ञता।", "en": "Discrimination and mastery won through early observation and lived trials."},
    26: {"title": "Partnerships & Karmic Gravitas (साझेदारी-सावधानी व गंभीर कर्म)", "status": "Caution", "hi": "गलत साझेदारी या बिना जांच के निवेश से सावधानी; स्वतंत्र निर्णय व लिखित अनुबंध से सफलता।", "en": "Warns against blind partnerships or speculative advice; thrives on independent due diligence."},
    27: {"title": "The Sceptre of Command (अधिकार-दंड व प्रज्ञा)", "status": "Highly Auspicious", "hi": "मौलिक विचार, अंतर्ज्ञान और साहसिक नेतृत्व से उच्च अधिकार व पुरस्कार।", "en": "Commanding authority, productive intellect, and reward through original ideas."},
    28: {"title": "The Contradiction / Legal Foresight (विरोधाभास व विधिक सतर्कता)", "status": "Caution", "hi": "अच्छी शुरुआत के बाद साझेदारों या कानून से जुड़े मामलों में सतर्कता आवश्यक; अपने हाथ में नियंत्रण रखें।", "en": "Great promise that requires strict legal/financial buffers against loss through trust."},
    29: {"title": "Emotional Trials & Uncertainties (भावनात्मक परीक्षा)", "status": "Caution", "hi": "अविश्वसनीय मित्रों या भावनात्मक उतार-चढ़ाव से सावधानी; आत्मनिर्भर रहें।", "en": "Warns of emotional tests and unreliable associates; requires calm self-reliance."},
    30: {"title": "Thoughtful Retrospection (बौद्धिक श्रेष्ठता व एकाग्रता)", "status": "Neutral / Mental", "hi": "भौतिक दौड़ से ऊपर उच्च वैचारिक व शैक्षणिक दक्षता; अपने ज्ञान पर पूर्ण विश्वास।", "en": "Mental superiority and analytical depth; neither purely fortunate nor unfortunate."},
    31: {"title": "Self-Contained Specialist (स्वावलंबी विशेषज्ञ)", "status": "Neutral / Independent", "hi": "भीड़ से अलग अपनी स्वतंत्र तकनीकी या वैचारिक दुनिया बनाने वाला।", "en": "Self-reliant, solitary specialist who succeeds on original terms."},
    32: {"title": "Magical Communication & Alliance (संवाद-चमत्कार व जन-समर्थन)", "status": "Highly Auspicious", "hi": "तेजस्वी23 के समान शुभ; जन-समूह, संचार और मित्र राष्ट्रों/संस्थानों से बड़ा लाभ।", "en": "Magical harmony with groups and public communications when holding to own judgment."},
    33: {"title": "Master Blessing of Venus (महा-सौभाग्य शुक्र)", "status": "Highly Auspicious", "hi": "24 के समान अत्यंत शुभ; करुणा, कला, धन और पारिवारिक समृद्धि का आशीर्वाद।", "en": "Master vibration of grace, prosperity, and elevated domestic/artistic fortune."},
    34: {"title": "Wisdom Through Disciplined Trial (अनुभव-तपा विवेक)", "status": "Auspicious (Mature)", "hi": "25 के समान; परिश्रम और सूक्ष्म निरीक्षण से जीवन के मध्य भाग में ठोस उपलब्धि।", "en": "Mature discernment and technical mastery earned through patient observation."},
    35: {"title": "Karmic Partnership Test (साझेदारी व निवेश सतर्कता)", "status": "Caution", "hi": "26 के समान; संयुक्त व्यवसाय या उधार में पूर्ण लिखित पारदर्शिता रखें।", "en": "Echoes 26; requires strict independent verification in finance and partnerships."},
    36: {"title": "Self-Made Ascent (स्व-अर्जित उत्थान)", "status": "Auspicious", "hi": "27 के समान; परिवार से दूर या स्वयं के पराक्रम व मौलिक बुद्धि से उच्च पद।", "en": "Self-made authority, creative enterprise, and distinction through personal merit."},
    37: {"title": "Royal Friendship & Devoted Love (राज-मित्रता व अटूट स्नेह)", "status": "Supreme Auspicious", "hi": "मित्रों, जीवनसाथी और जन-संपर्क में असाधारण सौभाग्य व स्थायी समृद्धि।", "en": "Fortunate friendships, devoted partnerships, and enduring social/material success."},
    38: {"title": "Emotional & Relational Friction (संबंध-संयम)", "status": "Caution", "hi": "29 के समान; भावनात्मक आवेग या गलत सलाहकारों से दूरी बनाए रखें।", "en": "Echoes 29; guard against emotional reactive decisions or deceptive allies."},
    39: {"title": "Intellectual Responsibility (बौद्धिक दायित्व)", "status": "Auspicious / Mental", "hi": "उच्च वैचारिक क्षमता और परामर्श से सम्मान; मानसिक विश्राम का ध्यान रखें।", "en": "High mental output and principled advisory standing."},
    40: {"title": "Solitary Eccentricity (स्वतंत्र चिंतन)", "status": "Neutral", "hi": "अपनी ही कार्यशैली में मग्न; तकनीकी शोध में अच्छा पर सामाजिक समन्वय बढ़ाएं।", "en": "Methodical yet solitary thinker; benefits from collaborative warmth."},
    41: {"title": "Dynamic Solar-Rahu Command (गतिशील नेतृत्व)", "status": "Auspicious", "hi": "तेज निर्णय और आधुनिक प्रबंधन से कार्यक्षेत्र में प्रभावशाली पकड़।", "en": "Dynamic organizational authority and modern executive reach."},
    42: {"title": "Harmonious Patronage (सौम्य ऐश्वर्य)", "status": "Highly Auspicious", "hi": "24/33 की श्रेणी का शुभ अंक; सहयोग, कला और आर्थिक स्थिरता।", "en": "Favourable Venusian vibration bringing diplomatic and material success."},
    43: {"title": "Reform & Structural Tension (संरचनात्मक सुधार व संघर्ष)", "status": "Caution", "hi": "बदलाव और संघर्ष का अंक; शांतिपूर्ण रणनीति और धैर्य से ही लक्ष्य सिद्ध करें।", "en": "Signifies reform through friction; avoid impulsive confrontations."},
    44: {"title": "Material Architecture Caution (संस्थागत अनुशासन)", "status": "Caution", "hi": "बड़े वित्तीय व कानूनी मामलों में अत्यधिक अनुशासन और पारदर्शिता अनिवार्य।", "en": "Heavy material responsibility; demands strict ethical and legal discipline."},
    45: {"title": "Intellectual Honour & Reward (बौद्धिक सम्मान)", "status": "Highly Auspicious", "hi": "27/36 की श्रृंखला का शुभ अंक; बुद्धिमत्ता और साहसिक कर्म से स्थायी पुरस्कार।", "en": "Reward and authority earned through disciplined intellect and leadership."},
    46: {"title": "Balanced Sovereign Wisdom (संतुलित राज-प्रज्ञा)", "status": "Highly Auspicious", "hi": "10/19/37 के समान शुभ; नेतृत्व और मित्रता के संतुलन से उन्नति।", "en": "Fortunate solar synthesis bringing executive harmony and trustworthy alliances."},
    47: {"title": "Inner Dualism Caution (अंतर्द्वंद्व सतर्कता)", "status": "Caution", "hi": "तर्क और भावना के द्वंद्व से बचें; स्पष्ट लिखित प्राथमिकताओं के साथ कार्य करें।", "en": "Requires clear boundaries to avoid divided counsel."},
    48: {"title": "Karmic Justice & Endurance (कर्म-न्याय व धैर्य)", "status": "Neutral / Karmic", "hi": "कठोर परिश्रम और न्यायप्रियता से दीर्घकालिक स्थायित्व।", "en": "Demands patient perseverance and strict fairness."},
    49: {"title": "Fiery Restructuring (ऊर्जावान नव-निर्माण)", "status": "Mixed", "hi": "तीव्र ऊर्जा से पुराने अवरोध तोड़कर नया मार्ग बनाना।", "en": "High energy that clears stagnation when directed constructively."},
    50: {"title": "Universal Eloquence & Freedom (वैश्विक संवाद व मुक्ति)", "status": "Highly Auspicious", "hi": "बौद्धिक विस्तार, शिक्षा, संचार और स्वतंत्र व्यापार में अत्यंत शुभ।", "en": "Broad intellectual freedom, persuasive reach, and commercial prosperity."},
    51: {"title": "Warrior's Crown (योद्धा-विजय)", "status": "Highly Auspicious", "hi": "प्रशासन, रक्षा, रणनीति और साहसिक उपक्रमों में अचानक बड़ी उन्नति।", "en": "Sudden elevation in leadership, defense, and strategic enterprise."},
    52: {"title": "Revolutionary Cycle (क्रांतिकारी परिवर्तन)", "status": "Transformative", "hi": "बड़े व्यवस्थागत बदलाव और गहन शोध से जुड़ी ऊर्जा।", "en": "Large-scale systemic transformation requiring grounded execution."},
}

# ---------------------------------------------------------------------------
# 6. LO SHU GRID (4-9-2 / 3-5-7 / 8-1-6) & OVER-REPETITION RULES (1x, 2x, 3x, 4x+)
# ---------------------------------------------------------------------------
LOSHU_LAYOUT = [
    [4, 9, 2],
    [3, 5, 7],
    [8, 1, 6],
]

LOSHU_PLANES = [
    ("Mental Plane (मानसिक तल — Top Row)", [4, 9, 2], "बौद्धिक विश्लेषण, स्मरण शक्ति और वैचारिक स्पष्टता।"),
    ("Emotional Plane (भावनात्मक तल — Middle Row)", [3, 5, 7], "संवेदनशीलता, अंतर्ज्ञान, पारिवारिक जुड़ाव और हृदय की स्थिरता।"),
    ("Practical Plane (व्यावहारिक तल — Bottom Row)", [8, 1, 6], "जमीनी क्रियान्वयन, वित्तीय अनुशासन और भौतिक संसाधन निर्माण।"),
    ("Thought Plane (विचार स्तंभ — Left Col)", [4, 3, 8], "योजना निर्माण, दूरदर्शिता और तार्किक ढांचा खड़ा करने की क्षमता।"),
    ("Will Plane (इच्छाशक्ति स्तंभ — Center Col)", [9, 5, 1], "अडिग संकल्प, संकट में टिके रहने की शक्ति और लक्ष्य-प्राप्ति।"),
    ("Action Plane (कर्म स्तंभ — Right Col)", [2, 7, 6], "विचारों को तुरंत धरातल पर उतारने और परिणाम देने की तत्परता।"),
    ("Golden Yog / Rajyog (स्वर्ण राजयोग — 4-5-6 Diagonal)", [4, 5, 6], "संपत्ति, संतुलन, प्रबंधन और उच्च सामाजिक-आर्थिक सफलता।"),
    ("Silver Yog / Rajat Yog (रजत योग — 2-5-8 Diagonal)", [2, 5, 8], "भूमि, भवन, धैर्य और भावनात्मक-व्यावहारिक स्थिरता का योग।"),
]

REPETITION_RULES = {
    1: {
        0: "Missing (0x): अपनी बात खुलकर कहने और स्वतंत्र निर्णय लेने का अभ्यास करें; प्रातः सूर्य प्रकाश में रहें।",
        1: "Balanced (1x): स्वस्थ स्वाभिमान, स्पष्ट संवाद और संतुलित नेतृत्व क्षमता।",
        2: "Strong (2x): प्रखर अभिव्यक्ति, प्रभावशाली संवाद और लोगों को प्रेरित करने की उत्तम क्षमता।",
        3: "Excessive (3x): अत्यधिक बोलने या कभी-कभी शांत रहने का द्वंद्व; अहं के टकराव से बचकर दूसरों को भी सुनें।",
        4: "Extreme (4x+): अति-स्वाभिमान, अधिकार-संघर्ष या भीतर अकेलापन; विनम्रता और टीम-वर्क को प्राथमिकता दें।",
    },
    2: {
        0: "Missing (0x): दूसरों की भावनाओं के प्रति धैर्य और संवेदनशीलता विकसित करें; जल तत्व व चांदी/सफेद रंग का संतुलन रखें।",
        1: "Balanced (1x): सहज संवेदनशीलता, सहयोग और भावनात्मक समझ।",
        2: "Strong (2x): तीव्र अंतर्ज्ञान, दूसरों के मन को पढ़ने की क्षमता और मधुर जन-संपर्क।",
        3: "Excessive (3x): अति-संवेदनशीलता, छोटी बातों को दिल पर लेना और मूड-स्विंग; प्राणायाम व ग्राउंडिंग करें।",
        4: "Extreme (4x+): भावनात्मक आवेग, काल्पनिक चिंता और मानसिक अस्थिरता; निर्णय हमेशा तथ्यों पर आधारित रखें।",
    },
    3: {
        0: "Missing (0x): निरंतर स्वाध्याय, गुरुओं/वरिष्ठों का सम्मान और रचनात्मक कल्पनाशीलता बढ़ाएं।",
        1: "Balanced (1x): अच्छी सीखने की क्षमता, नैतिक दृष्टि और सकारात्मक सोच।",
        2: "Strong (2x): प्रखर बुद्धि, लेखन/शिक्षण कौशल और श्रेष्ठ परामर्श क्षमता।",
        3: "Excessive (3x): विचारों की अधिकता, बहस में उलझना या अपनी ही बात को अंतिम मानना; व्यावहारिक क्रियान्वयन पर ध्यान दें।",
        4: "Extreme (4x+): अति-कल्पनाशीलता या मानसिक बिखराव; एक समय में एक ही ठोस कार्य पूरा करें।",
    },
    4: {
        0: "Missing (0x): दैनिक कार्य-सूची (checklist) और समय-प्रबंधन से अनुशासन बनाएं।",
        1: "Balanced (1x): व्यावहारिक कौशल, व्यवस्था-प्रियता और तार्किक कार्यशैली।",
        2: "Strong (2x): उत्कृष्ट संगठनात्मक व तकनीकी दक्षता; जटिल कार्यों को व्यवस्थित करने में माहिर।",
        3: "Excessive (3x): विचारों में जड़ता (rigidity) या अनावश्यक शंका; लचीलापन और मानसिक विश्राम अपनाएं।",
        4: "Extreme (4x+): अति-भौतिकवाद या मानसिक तनाव व भ्रम; शारीरिक श्रम/योग से ऊर्जा को संतुलित करें।",
    },
    5: {
        0: "Missing (0x): जीवन के विभिन्न क्षेत्रों में संवाद और भावनात्मक-व्यावहारिक संतुलन consciously बनाएं।",
        1: "Balanced (1x): उत्तम भावनात्मक संतुलन, संवाद कौशल और अनुकूलन क्षमता।",
        2: "Strong (2x): प्रबल इच्छाशक्ति, व्यापारिक उत्साह और हर परिस्थिति में रास्ता निकालने का गुण।",
        3: "Excessive (3x): अनावश्यक जोखिम लेने या एक साथ बहुत से काम शुरू करने की प्रवृत्ति; संयम रखें।",
        4: "Extreme (4x+): तीव्र मानसिक बेचैनी और जल्दबाजी; ध्यान व स्थिर दिनचर्या से मन को केंद्रित करें।",
    },
    6: {
        0: "Missing (0x): परिवार और जीवनसाथी के साथ भावनात्मक समय बिताएं; कला व सौंदर्य को जीवन में स्थान दें।",
        1: "Balanced (1x): परिवार-निष्ठ, सौंदर्य-प्रिय और जिम्मेदार व्यक्तित्व।",
        2: "Strong (2x): रचनात्मकता, आतिथ्य, धन-प्रबंधन और अपनों के प्रति गहरा समर्पण।",
        3: "Excessive (3x): अपनों की अति-चिंता (over-possessiveness) या सुख-सुविधाओं पर अधिक खर्च; संतुलन रखें।",
        4: "Extreme (4x+): भावनात्मक निर्भरता या भौतिक दिखावे का दबाव; सात्विक जीवनशैली अपनाएं।",
    },
    7: {
        0: "Missing (0x): आत्म-चिंतन, शोध और आध्यात्मिक/दार्शनिक अध्ययन के लिए समय निकालें।",
        1: "Balanced (1x): स्वस्थ जिज्ञासा, अंतर्ज्ञान और अनुभव से सीखने की प्रवृत्ति।",
        2: "Strong (2x): गहन विश्लेषणात्मक व आध्यात्मिक दृष्टि; समस्याओं की जड़ तक पहुंचने की क्षमता।",
        3: "Excessive (3x): संबंधों या साझेदारी में संशय/अलगाव की भावना; विश्वास और खुला संवाद बढ़ाएं।",
        4: "Extreme (4x+): अति-अंतर्मुखी स्वभाव या भावनात्मक निराशा; रचनात्मक शोध व प्रकृति-संपर्क में रहें।",
    },
    8: {
        0: "Missing (0x): वित्तीय अनुशासन, धैर्य और दीर्घकालिक बचत की आदत विकसित करें।",
        1: "Balanced (1x): न्यायप्रियता, परिश्रम, तार्किकता और धन-प्रबंधन की समझ।",
        2: "Strong (2x): सूक्ष्म निरीक्षण क्षमता, संस्थागत अनुशासन और स्थायी संपत्ति निर्माण का बल।",
        3: "Excessive (3x): अति-आत्म-आलोचना, कार्य-बोझ या भौतिक बेचैनी; वर्तमान क्षण का आनंद लेना सीखें।",
        4: "Extreme (4x+): कठोर मानसिक दबाव, हर चीज को नियंत्रित करने की जिद; सेवा और विश्वास से मन हल्का रखें।",
    },
    9: {
        0: "Missing (0x): दूसरों की सहायता और अपने लक्ष्यों के प्रति सक्रिय उत्साह बनाए रखें।",
        1: "Balanced (1x): साहस, मानवतावादी दृष्टिकोण और लक्ष्य के प्रति ऊर्जा।",
        2: "Strong (2x): उच्च बौद्धिक-क्रियात्मक ऊर्जा, नेतृत्व और संकट में अडिग साहस।",
        3: "Excessive (3x): आवेग, तीखी वाणी या क्रोध की अधिकता; नियमित व्यायाम और शांत संवाद अपनाएं।",
        4: "Extreme (4x+): विस्फोटक ऊर्जा, अधीरता या विवाद; ऊर्जा को खेल, रक्षा या कठिन तकनीकी लक्ष्यों में मोड़ें।",
    },
}

# ---------------------------------------------------------------------------
# 7. KATAPAYADI SANKHYA & SVARA SHASTRA / AVAKAHADA PHONETICS
# ---------------------------------------------------------------------------
# Classical Katapayadi consonant mapping (Devanagari & Romanized phonetic tokens)
DEVANAGARI_KATAPAYADI = {
    "क": 1, "ख": 2, "ग": 3, "घ": 4, "ङ": 5, "च": 6, "छ": 7, "ज": 8, "झ": 9, "ञ": 0,
    "ट": 1, "ठ": 2, "ड": 3, "ढ": 4, "ण": 5, "त": 6, "थ": 7, "द": 8, "ध": 9, "न": 0,
    "प": 1, "फ": 2, "ब": 3, "भ": 4, "म": 5,
    "य": 1, "र": 2, "ल": 3, "व": 4, "श": 5, "ष": 6, "स": 7, "ह": 8, "ळ": 3,
}

# Ordered longest-first Roman phonetic consonant clusters for accurate Indian name parsing
ROMAN_KATAPAYADI_TOKENS = [
    ("chh", 7), ("ksh", 6), ("dny", 0), ("gya", 8), ("shri", 2), ("shr", 2),
    ("kh", 2), ("gh", 4), ("ch", 6), ("jh", 9), ("th", 7), ("dh", 9),
    ("ph", 2), ("bh", 4), ("sh", 5), ("ng", 5), ("ny", 0),
    ("k", 1), ("q", 1), ("c", 1), ("g", 3), ("j", 8), ("z", 8),
    ("t", 6), ("d", 8), ("n", 0),
    ("p", 1), ("f", 2), ("b", 3), ("m", 5),
    ("y", 1), ("r", 2), ("l", 3), ("v", 4), ("w", 4), ("s", 7), ("h", 8),
]

# Avakahada Chakra prefix-to-Nakshatra/Rashi phonetic map (Muhurta Chintamani)
AVAKAHADA_PREFIXES = [
    (["chu", "che", "cho", "la"], "Ashwini", "Aries (मेष)", "Mars (मंगल)", "Ketu (केतु)"),
    (["li", "lu", "le", "lo"], "Bharani", "Aries (मेष)", "Mars (मंगल)", "Venus (शुक्र)"),
    (["a", "aa", "i", "ee", "u", "oo", "e"], "Krittika", "Aries/Taurus (मेष/वृषभ)", "Mars/Venus", "Sun (सूर्य)"),
    (["o", "va", "vi", "vu", "wa", "wi"], "Rohini", "Taurus (वृषभ)", "Venus (शुक्र)", "Moon (चंद्र)"),
    (["ve", "vo", "ka", "ki"], "Mrigashira", "Taurus/Gemini (वृषभ/मिथुन)", "Venus/Mercury", "Mars (मंगल)"),
    (["ku", "gha", "nga", "chha"], "Ardra", "Gemini (मिथुन)", "Mercury (बुध)", "Rahu (राहु)"),
    (["ke", "ko", "ha", "hi"], "Punarvasu", "Gemini/Cancer (मिथुन/कर्क)", "Mercury/Moon", "Jupiter (गुरु)"),
    (["hu", "he", "ho", "da"], "Pushya", "Cancer (कर्क)", "Moon (चंद्र)", "Saturn (शनि)"),
    (["di", "du", "de", "do"], "Ashlesha", "Cancer (कर्क)", "Moon (चंद्र)", "Mercury (बुध)"),
    (["ma", "mi", "mu", "me"], "Magha", "Leo (सिंह)", "Sun (सूर्य)", "Ketu (केतु)"),
    (["mo", "ta", "ti", "tu"], "Purva Phalguni", "Leo (सिंह)", "Sun (सूर्य)", "Venus (शुक्र)"),
    (["te", "to", "pa", "pi"], "Uttara Phalguni", "Leo/Virgo (सिंह/कन्या)", "Sun/Mercury", "Sun (सूर्य)"),
    (["pu", "sha", "na", "tha"], "Hasta", "Virgo (कन्या)", "Mercury (बुध)", "Moon (चंद्र)"),
    (["pe", "po", "ra", "ri"], "Chitra", "Virgo/Libra (कन्या/तुला)", "Mercury/Venus", "Mars (मंगल)"),
    (["ru", "re", "ro", "taa"], "Swati", "Libra (तुला)", "Venus (शुक्र)", "Rahu (राहु)"),
    (["ti", "tu", "te", "to", "vi"], "Vishakha", "Libra/Scorpio (तुला/वृश्चिक)", "Venus/Mars", "Jupiter (गुरु)"),
    (["na", "ni", "nu", "ne"], "Anuradha", "Scorpio (वृश्चिक)", "Mars (मंगल)", "Saturn (शनि)"),
    (["no", "ya", "yi", "yu"], "Jyeshtha", "Scorpio (वृश्चिक)", "Mars (मंगल)", "Mercury (बुध)"),
    (["ye", "yo", "bha", "bhi"], "Mula", "Sagittarius (धनु)", "Jupiter (गुरु)", "Ketu (केतु)"),
    (["bhu", "dha", "pha", "fa"], "Purva Ashadha", "Sagittarius (धनु)", "Jupiter (गुरु)", "Venus (शुक्र)"),
    (["bhe", "bho", "ja", "ji"], "Uttara Ashadha", "Sagittarius/Capricorn (धनु/मकर)", "Jupiter/Saturn", "Sun (सूर्य)"),
    (["khi", "khu", "khe", "kho", "ju", "je", "jo"], "Shravana", "Capricorn (मकर)", "Saturn (शनि)", "Moon (चंद्र)"),
    (["ga", "gi", "gu", "ge"], "Dhanishta", "Capricorn/Aquarius (मकर/कुंभ)", "Saturn (शनि)", "Mars (मंगल)"),
    (["go", "sa", "si", "su"], "Shatabhisha", "Aquarius (कुंभ)", "Saturn (शनि)", "Rahu (राहु)"),
    (["se", "so", "da", "di"], "Purva Bhadrapada", "Aquarius/Pisces (कुंभ/मीन)", "Saturn/Jupiter", "Jupiter (गुरु)"),
    (["du", "tha", "jha", "nya"], "Uttara Bhadrapada", "Pisces (मीन)", "Jupiter (गुरु)", "Saturn (शनि)"),
    (["de", "do", "cha", "chi", "ch"], "Revati", "Pisces (मीन)", "Jupiter (गुरु)", "Mercury (बुध)"),
]

SVARA_TATVA = {
    "A": ("Agni / Akasha (अग्नि/आकाश — सूर्य स्वर)", "नेतृत्व व स्पष्टता"),
    "E": ("Vayu (वायु — गतिशील स्वर)", "बौद्धिकता व अनुकूलन"),
    "I": ("Jala (जल — भावनात्मक स्वर)", "अंतर्ज्ञान व संवेदनशीलता"),
    "O": ("Prithvi (पृथ्वी — स्थिर स्वर)", "व्यावहारिकता व स्थायित्व"),
    "U": ("Akasha / Vayu (आकाश/वायु — विस्तार स्वर)", "उदारता व रचनात्मकता"),
}

# ---------------------------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------------------------
def reduce_chain(n):
    \"\"\"Reduce positive integer n to single digit 1..9, returning full reduction chain.\"\"\"
    n = abs(int(n))
    if n == 0:
        return [0]
    chain = [n]
    while n > 9:
        n = sum(map(int, str(n)))
        chain.append(n)
    return chain


def reduce_keep_master(n):
    \"\"\"Reduce integer n, noting Master numbers (11, 22, 33) and Karmic Debts (13, 14, 16, 19).\"\"\"
    chain = reduce_chain(n)
    masters = [x for x in chain if x in (11, 22, 33)]
    karmic = [x for x in chain if x in (13, 14, 16, 19)]
    return {
        "final": chain[-1],
        "chain": chain,
        "master_number": masters[0] if masters else None,
        "karmic_debt": karmic[0] if karmic else None,
    }


def word_score(w, table):
    return sum(table.get(c, 0) for c in w.upper() if c.isalpha())


def parse_hhmm(s):
    if not s:
        return None
    parts = s.strip().split(":")
    return int(parts[0]) * 60 + int(parts[1])


HONORIFIC_TITLES = {
    "dr", "dr.", "er", "er.", "ca", "ca.", "mr", "mr.", "mrs", "mrs.", "ms", "ms.",
    "miss", "prof", "prof.", "kumari", "km", "km.", "shri", "sri", "smt", "smt.",
    "chiranjiwi", "chiranjivi", "master", "baby", "sardar", "pandit", "pt", "pt.",
    "acharya", "swami", "col", "col.", "maj", "maj.", "capt", "capt.", "adv", "adv.",
}


def strip_honorific_title(full_name):
    \"\"\"Separate optional honorific prefix (Dr, Kumari, Shri, Chiranjiwi, etc.) from the given name.\"\"\"
    raw_words = [w for w in (full_name or "").strip().split() if any(c.isalpha() for c in w)]
    if not raw_words:
        return None, [], ""
    titles = []
    idx = 0
    while idx < len(raw_words) - 1 and raw_words[idx].lower().rstrip(".") in HONORIFIC_TITLES:
        titles.append(raw_words[idx])
        idx += 1
    clean_words = raw_words[idx:]
    title_str = " ".join(titles) if titles else None
    return title_str, clean_words, " ".join(raw_words)


def _is_true_sanskrit_conjunct(c1, c2):
    \"\"\"
    Determine whether two consecutive Roman consonant tokens (c1 followed by c2 before a vowel)
    form a true vowelless Sanskrit/Hindi onset conjunct (संयुक्ताक्षर — e.g. 'nd' in Satinder, 'ndr' in Devendra,
    'pr' in Preet, 'st' in Stuti) versus a morpheme/syllable boundary where Indian Roman spelling omits
    the inherent 'a' schwa vowel (e.g. 'r'+'b' in Gur-bani = गुरबानी, 'r'+'n' in Gur-naad = गुरनाद,
    'l'+'d' in Kul-deep = कुलदीप, 'r'+'p' in Har-preet = हरप्रीत).
    \"\"\"
    c1, c2 = c1.lower(), c2.lower()
    # 1. Geminate / doubled consonant (e.g. tt, dd, kk, ll, mm, nn, ss)
    if c1 == c2:
        return True
    # 2. Nasal (n, m) before a stop/affricate forms an anusvara/half-nasal conjunct (val=0 anyway)
    if c1 in ("n", "m", "ny") and c2 in (
        "k", "kh", "g", "gh", "ch", "chh", "j", "jh",
        "t", "th", "d", "dh", "p", "ph", "f", "b", "bh",
        "s", "sh", "tr", "dr",
    ):
        return True
    # 3. Consonant + semivowel ('y', 'v', 'w') onset cluster (e.g. vy, ty, dhy, sv, dv, tv, shv)
    if c2 in ("y", "v", "w"):
        return True
    # 4. Stop / Fricative + 'r' or 'l' onset cluster (e.g. pr, kr, tr, dr, br, bhr, gr, shr, sr, kl, pl, shl)
    if c2 in ("r", "l") and c1 in (
        "k", "kh", "g", "gh", "t", "th", "d", "dh",
        "p", "ph", "f", "b", "bh", "s", "sh", "v", "m",
    ):
        return True
    # 5. Sibilant ('s', 'sh') + stop/nasal onset cluster (e.g. st, sth, sk, sp, sph, sn, sm)
    if c1 in ("s", "sh") and c2 in ("k", "kh", "t", "th", "p", "ph", "n", "m", "v", "w", "r", "l"):
        return True
    # Otherwise (e.g. 'r' before 'b', 'n', 'm', 'j', 'k', 'g', 'p', 'd' in Gurbani, Gurnaad, Harpreet,
    # or 'l' before 'd', 'p', 'v' in Kuldeep, Baldev), c1 closes a syllable and carries an inherent 'a' vowel in Hindi!
    return False


def compute_katapayadi_and_svara(name):
    \"\"\"Compute classical Katapayadi Sankhya and Svara/Avakahada phonetics for the true given first name.\"\"\"
    if not name or not name.strip():
        return None
    title_prefix, clean_words, _ = strip_honorific_title(name)
    if not clean_words:
        return None
    first_word = clean_words[0]
    w_low = first_word.lower()

    # Check if Devanagari characters are present
    dev_digits = [DEVANAGARI_KATAPAYADI[ch] for ch in first_word if ch in DEVANAGARI_KATAPAYADI]
    if dev_digits:
        digits = dev_digits
    else:
        # Parse Roman phonetic syllables with Indian schwa-retention awareness
        i = 0
        raw_consonants = []
        vowels_rom = set("aeiouy")
        while i < len(w_low):
            if not w_low[i].isalpha():
                i += 1
                continue
            if w_low[i] in "aeiou":
                i += 1
                continue
            matched = False
            for tok, val in ROMAN_KATAPAYADI_TOKENS:
                if w_low.startswith(tok, i):
                    after = i + len(tok)
                    has_vowel_after = after < len(w_low) and w_low[after] in vowels_rom
                    raw_consonants.append((tok, val, has_vowel_after))
                    i = after
                    matched = True
                    break
            if not matched:
                i += 1
        # Apply "मिश्रिते तु परो हल् स्यात्" with Indian schwa-boundary detection:
        # A consonant without an explicit Roman vowel after it is only dropped if it forms a true
        # Sanskrit/Hindi onset conjunct with the following consonant.
        digits = []
        for idx, (tok, val, has_v) in enumerate(raw_consonants):
            if has_v or idx == len(raw_consonants) - 1:
                digits.append(val)
            else:
                next_tok = raw_consonants[idx + 1][0]
                if not _is_true_sanskrit_conjunct(tok, next_tok):
                    digits.append(val)
        if not digits and raw_consonants:
            digits = [raw_consonants[0][1]]

    # "अङ्कानां वामतो गतिः" (digits are read right-to-left)
    reversed_digits = list(reversed(digits))
    katapayadi_number = int("".join(map(str, reversed_digits))) if reversed_digits else 0
    mod9 = (katapayadi_number % 9) or (9 if katapayadi_number > 0 else 1)
    rashi_idx = (katapayadi_number % 12) or 12
    rashis = [
        "Aries (मेष)", "Taurus (वृषभ)", "Gemini (मिथुन)", "Cancer (कर्क)",
        "Leo (सिंह)", "Virgo (कन्या)", "Libra (तुला)", "Scorpio (वृश्चिक)",
        "Sagittarius (धनु)", "Capricorn (मकर)", "Aquarius (कुंभ)", "Pisces (मीन)",
    ]

    # Svara & Avakahada lookup
    first_vowel = next((c.upper() for c in first_word if c.upper() in VOWELS), "A")
    svara_elem, svara_meaning = SVARA_TATVA.get(first_vowel, SVARA_TATVA["A"])

    avakahada_match = {
        "matched_syllable": w_low[:2],
        "nakshatra": "General Nama-Nakshatra",
        "rashi": rashis[rashi_idx - 1],
        "rashi_lord": "Derived via Katapayadi",
        "nakshatra_lord": RULER[mod9],
    }
    # Match longest prefix first
    best_len = 0
    for prefs, nak_name, r_name, r_lord, n_lord in AVAKAHADA_PREFIXES:
        for p in prefs:
            if w_low.startswith(p) and len(p) > best_len:
                best_len = len(p)
                avakahada_match = {
                    "matched_syllable": p,
                    "nakshatra": nak_name,
                    "rashi": r_name,
                    "rashi_lord": r_lord,
                    "nakshatra_lord": n_lord,
                }

    return {
        "first_name": first_word,
        "stripped_honorific_title": title_prefix,
        "katapayadi_consonant_digits_ltr": digits,
        "katapayadi_reversed_number_rtl": katapayadi_number,
        "katapayadi_anka": mod9,
        "katapayadi_ruler": RULER[mod9],
        "katapayadi_ruler_hi": RULER_HI[mod9],
        "katapayadi_rashi": rashis[rashi_idx - 1],
        "svara_first_vowel": first_vowel,
        "svara_tatva": svara_elem,
        "svara_effect_hi": svara_meaning,
        "avakahada_nama_akshara": avakahada_match,
    }


def evaluate_name_audit(full_name, friendly_set, anti_set):
    \"\"\"Audit First Name vs Full Name (and Titled Name if an honorific like Dr./Kumari is present) with Chaldean 10-52 compound meanings.\"\"\"
    if not full_name or not full_name.strip():
        return None
    title_prefix, clean_words, raw_full_str = strip_honorific_title(full_name)
    if not clean_words:
        return None

    def analyze_segment(label, text):
        w_scores = [word_score(w, CH) for w in text.split()]
        total = sum(w_scores)
        red = reduce_keep_master(total)
        val = red["final"]
        lookup_comp = total
        if lookup_comp > 52:
            # First check if digit sum is in 10..52 (e.g. 56 -> 11), else step down by 9-octave into 10..52
            d_sum = sum(map(int, str(lookup_comp)))
            if 10 <= d_sum <= 52:
                lookup_comp = d_sum
            else:
                while lookup_comp > 52:
                    lookup_comp -= 9
        comp_info = CHALDEAN_COMPOUNDS_10_52.get(
            lookup_comp,
            {
                "title": f"Compound {total} -> {val} ({RULER[val]})",
                "status": "Neutral",
                "hi": f"कुल अंक {total} से मूलांक {val} ({RULER_HI[val]}) की ऊर्जा सक्रिय होती है।",
                "en": f"Compound {total} channels the planetary vibration of {val} ({RULER[val]}).",
            },
        )
        if val in friendly_set:
            alignment = "Harmonious / Friendly (मित्र अंक — शुभ)"
        elif val in anti_set:
            alignment = "Challenging / Anti-Number (विरोधी अंक — सावधानी)"
        else:
            alignment = "Neutral / Balanced (सम अंक — सामान्य)"

        return {
            "label": label,
            "name": text,
            "words": text.split(),
            "word_scores_chaldean": w_scores,
            "compound_number": total,
            "reduced_number": val,
            "reduction_chain": red["chain"],
            "ruler": RULER[val],
            "ruler_hi": RULER_HI[val],
            "compound_title": comp_info["title"],
            "compound_status": comp_info["status"],
            "compound_meaning_hi": comp_info["hi"],
            "compound_meaning_en": comp_info["en"],
            "alignment_with_birth_numbers": alignment,
        }

    given_first = clean_words[0]
    clean_full = " ".join(clean_words)
    first_audit = analyze_segment("First Name (प्रथम नाम — दैनिक पुकार व व्यक्तिगत ऊर्जा)", given_first)
    full_audit = analyze_segment("Full Name (पूर्ण नाम — आधिकारिक पहचान व भाग्य हस्ताक्षर)", clean_full)
    titled_audit = (
        analyze_segment("Titled Name (उपाधि सहित पूर्ण नाम — प्रोफेशनल ब्रांड व हस्ताक्षर)", raw_full_str)
        if title_prefix
        else None
    )

    # Comparison & actionable advice
    first_ok = first_audit["reduced_number"] in friendly_set and first_audit["compound_status"] != "Caution"
    full_ok = full_audit["reduced_number"] in friendly_set and full_audit["compound_status"] != "Caution"

    if first_ok and full_ok:
        verdict_hi = (
            f"प्रथम नाम '{given_first}' ({first_audit['compound_number']}/{first_audit['reduced_number']}) और पूर्ण नाम "
            f"'{clean_full}' ({full_audit['compound_number']}/{full_audit['reduced_number']}) दोनों आपके मूलांक-भाग्यांक के अनुकूल हैं। नाम बदलने की कोई आवश्यकता नहीं है।"
        )
    elif first_ok and not full_ok:
        verdict_hi = (
            f"आपका प्रथम नाम '{given_first}' ({first_audit['compound_number']}/{first_audit['reduced_number']}) शुभ व अनुकूल है, "
            f"जबकि पूर्ण नाम '{clean_full}' ({full_audit['compound_number']}/{full_audit['reduced_number']}) थोड़ा भारी/संघर्षपूर्ण है। "
            f"दैनिक व्यवहार और परिचय में प्रथम नाम '{given_first}' का अधिक प्रयोग करें; आधिकारिक दस्तावेजों में नाम बदलने की आवश्यकता नहीं है।"
        )
    elif not first_ok and full_ok:
        verdict_hi = (
            f"आपका पूर्ण नाम '{clean_full}' ({full_audit['compound_number']}/{full_audit['reduced_number']}) आपके भाग्यांक के साथ उत्तम सामंजस्य में है। "
            f"महत्वपूर्ण कार्यों, हस्ताक्षर और प्रोफाइल में हमेशा अपना पूर्ण नाम ('{clean_full}') ही लिखें।"
        )
    else:
        best_targets = sorted(list(friendly_set))
        verdict_hi = (
            f"प्रथम नाम '{given_first}' ({first_audit['compound_number']}/{first_audit['reduced_number']}) और पूर्ण नाम "
            f"'{clean_full}' ({full_audit['compound_number']}/{full_audit['reduced_number']}) में कर्म-संघर्ष की अधिकता है। "
            f"बिना सरकारी दस्तावेज बदले, अपने हस्ताक्षर या ब्रांड/प्रोफाइल को मित्र अंकों ({', '.join(map(str, best_targets))}; "
            f"विशेषकर यौगिक 15, 17, 19, 21, 23, 24, 27, 32, 37) के अनुरूप संरेखित करना सहायक रहेगा।"
        )

    if titled_audit:
        verdict_hi += (
            f" उपाधि सहित नाम ('{raw_full_str}') का यौगिक अंक {titled_audit['compound_number']} → मूलांक {titled_audit['reduced_number']} "
            f"({titled_audit['ruler_hi']} — {titled_audit['alignment_with_birth_numbers']}) बनता है।"
        )

    res = {
        "stripped_honorific_title": title_prefix,
        "first_name_audit": first_audit,
        "full_name_audit": full_audit,
        "verdict_hi": verdict_hi,
        "recommended_lucky_compounds": [
            {"compound": c, "single": reduce_chain(c)[-1], "title": CHALDEAN_COMPOUNDS_10_52[c]["title"]}
            for c in (15, 17, 19, 21, 23, 24, 27, 32, 33, 37, 41, 45, 46, 50, 51)
            if reduce_chain(c)[-1] in friendly_set
        ],
    }
    if titled_audit:
        res["titled_full_name_audit"] = titled_audit
    return res


def _add_calendar_years_date(d, years):
    \"\"\"Add exact integer calendar years to a date, handling Feb 29 leap birthdays cleanly.\"\"\"
    target_year = d.year + int(years)
    try:
        return d.replace(year=target_year)
    except ValueError:
        # Feb 29 -> Feb 28 in non-leap year
        return d.replace(year=target_year, month=2, day=28)


def compute_vedic_45yr_dasha(dob_date, mulank, target_date=None):
    \"\"\"Compute the 45-year Vedic Numerology Mahadasha & Antardasha cycle + Weekday-linked Annual Dasha with exact birthday alignment.\"\"\"
    if target_date is None:
        target_date = date.today()

    # 1. 45-Year Mahadasha & Antardasha Tree (covering 90 years from birth with exact calendar birthday boundaries)
    cur_date = dob_date
    cum_years = 0
    mahadashas = []
    active_maha = None
    active_antar = None

    for cycle in range(1, 3):  # Two 45-year cycles = 90 years
        for step in range(9):
            m_num = ((mulank - 1 + step) % 9) + 1
            duration_years = m_num  # Planet N runs for N years! Total = 1+2+..+9 = 45 years
            next_cum_years = cum_years + duration_years
            m_end = _add_calendar_years_date(dob_date, next_cum_years)
            total_maha_days = (m_end - cur_date).days

            # Antardashas inside Mahadasha m_num: sub-lord a_num runs for (m_num * a_num / 45) of the Mahadasha span
            a_cur = cur_date
            cum_weight = 0
            antardashas = []
            for a_step in range(9):
                a_num = ((m_num - 1 + a_step) % 9) + 1
                cum_weight += a_num
                if a_step == 8:
                    a_end = m_end
                else:
                    offset_days = int(round(total_maha_days * (cum_weight / 45.0)))
                    a_end = cur_date + timedelta(days=offset_days)
                a_days = (a_end - a_cur).days
                antar_entry = {
                    "antar_number": a_num,
                    "antar_ruler": RULER[a_num],
                    "antar_ruler_hi": RULER_HI[a_num],
                    "start": a_cur.isoformat(),
                    "end": a_end.isoformat(),
                    "duration_months": round(a_days / 30.437, 1),
                }
                antardashas.append(antar_entry)
                if a_cur <= target_date < a_end:
                    active_antar = antar_entry
                a_cur = a_end

            maha_entry = {
                "cycle": cycle,
                "maha_number": m_num,
                "maha_ruler": RULER[m_num],
                "maha_ruler_hi": RULER_HI[m_num],
                "duration_years": duration_years,
                "start": cur_date.isoformat(),
                "end": m_end.isoformat(),
                "age_start": cum_years,
                "age_end": next_cum_years,
                "antardashas": antardashas,
            }
            mahadashas.append(maha_entry)
            if cur_date <= target_date < m_end:
                active_maha = maha_entry
            cur_date = m_end
            cum_years = next_cum_years


    # 2. Weekday-Linked Vedic Annual Dasha (Varsha Dasha / Pratyantardasha) for current_year - 1 .. current_year + 5
    # Python weekday(): Monday=0 .. Sunday=6
    # Vedic Weekday Graha-Anka: Monday=2 (Moon), Tuesday=9 (Mars), Wednesday=5 (Mercury),
    # Thursday=3 (Jupiter), Friday=6 (Venus), Saturday=8 (Saturn), Sunday=1 (Sun)
    WEEKDAY_ANKA = {
        0: (2, "Monday (सोमवार — चंद्र)"),
        1: (9, "Tuesday (मंगलवार — मंगल)"),
        2: (5, "Wednesday (बुधवार — बुध)"),
        3: (3, "Thursday (गुरुवार — गुरु)"),
        4: (6, "Friday (शुक्रवार — शुक्र)"),
        5: (8, "Saturday (शनिवार — शनि)"),
        6: (1, "Sunday (रविवार — सूर्य)"),
    }

    annual_dashas = []
    active_annual = None
    cy = target_date.year
    for yr in range(cy - 1, cy + 6):
        try:
            bday = date(yr, dob_date.month, dob_date.day)
        except ValueError:
            bday = date(yr, dob_date.month, 28)
        try:
            next_bday = date(yr + 1, dob_date.month, dob_date.day)
        except ValueError:
            next_bday = date(yr + 1, dob_date.month, 28)

        wd_num, wd_label = WEEKDAY_ANKA[bday.weekday()]
        yr_last2 = yr % 100
        # Classical Vedic Varsha Dasha formula: Day + Month + Target_Year_Last_2_Digits + Birthday_Weekday_Anka
        vedic_varsha_total = dob_date.day + dob_date.month + yr_last2 + wd_num
        vedic_varsha_num = reduce_chain(vedic_varsha_total)[-1]
        # Western/Standard Personal Year: Day + Month + sum_digits(Year)
        personal_yr_num = reduce_chain(dob_date.day + dob_date.month + sum(map(int, str(yr))))[-1]

        entry = {
            "year": yr,
            "period_start": bday.isoformat(),
            "period_end": next_bday.isoformat(),
            "birthday_weekday": wd_label,
            "weekday_anka": wd_num,
            "vedic_annual_dasha_number": vedic_varsha_num,
            "vedic_annual_dasha_ruler": RULER[vedic_varsha_num],
            "vedic_annual_dasha_ruler_hi": RULER_HI[vedic_varsha_num],
            "personal_year_number": personal_yr_num,
            "personal_year_ruler": RULER[personal_yr_num],
            "theme_hi": GRAHA_PROFILE[vedic_varsha_num]["archetype_hi"],
        }
        annual_dashas.append(entry)
        if bday <= target_date < next_bday:
            active_annual = entry

    return {
        "system": "45-Year Vedic Graha-Anka Mahadasha (1+2+3+4+5+6+7+8+9 = 45 Years) + Weekday-Linked Varsha Dasha",
        "target_date": target_date.isoformat(),
        "active_mahadasha": {k: v for k, v in (active_maha or {}).items() if k != "antardashas"},
        "active_antardasha": active_antar,
        "active_annual_dasha": active_annual,
        "annual_dasha_timeline": annual_dashas,
        "mahadasha_timeline": mahadashas,
    }


def build_century_free_vedic_grid(d, mth, y, mulank, bhagyank, active_maha_num=None, active_annual_num=None):
    \"\"\"Build the authentic Century-Free Vedic Surya Grid (3-1-9 / 6-7-5 / 2-8-4) and evaluate all 37 Vedic Yogas.\"\"\"
    # Digits included in Century-Free Vedic Grid:
    # 1. Day digits (nonzero)
    # 2. Month digits (nonzero)
    # 3. Last two digits of Year (nonzero) -- century digits (19/20) are strictly excluded!
    # 4. Mulank (if day > 9, otherwise already counted once in day digits)
    # 5. Bhagyank (always added as destiny anchor)
    day_digits = [int(c) for c in str(d) if c != "0"]
    month_digits = [int(c) for c in str(mth) if c != "0"]
    year_last2_str = f"{y % 100:02d}" if y is not None else ""
    year_last2_digits = [int(c) for c in year_last2_str if c != "0"]

    natal_digits = list(day_digits) + list(month_digits) + list(year_last2_digits)
    if d > 9:
        natal_digits.append(mulank)
    if y is not None:
        natal_digits.append(bhagyank)

    counts = {i: natal_digits.count(i) for i in range(1, 10)}
    present_set = {i for i, c in counts.items() if c > 0}
    missing_list = [i for i, c in counts.items() if c == 0]

    # Visual 3x3 matrix representation (3-1-9 / 6-7-5 / 2-8-4)
    visual_rows = []
    for row in VEDIC_GRID_LAYOUT:
        visual_rows.append([
            {
                "cell_number": num,
                "ruler": RULER[num],
                "ruler_hi": RULER_HI[num],
                "count": counts[num],
                "display": str(num) * counts[num] if counts[num] > 0 else "·",
                "dasha_overlay": [
                    tag for tag, dn in (("MD", active_maha_num), ("AD", active_annual_num)) if dn == num
                ],
            }
            for num in row
        ])

    # Evaluate all 37 Vedic Yogas
    active_yogas = []
    partial_8_planes = []
    for yg in VEDIC_37_YOGAS:
        pat = yg["pattern"]
        have = [x for x in pat if x in present_set]
        if len(have) == len(pat):
            # Weight strength by repetition count of constituent numbers
            total_reps = sum(counts[x] for x in pat)
            active_yogas.append({
                **yg,
                "status": "Active / Complete (पूर्ण सक्रिय योग)",
                "total_digit_repetitions": total_reps,
            })
        elif yg["id"] <= 8 and len(have) == 2:
            missing_in_plane = [x for x in pat if x not in present_set][0]
            partial_8_planes.append({
                **yg,
                "status": "Partial (2/3 — 67%)",
                "present_numbers": have,
                "missing_number": missing_in_plane,
                "activated_by_dasha": missing_in_plane in (active_maha_num, active_annual_num),
            })

    return {
        "grid_name": "Vedic Surya Grid (वैदिक सूर्य यंत्र ग्रिड: 3-1-9 / 6-7-5 / 2-8-4 — Century-Free)",
        "layout": VEDIC_GRID_LAYOUT,
        "century_digits_excluded": str(y)[:2] if (y and y >= 1000) else None,
        "input_breakdown": {
            "day_digits": day_digits,
            "month_digits": month_digits,
            "year_last_two_digits": year_last2_digits,
            "mulank_added": mulank if d > 9 else "(included in single-digit day)",
            "bhagyank_added": bhagyank if y is not None else None,
            "all_natal_grid_digits": natal_digits,
        },
        "digit_counts": counts,
        "present_numbers": sorted(list(present_set)),
        "missing_numbers": missing_list,
        "visual_grid": visual_rows,
        "vedic_yogas_summary": {
            "total_catalog_yogas": len(VEDIC_37_YOGAS),
            "active_count": len(active_yogas),
            "active_yogas": active_yogas,
            "nearly_complete_primary_planes": partial_8_planes,
        },
    }


def build_loshu_and_repetitions(d, mth, y, mulank, bhagyank, gender="male"):
    \"\"\"Build comparative Lo Shu Grid (4-9-2 / 3-5-7 / 8-1-6) with Kua and 1x/2x/3x/4x+ repetition diagnostics.\"\"\"
    full_str = f"{y or ''}{mth:02d}{d:02d}"
    raw_digits = [int(c) for c in full_str if c.isdigit() and c != "0"]
    if d > 9:
        raw_digits.append(mulank)
    if y is not None:
        raw_digits.append(bhagyank)

    # Kua Number (1900-1999 vs 2000+ century rule, and 5 -> 2 male / 8 female)
    kua = None
    if y is not None:
        y_sum = reduce_chain(y)[-1]
        if y >= 2000:
            k_male = reduce_chain(10 - y_sum)[-1]
            k_female = reduce_chain(y_sum + 5)[-1]
        else:
            k_male = reduce_chain(11 - y_sum)[-1]
            k_female = reduce_chain(y_sum + 4)[-1]
        if k_male == 5:
            k_male = 2
        if k_female == 5:
            k_female = 8
        kua = {
            "male": k_male,
            "female": k_female,
            "selected_gender": gender,
            "active_kua": k_female if str(gender).lower().startswith("f") else k_male,
        }

    counts = {i: raw_digits.count(i) for i in range(1, 10)}
    present_set = {i for i, c in counts.items() if c > 0}

    planes_eval = []
    for p_name, pat, meaning_hi in LOSHU_PLANES:
        have = [x for x in pat if x in present_set]
        pct = round(len(have) / 3 * 100)
        planes_eval.append({
            "plane": p_name,
            "pattern": pat,
            "present": have,
            "missing": [x for x in pat if x not in present_set],
            "completion_percent": pct,
            "status": "Complete (100%)" if pct == 100 else f"Partial ({pct}%)" if pct > 0 else "Missing (0%)",
            "meaning_hi": meaning_hi,
        })

    # Repetition & Missing Diagnostics (0x, 1x, 2x, 3x, 4x+)
    repetition_diagnostics = {}
    over_repeated_alerts = []
    for num in range(1, 10):
        c = counts[num]
        tier = min(c, 4)
        rule_text = REPETITION_RULES[num][tier]
        repetition_diagnostics[num] = {
            "number": num,
            "ruler": RULER[num],
            "ruler_hi": RULER_HI[num],
            "count": c,
            "tier": "Missing (0x)" if c == 0 else "Balanced (1x)" if c == 1 else "Strong (2x)" if c == 2 else "Excessive (3x)" if c == 3 else f"Extreme ({c}x)",
            "diagnostic_hi": rule_text,
        }
        if c >= 3:
            over_repeated_alerts.append(repetition_diagnostics[num])

    return {
        "grid_name": "Lo Shu Grid (लो-शू ग्रिड: 4-9-2 / 3-5-7 / 8-1-6 — Full YYYY-MM-DD)",
        "layout": LOSHU_LAYOUT,
        "all_loshu_digits": raw_digits,
        "digit_counts": counts,
        "kua_number": kua,
        "planes_of_expression": planes_eval,
        "repetition_diagnostics": repetition_diagnostics,
        "over_repetition_alerts_3x_plus": over_repeated_alerts,
    }


def compute_pythagorean_and_pinnacles(name, d, mth, y, cy):
    \"\"\"Compute Pythagorean Expression/Soul Urge/Personality, 4 Life Pinnacles & Challenges, and 12 Personal Months.\"\"\"
    pyth = None
    if name and name.strip():
        words = name.strip().split()
        exp_words = [word_score(w, PY) for w in words]
        exp_tot = sum(exp_words)
        soul_tot = sum(PY.get(c, 0) for c in name.upper() if c in VOWELS)
        pers_tot = sum(PY.get(c, 0) for c in name.upper() if c.isalpha() and c not in VOWELS)

        exp_red = reduce_keep_master(exp_tot)
        soul_red = reduce_keep_master(soul_tot)
        pers_red = reduce_keep_master(pers_tot)

        pyth = {
            "expression_destiny": {
                "total": exp_tot,
                "value": exp_red["final"],
                "chain": exp_red["chain"],
                "master": exp_red["master_number"],
                "ruler": RULER.get(exp_red["final"]),
            },
            "soul_urge_hearts_desire": {
                "total": soul_tot,
                "value": soul_red["final"],
                "chain": soul_red["chain"],
                "master": soul_red["master_number"],
                "ruler": RULER.get(soul_red["final"]),
            },
            "personality_outer_persona": {
                "total": pers_tot,
                "value": pers_red["final"],
                "chain": pers_red["chain"],
                "master": pers_red["master_number"],
                "ruler": RULER.get(pers_red["final"]),
            },
        }

    # 4 Pinnacles & 4 Challenges
    pinnacles = None
    if y is not None:
        m_r = reduce_chain(mth)[-1]
        d_r = reduce_chain(d)[-1]
        y_r = reduce_chain(y)[-1]
        lp = reduce_chain(m_r + d_r + y_r)[-1]

        p1 = reduce_keep_master(m_r + d_r)
        p2 = reduce_keep_master(d_r + y_r)
        p3 = reduce_keep_master(p1["final"] + p2["final"])
        p4 = reduce_keep_master(m_r + y_r)

        c1 = abs(m_r - d_r)
        c2 = abs(d_r - y_r)
        c3 = abs(c1 - c2)
        c4 = abs(m_r - y_r)

        p1_end = 36 - lp
        p2_end = p1_end + 9
        p3_end = p2_end + 9

        pinnacles = [
            {"stage": 1, "ages": f"0 to {p1_end}", "years": f"{y}–{y + p1_end}", "pinnacle": p1["final"], "master": p1["master_number"], "pinnacle_ruler": RULER[p1["final"]], "challenge": c1},
            {"stage": 2, "ages": f"{p1_end + 1} to {p2_end}", "years": f"{y + p1_end + 1}–{y + p2_end}", "pinnacle": p2["final"], "master": p2["master_number"], "pinnacle_ruler": RULER[p2["final"]], "challenge": c2},
            {"stage": 3, "ages": f"{p2_end + 1} to {p3_end}", "years": f"{y + p2_end + 1}–{y + p3_end}", "pinnacle": p3["final"], "master": p3["master_number"], "pinnacle_ruler": RULER[p3["final"]], "challenge": c3},
            {"stage": 4, "ages": f"{p3_end + 1}+", "years": f"{y + p3_end + 1} onwards", "pinnacle": p4["final"], "master": p4["master_number"], "pinnacle_ruler": RULER[p4["final"]], "challenge": c4},
        ]

    # Personal Year & 12 Personal Months
    py_cur = reduce_chain(d + mth + sum(map(int, str(cy))))[-1]
    month_names_hi = [
        "जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून",
        "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर",
    ]
    personal_months = []
    for m_idx in range(1, 13):
        pm = reduce_chain(py_cur + m_idx)[-1]
        personal_months.append({
            "month": m_idx,
            "month_name_hi": month_names_hi[m_idx - 1],
            "personal_month_number": pm,
            "ruler": RULER[pm],
            "ruler_hi": RULER_HI[pm],
        })

    return pyth, pinnacles, personal_months


def cross_verify_with_chart(mulank, bhagyank, chart_data):
    \"\"\"Cross-verify Mulank and Bhagyank planetary rulers against actual natal D1/D9/SAV chart data.\"\"\"
    if not chart_data or "planets" not in chart_data:
        return None
    planets = chart_data["planets"]
    sav = chart_data.get("ashtakavarga", {}).get("sarvashtakavarga_houses", {})

    def check_ruler(role_label, num):
        p_name = RULER[num]
        p_info = planets.get(p_name, {})
        h = p_info.get("house")
        dig = p_info.get("dignity") or "neutral/normal"
        d9_s = p_info.get("d9_sign")
        d9_d = p_info.get("d9_dignity") or ""
        retro = p_info.get("retrograde", False)
        combust = p_info.get("combust", False)
        vargottama = p_info.get("vargottama", False)
        shadbala_ratio = p_info.get("shadbala_ratio")
        house_sav = sav.get(str(h)) or sav.get(h)

        strength_tags = []
        if dig in ("exalted", "own sign", "moolatrikona"):
            strength_tags.append(f"D1 {dig}")
        if vargottama:
            strength_tags.append("Vargottama (D1=D9)")
        if d9_d in ("exalted", "own sign"):
            strength_tags.append(f"D9 {d9_d}")
        if retro and p_name not in ("Rahu", "Ketu"):
            strength_tags.append("Vakri (High Cheshta Bala)")
        if combust:
            strength_tags.append("Combust (Asta)")

        is_strong = (
            dig in ("exalted", "own sign", "moolatrikona")
            or vargottama
            or d9_d in ("exalted", "own sign")
            or (shadbala_ratio and shadbala_ratio >= 1.0)
        ) and dig != "debilitated"

        verdict_hi = (
            f"{role_label} {num} का स्वामी ग्रह **{RULER_HI[num]}** जन्म कुंडली (D1) में **भाव {h} ({p_info.get('sign')})** में "
            f"**{dig}** अवस्था में तथा नवांश (D9) में **{d9_s}** राशि में स्थित है। "
            + (
                f"कुंडली में {RULER_HI[num]} बली होने के कारण अंक {num} के उच्च और सकारात्मक गुण (नेतृत्व/स्थायित्व/सफलता) पूर्ण रूप से फलित होते हैं।"
                if is_strong
                else f"कुंडली में {RULER_HI[num]} को अतिरिक्त बल व अनुशासन की आवश्यकता है, अतः अंक {num} के परिणाम धैर्य और सचेत प्रयास से ही खुलते हैं।"
            )
        )

        return {
            "role": role_label,
            "number": num,
            "planet": p_name,
            "planet_hi": RULER_HI[num],
            "d1_sign": p_info.get("sign"),
            "d1_house": h,
            "d1_dignity": dig,
            "d9_sign": d9_s,
            "d9_dignity": d9_d,
            "vargottama": vargottama,
            "retrograde": retro,
            "combust": combust,
            "shadbala_ratio": shadbala_ratio,
            "house_sav_bindus": house_sav,
            "strength_tags": strength_tags,
            "natal_support_strong": is_strong,
            "synthesis_hi": verdict_hi,
        }

    return {
        "mulank_chart_synergy": check_ruler("मूलांक (Driver)", mulank),
        "bhagyank_chart_synergy": check_ruler("भाग्यांक (Conductor)", bhagyank),
    }


MOBILE_FRICTION_PAIRS = {
    "18": "सूर्य-शनि संघर्ष (पिता/बॉस/सरकारी विभाग से मतभेद व रक्तचाप/अधिकार संघर्ष)",
    "81": "शनि-सूर्य संघर्ष (उच्चाधिकारियों से टकराव, कानूनी/सरकारी अड़चन व कठोर परिश्रम)",
    "28": "चंद्र-शनि विष-योग (मानसिक तनाव, कार्य में विलंब व स्वास्थ्य/संबंधों में भारीपन)",
    "82": "शनि-चंद्र विष-योग (अकारण चिंता, भावनात्मक थकान व नकदी प्रवाह में रुकावट)",
    "48": "राहु-शनि शापित युति (अचानक कानूनी/वित्तीय उलझन, दीर्घकालीन संघर्ष व उधार फँसना)",
    "84": "शनि-राहु संघर्ष (रोग/ऋण/कोर्ट-कचहरी की लंबी प्रक्रिया व अनावश्यक बाधाएं)",
    "24": "चंद्र-राहु ग्रहण दोष (अति-चिंतन, अनिद्रा, भ्रम व निर्णय में अस्थिरता)",
    "42": "राहु-चंद्र ग्रहण दोष (मन में बेचैनी, गुप्त शत्रु व भावनात्मक उतार-चढ़ाव)",
    "63": "शुक्र-गुरु वैचारिक द्वंद्व (जीवनसाथी/साझेदार से वैचारिक मतभेद व सिद्धांत बनाम व्यवहार का टकराव)",
    "36": "गुरु-शुक्र वैचारिक द्वंद्व (स्वाभिमान के कारण संबंधों में दूरी व पारिवारिक खिंचाव)",
    "68": "शुक्र-शनि अवरोध (दांपत्य/कमर-पैर/किडनी संबंधी कष्ट व सुख में देरी)",
    "86": "शनि-शुक्र अवरोध (संबंधों में ठंडापन व विलासिता/वाहन पर अनचाहा खर्च)",
    "78": "केतु-शनि वैराग्य/बाधा (अकेलापन, जोड़ों का दर्द व कार्यों में अचानक रुकावट)",
    "87": "शनि-केतु अवरोध (पेशेवर जीवन में बार-बार दिशा परिवर्तन व गुप्त तनाव)",
    "14": "सूर्य-राहु ग्रहण (प्रतिष्ठा पर अचानक आक्षेप व सरकारी/कानूनी सतर्कता आवश्यक)",
    "41": "राहु-सूर्य उतार-चढ़ाव (अचानक लाभ के बाद विवाद या ऋण का दबाव)",
    "27": "चंद्र-केतु विरक्ति (भावनात्मक अलगाव व मन में अज्ञात भय)",
    "72": "केतु-चंद्र अंतर्मुखता (अति-संवेदनशीलता व मूड स्विंग्स)",
}

MOBILE_AUSPICIOUS_PAIRS = {
    "19": "सूर्य-मंगल राजयोग (प्रचंड नेतृत्व, प्रशासनिक विजय, साहस व उच्च पद)",
    "91": "मंगल-सूर्य विजय योग (निर्भीक निर्णय क्षमता, सरकारी/भूमि कार्यों में सफलता)",
    "13": "सूर्य-गुरु राजयोग (सम्मान, ज्ञान, सलाहकार/चिकित्सा/प्रशासन में उच्च प्रतिष्ठा)",
    "31": "गुरु-सूर्य धर्म-तेज योग (समाज में आदर, वरिष्ठों का सहयोग व स्थायी उन्नति)",
    "15": "सूर्य-बुध बुधादित्य योग (तीव्र बुद्धि, व्यापारिक कौशल व संवाद से लाभ)",
    "51": "बुध-सूर्य वाणिज्य योग (तेज नकदी प्रवाह, प्रबंधन व स्वतंत्र व्यवसाय में उन्नति)",
    "35": "गुरु-बुध ज्ञान-व्यापार योग (शिक्षा, बैंकिंग, कंसल्टेंसी व धन प्रबंधन में श्रेष्ठ)",
    "53": "बुध-गुरु समृद्धि योग (संतुलित निर्णय, लेखन/सलाह व आर्थिक स्थिरता)",
    "56": "बुध-शुक्र लक्ष्मी-व्यापार योग (आकर्षण, ब्रांडिंग, मीडिया/चिकित्सा/लग्ज़री से धन लाभ)",
    "65": "शुक्र-बुध वैभव योग (सुख-सुविधा, मधुर वाणी व व्यापारिक विस्तार)",
    "39": "गुरु-मंगल धर्म-कर्म योग (ऊर्जावान नेतृत्व, भूमि/प्रशासन व नैतिक विजय)",
    "93": "मंगल-गुरु पराक्रम योग (साहसिक कार्य, न्याय व संपत्ति में वृद्धि)",
    "59": "बुध-मंगल तकनीकी/व्यापारिक गति (त्वरित निर्णय, सर्जरी/इंजीनियरिंग/ट्रेडिंग में सफलता)",
    "95": "मंगल-बुध कार्य-सिद्धि योग (प्रतिस्पर्धा में विजय व त्वरित क्रियान्वयन)",
    "23": "चंद्र-गुरु गजकेसरी योग (शांत चित्त, लोक-सम्मान व पारिवारिक सुख)",
    "32": "गुरु-चंद्र शुभ योग (सौम्य व्यक्तित्व, विश्वास व स्थायी ग्राहक/संबंध)",
    "69": "शुक्र-मंगल आकर्षण योग (कला, सौंदर्य, रियल एस्टेट व उत्साहपूर्ण जीवनशैली)",
    "96": "मंगल-शुक्र वैभव-उत्साह योग (भौतिक सुख-साधन व सामाजिक लोकप्रियता)",
}


def evaluate_mobile_number(mobile_str, mulank, bhagyank, friendly_set, anti_set):
    \"\"\"
    Comprehensive Vedic Anka-Jyotish Mobile Number Audit:
    - Extracts core 10-digit mobile number (stripping +91 / country code)
    - Computes compound sum, single-digit root, and last-4-digits vibration
    - Detects digit frequency overloads (3x..7x+ repetitions) and zero pitfalls
    - Scans adjacent 2-digit pairs for classical friction pairs (18/81, 28/82, 48/84, etc.) and auspicious pairs
    - Recommends harmonious mobile totals & remedies aligned with Mulank and Bhagyank
    \"\"\"
    if not mobile_str or not str(mobile_str).strip():
        return None
    raw_digits = [ch for ch in str(mobile_str) if ch.isdigit()]
    if not raw_digits:
        return None
    # Strip leading country code 91 or 0 if more than 10 digits
    if len(raw_digits) == 12 and raw_digits[0] == "9" and raw_digits[1] == "1":
        core_digits = raw_digits[2:]
    elif len(raw_digits) == 11 and raw_digits[0] == "0":
        core_digits = raw_digits[1:]
    else:
        core_digits = raw_digits[-10:] if len(raw_digits) > 10 else raw_digits

    core_str = "".join(core_digits)
    ints = [int(x) for x in core_digits]
    total_compound = sum(ints)
    red = reduce_keep_master(total_compound)
    root_num = red["final"]

    last4_str = core_str[-4:]
    last4_sum = sum(int(x) for x in last4_str)
    last4_root = reduce_chain(last4_sum)[-1] if last4_sum > 0 else 0

    # Frequency analysis
    counts = {d: ints.count(d) for d in range(10)}
    over_repeated = []
    for d, cnt in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
        if cnt >= 3:
            ruler_label = "शून्य/आकाश (Zero Amplifier)" if d == 0 else f"{RULER_HI[d]} ({RULER[d]})"
            if d == 8:
                warn_hi = f"अंक 8 ({ruler_label}) {cnt} बार आया है — अत्यधिक शनि प्रभाव से हर कार्य में कड़ा संघर्ष, देरी, रक्तचाप/जोड़ों में तनाव व कानूनी/सरकारी अड़चनें बढ़ती हैं।"
            elif d == 4:
                warn_hi = f"अंक 4 ({ruler_label}) {cnt} बार आया है — राहु की अधिकता से अचानक उतार-चढ़ाव, भ्रम व अनावश्यक विवाद उत्पन्न होते हैं।"
            elif d == 0:
                warn_hi = f"शून्य (0) {cnt} बार आया है — यह पास वाले अंक के संघर्ष को कई गुना बढ़ाता है और मेहनत का फल रुक-रुक कर देता है।"
            elif d in (1, 3, 5, 6, 9):
                warn_hi = f"अंक {d} ({ruler_label}) {cnt} बार आया है — इस ग्रह की ऊर्जा का अतिरेक (Over-amplification) है; संतुलन बनाए रखें।"
            else:
                warn_hi = f"अंक {d} ({ruler_label}) {cnt} बार दोहराया गया है — मानसिक/भावनात्मक संवेदनशीलता अधिक रहेगी।"
            over_repeated.append({
                "digit": d,
                "count": cnt,
                "ruler": "Zero" if d == 0 else RULER[d],
                "ruler_hi": ruler_label,
                "effect_hi": warn_hi,
            })

    # Adjacent pair scan (including pair across 0, e.g. 8-0-8 acts as amplified 88)
    friction_found = []
    auspicious_found = []
    seen_f = set()
    seen_a = set()
    for idx in range(len(core_str) - 1):
        pair = core_str[idx:idx + 2]
        if pair in MOBILE_FRICTION_PAIRS and pair not in seen_f:
            seen_f.add(pair)
            friction_found.append({"pair": pair, "meaning_hi": MOBILE_FRICTION_PAIRS[pair]})
        if pair in MOBILE_AUSPICIOUS_PAIRS and pair not in seen_a:
            seen_a.add(pair)
            auspicious_found.append({"pair": pair, "meaning_hi": MOBILE_AUSPICIOUS_PAIRS[pair]})

    # Alignment with native's Mulank & Bhagyank
    if root_num in friendly_set and not friction_found and not any(x["digit"] in (4, 8, 0) and x["count"] >= 3 for x in over_repeated):
        status = "Highly Auspicious (अति शुभ व भाग्योदयकारी)"
    elif root_num in anti_set or any(x["digit"] in (8, 4) and x["count"] >= 4 for x in over_repeated) or len(friction_found) >= 2:
        status = "Challenging / High Friction (संघर्षपूर्ण — परिवर्तन अथवा सहायक नंबर की सलाह)"
    else:
        status = "Mixed / Moderate (मिश्रित प्रभाव — आंशिक संशोधन उपयोगी)"

    best_targets = sorted(list(friendly_set)) if friendly_set else [1, 3, 5, 6]
    rec_compounds = [c for c in (19, 23, 24, 32, 33, 37, 41, 42, 45, 46, 50, 51) if reduce_chain(c)[-1] in best_targets]

    verdict_parts = [
        f"मोबाइल नंबर **{core_str}** का कुल योग **{total_compound} → मूलांक {root_num} ({RULER_HI[root_num]})** है तथा अंतिम 4 अंकों ({last4_str}) का योग **{last4_sum} → {last4_root}** है।"
    ]
    if root_num in friendly_set:
        verdict_parts.append(f"कुल मूलांक {root_num} आपके मूलांक ({mulank}) व भाग्यांक ({bhagyank}) का मित्र अंक है।")
    elif root_num in anti_set:
        verdict_parts.append(f"कुल मूलांक {root_num} ({RULER_HI[root_num]}) आपके जन्म-अंकों ({mulank}/{bhagyank}) के साथ विरोधी/संघर्षपूर्ण समीकरण बनाता है।")
    if over_repeated:
        verdict_parts.append("आवृत्ति विश्लेषण: " + " ".join(x["effect_hi"] for x in over_repeated))
    if friction_found:
        f_list = ", ".join(f"{x['pair']} ({x['meaning_hi']})" for x in friction_found)
        verdict_parts.append(f"संघर्षकारी अंक-युग्म (Friction Pairs): {f_list}।")
    if auspicious_found:
        a_list = ", ".join(f"{x['pair']} ({x['meaning_hi']})" for x in auspicious_found)
        verdict_parts.append(f"शुभ अंक-युग्म: {a_list}।")
    verdict_parts.append(
        f"सुझाव: आधिकारिक व व्यावसायिक कार्यों (WhatsApp/Business/Banking) के लिए ऐसा मोबाइल नंबर रखें जिसका कुल योग मित्र अंकों "
        f"**{', '.join(map(str, best_targets))}** (विशेषकर यौगिक **{', '.join(map(str, rec_compounds[:6]))}**) पर आए तथा जिसमें 8, 4 और 0 की अधिकता या 18/81, 28/82, 48/84 युग्म न हों।"
    )

    return {
        "input_mobile": str(mobile_str),
        "core_10_digits": core_str,
        "total_compound": total_compound,
        "reduced_root_number": root_num,
        "reduction_chain": red["chain"],
        "ruler": RULER[root_num],
        "ruler_hi": RULER_HI[root_num],
        "last_4_digits": last4_str,
        "last_4_compound": last4_sum,
        "last_4_root": last4_root,
        "digit_frequencies": {str(k): v for k, v in counts.items() if v > 0},
        "over_repeated_digits": over_repeated,
        "zero_count": counts[0],
        "friction_pairs_detected": friction_found,
        "auspicious_pairs_detected": auspicious_found,
        "compatibility_status": status,
        "recommended_root_numbers": best_targets,
        "recommended_total_compounds": rec_compounds,
        "verdict_hi": " ".join(verdict_parts),
    }


# ---------------------------------------------------------------------------
# MAIN RUNNER (BACKWARD-COMPATIBLE + ALL 12 VEDIC UPGRADES + MOBILE AUDIT)
# ---------------------------------------------------------------------------
def run(name="", dob="", tob=None, sunrise="06:00", gender="male", chart_data=None, mobile=None):
    out = {}
    parts = dob.strip().split("-")
    y = int(parts[0]) if len(parts) == 3 else None
    mth = int(parts[-2])
    d = int(parts[-1])

    # 1. Civil Mulank & Sunrise Mulank Rule (Surya Siddhanta Savana Dina)
    civil_mulank_chain = reduce_chain(d)
    civil_mulank = civil_mulank_chain[-1]

    tob_min = parse_hhmm(tob)
    sun_min = parse_hhmm(sunrise or "06:00")
    pre_sunrise = (tob_min is not None and sun_min is not None and tob_min < sun_min)

    if y is not None:
        civil_date = date(y, mth, d)
        savana_date = civil_date - timedelta(days=1) if pre_sunrise else civil_date
    else:
        civil_date = None
        savana_date = None

    savana_day = savana_date.day if savana_date else (d - 1 if (pre_sunrise and d > 1) else d)
    savana_mulank = reduce_chain(savana_day)[-1]

    sub_p = BIRTH_DAY_SUBPERSONALITIES.get(d, BIRTH_DAY_SUBPERSONALITIES[civil_mulank])

    # Keep top-level backward-compatible keys while enriching them
    out["birth_number"] = {
        "value": civil_mulank,
        "chain": civil_mulank_chain,
        "ruler": RULER[civil_mulank],
        "ruler_hi": RULER_HI[civil_mulank],
        "day": d,
        "sub_personality": sub_p,
        "graha_profile": GRAHA_PROFILE[civil_mulank],
    }

    out["sunrise_mulank_rule"] = {
        "tob": tob,
        "local_sunrise": sunrise,
        "born_before_sunrise": pre_sunrise,
        "civil_day": d,
        "civil_mulank": civil_mulank,
        "civil_mulank_ruler": RULER[civil_mulank],
        "vedic_savana_day": savana_day,
        "vedic_savana_mulank": savana_mulank,
        "vedic_savana_mulank_ruler": RULER[savana_mulank],
        "note_hi": (
            f"जन्म समय ({tob}) सूर्योदय ({sunrise}) से पूर्व होने के कारण सूर्य सिद्धांत (सावन दिन) के अनुसार "
            f"आंतरिक/आध्यात्मिक मूलांक {savana_mulank} ({RULER_HI[savana_mulank]}) तथा व्यावहारिक/दस्तावेजी मूलांक "
            f"{civil_mulank} ({RULER_HI[civil_mulank]}) दोनों का प्रभाव रहेगा।"
            if pre_sunrise
            else f"जन्म सूर्योदय ({sunrise}) के पश्चात (अथवा मानक दिन में) होने से वैदिक सावन मूलांक और सिविल मूलांक दोनों एक ही हैं: {civil_mulank} ({RULER_HI[civil_mulank]})।"
        ),
    }

    out["birth_month_number"] = {
        "value": reduce_chain(mth)[-1],
        "ruler": RULER[reduce_chain(mth)[-1]],
        "ruler_hi": RULER_HI[reduce_chain(mth)[-1]],
    }

    # 2. Bhagyank (Life Path / Conductor), Age-35 Transition, 81 Combinations & Bridge Number
    cy = date.today().year
    bhagyank = civil_mulank
    if y is not None:
        # Digit sum and 3-cycle sum always yield the same final digit mod 9, but 3-cycle preserves intermediate master/karmic sums accurately
        digit_sum_total = sum(map(int, f"{d:02d}{mth:02d}{y}"))
        cycle_sum_total = reduce_chain(d)[-1] + reduce_chain(mth)[-1] + reduce_chain(y)[-1]
        lp_red = reduce_keep_master(digit_sum_total)
        bhagyank = lp_red["final"]
        current_age = cy - y
        transition_year = y + 35

        out["life_path"] = {
            "value": bhagyank,
            "chain": lp_red["chain"],
            "three_cycle_sum": cycle_sum_total,
            "master_number": lp_red["master_number"],
            "karmic_debt": lp_red["karmic_debt"],
            "ruler": RULER[bhagyank],
            "ruler_hi": RULER_HI[bhagyank],
            "graha_profile": GRAHA_PROFILE[bhagyank],
            "age_35_transition": {
                "transition_age": 35,
                "transition_calendar_year": transition_year,
                "current_age": current_age,
                "current_phase": (
                    "Bhagyank / Conductor Dominant Phase (70% भाग्यांक + 30% मूलांक)"
                    if current_age >= 35
                    else "Transition Threshold Window (मूलांक से भाग्यांक में रूपांतरण काल: 50%-50%)"
                    if 32 <= current_age < 35
                    else "Mulank / Driver Dominant Phase (70% मूलांक + 30% भाग्यांक)"
                ),
                "explanation_hi": (
                    f"वैदिक अंक-ज्योतिष में 35 वर्ष की आयु (वर्ष {transition_year}) से भाग्यांक {bhagyank} ({RULER_HI[bhagyank]}) "
                    f"जीवन की मुख्य कमान (70% प्रभाव) संभालता है, जबकि मूलांक {civil_mulank} ({RULER_HI[civil_mulank]}) 30% आंतरिक स्वभाव के रूप में कार्य करता है।"
                ),
            },
        }
        out["birth_year_number"] = reduce_chain(y)[-1]

    # 3. 81 Driver-Conductor Combination & Bridge Number
    dc_rating, dc_title, dc_note_hi = DRIVER_CONDUCTOR_RATINGS[(civil_mulank, bhagyank)]
    bridge_raw = abs(civil_mulank - bhagyank)
    bridge_num = bridge_raw if bridge_raw > 0 else civil_mulank

    m_rel = NUMBER_RELATIONS[civil_mulank]
    b_rel = NUMBER_RELATIONS[bhagyank]
    mutual_friendly = sorted(list((set(m_rel["friendly"]) & set(b_rel["friendly"])) - set(m_rel["anti"]) - set(b_rel["anti"])))
    mutual_anti = sorted(list(set(m_rel["anti"]) | set(b_rel["anti"])))
    mutual_neutral = sorted([n for n in range(1, 10) if n not in mutual_friendly and n not in mutual_anti])

    out["driver_conductor_synergy"] = {
        "driver_mulank": civil_mulank,
        "driver_ruler": RULER[civil_mulank],
        "conductor_bhagyank": bhagyank,
        "conductor_ruler": RULER[bhagyank],
        "combination_code": f"{civil_mulank}-{bhagyank}",
        "compatibility_rating_out_of_5": dc_rating,
        "compatibility_score_out_of_10": int(dc_rating * 2),
        "archetype_title": dc_title,
        "synthesis_hi": dc_note_hi,
        "bridge_number": {
            "value": bridge_num,
            "formula": f"|{civil_mulank} - {bhagyank}| = {bridge_raw}" + (f" (Self-Harmonic {bridge_num})" if bridge_raw == 0 else ""),
            "ruler": RULER[bridge_num],
            "ruler_hi": RULER_HI[bridge_num],
            "how_to_use_hi": (
                f"मूलांक {civil_mulank} ({RULER_HI[civil_mulank]}) और भाग्यांक {bhagyank} ({RULER_HI[bhagyank]}) के बीच सेतु अंक "
                f"**{bridge_num} ({RULER_HI[bridge_num]})** है। अपने आंतरिक स्वभाव और बाहरी भाग्य में सामंजस्य बैठाने के लिए "
                f"{RULER_HI[bridge_num]} के गुण ({GRAHA_PROFILE[bridge_num]['archetype_hi']}) को अपनी कार्यशैली का माध्यम बनाएं।"
            ),
        },
        "number_relationships": {
            "mulank_relations": m_rel,
            "bhagyank_relations": b_rel,
            "combined_mutual_friendly_numbers": mutual_friendly,
            "combined_neutral_numbers": mutual_neutral,
            "combined_anti_avoid_numbers": mutual_anti,
        },
    }

    # 4. 45-Year Vedic Dasha & Weekday-Linked Annual Dasha
    vedic_dasha = None
    active_maha_num = None
    active_annual_num = None
    if civil_date is not None:
        vedic_dasha = compute_vedic_45yr_dasha(civil_date, civil_mulank)
        if pre_sunrise and savana_mulank != civil_mulank:
            savana_dasha = compute_vedic_45yr_dasha(civil_date, savana_mulank)
            vedic_dasha["savana_sunrise_alternative_dasha"] = {
                "savana_mulank": savana_mulank,
                "savana_ruler": RULER[savana_mulank],
                "active_mahadasha": savana_dasha.get("active_mahadasha"),
                "active_antardasha": savana_dasha.get("active_antardasha"),
                "note_hi": (
                    f"सूर्योदय-पूर्व जन्म के कारण सावन मूलांक {savana_mulank} ({RULER_HI[savana_mulank]}) से गणना करने पर वर्तमान में "
                    f"अंक {(savana_dasha.get('active_mahadasha') or {}).get('maha_number')} ({(savana_dasha.get('active_mahadasha') or {}).get('maha_ruler_hi')}) "
                    f"की समानांतर आंतरिक महादशा भी सक्रिय है।"
                ),
            }
        active_maha_num = (vedic_dasha.get("active_mahadasha") or {}).get("maha_number")
        active_annual_num = (vedic_dasha.get("active_annual_dasha") or {}).get("vedic_annual_dasha_number")
        out["vedic_45yr_dasha"] = vedic_dasha

    # 5. Century-Free Vedic Surya Grid (3-1-9 / 6-7-5 / 2-8-4) & 37 Vedic Yogas
    out["vedic_surya_grid"] = build_century_free_vedic_grid(
        d, mth, y, civil_mulank, bhagyank, active_maha_num, active_annual_num
    )

    # 6. Comparative Lo Shu Grid (4-9-2 / 3-5-7 / 8-1-6) & Over-Repetition Diagnostics
    out["loshu_grid"] = build_loshu_and_repetitions(d, mth, y, civil_mulank, bhagyank, gender=gender)

    # 7. First Name vs Full Name Audit (Chaldean 10-52 Compounds) & Katapayadi/Svara
    if name and name.strip():
        for k, tb in (("name_chaldean", CH), ("name_pythagorean", PY)):
            w_parts = [word_score(w, tb) for w in name.split()]
            tot = sum(w_parts)
            c = reduce_chain(tot)
            out[k] = {
                "letters_per_word": w_parts,
                "total": tot,
                "chain": c,
                "value": c[-1],
                "ruler": RULER[c[-1]],
                "ruler_hi": RULER_HI[c[-1]],
            }
        out["name_audit_chaldean_10_52"] = evaluate_name_audit(
            name, set(mutual_friendly), set(mutual_anti)
        )
        out["katapayadi_and_svara"] = compute_katapayadi_and_svara(name)

    # 7b. Optional Mobile Number Numerology Audit
    if mobile and str(mobile).strip():
        out["mobile_number_audit"] = evaluate_mobile_number(
            mobile, civil_mulank, bhagyank, set(mutual_friendly), set(mutual_anti)
        )

    # 8. Pythagorean Core, 4 Pinnacles/Challenges & Personal Year/Months
    pyth_core, pinnacles, personal_months = compute_pythagorean_and_pinnacles(name, d, mth, y, cy)
    if pyth_core:
        out["pythagorean_core_profile"] = pyth_core
    if pinnacles:
        out["pinnacles_and_challenges"] = pinnacles

    py = reduce_chain(d + mth + sum(map(int, str(cy))))[-1]
    py_next = reduce_chain(d + mth + sum(map(int, str(cy + 1))))[-1]
    py_next2 = reduce_chain(d + mth + sum(map(int, str(cy + 2))))[-1]
    out["personal_year"] = {
        "year": cy,
        "value": py,
        "ruler": RULER[py],
        "ruler_hi": RULER_HI[py],
        "next": py_next,
        "next_ruler": RULER[py_next],
        "forecast_4_years": [
            {
                "year": cy + offset,
                "personal_year": reduce_chain(d + mth + sum(map(int, str(cy + offset))))[-1],
                "ruler": RULER[reduce_chain(d + mth + sum(map(int, str(cy + offset))))[-1]],
                "ruler_hi": RULER_HI[reduce_chain(d + mth + sum(map(int, str(cy + offset))))[-1]],
                "theme_hi": GRAHA_PROFILE[reduce_chain(d + mth + sum(map(int, str(cy + offset))))[-1]]["archetype_hi"],
            }
            for offset in range(4)
        ],
        "personal_months_current_year": personal_months,
    }

    # 9. Optional Graha-Anka Birth Chart Cross-Verification
    if chart_data:
        out["graha_anka_chart_synergy"] = cross_verify_with_chart(civil_mulank, bhagyank, chart_data)

    out["caveat"] = (
        "Vedic Anka-Jyotish and comparative numerology are traditional symbolic self-reflection frameworks "
        "with no empirical scientific validation."
    )
    return out


def cli_main():
    ap = argparse.ArgumentParser(description="Vedic Anka-Jyotish & Comparative Numerology Engine")
    ap.add_argument("--name", default="", help="Full Name of the native")
    ap.add_argument("--dob", required=True, help="Date of Birth YYYY-MM-DD (or MM-DD)")
    ap.add_argument("--tob", default=None, help="Optional Time of Birth HH:MM (for Sunrise Mulank rule)")
    ap.add_argument("--sunrise", default="06:00", help="Optional local sunrise HH:MM (default 06:00)")
    ap.add_argument("--gender", default="male", help="male or female (for Kua calculation)")
    ap.add_argument("--mobile", default=None, help="Optional 10-digit mobile number for Vedic Mobile Numerology Audit")
    ap.add_argument("--chart-json", default=None, help="Optional path to jyotish.py chart JSON output for Graha-Anka cross-verification")
    a = ap.parse_args()

    c_data = None
    if a.chart_json:
        with open(a.chart_json) as f:
            c_data = json.load(f)

    print(json.dumps(run(a.name, a.dob, tob=a.tob, sunrise=a.sunrise, gender=a.gender, chart_data=c_data, mobile=a.mobile), indent=2, ensure_ascii=False))


"""
exec(compile(_NUM_SRC, "numerology.py", "exec"), numerology.__dict__)
sys.modules["numerology"] = numerology

jyotish = types.ModuleType("jyotish")
_JYO_SRC = """
#!/usr/bin/env python3
\"\"\"Authentic Classical Vedic Jyotish (Parashari + Jaimini + KP + Ganita Skandha) Engine — Astro DevAish Edition.

Grounded in Brihat Parashara Hora Shastra (BPHS), Surya Siddhanta, Brihat Jataka, Phaladeepika,
Jaimini Sutras, Saravali, Jataka Parijata, Uttara Kalamrita, Prasna Marga, and Muhurta Chintamani.

Commands (all print JSON):
  chart    --input person.json
  match    --a bride.json --b groom.json
  dasha    --input person.json [--at YYYY-MM-DD]
  transit  --input person.json [--from YYYY-MM-DD] [--years 3]
  sky      --date YYYY-MM-DD [--time HH:MM] --lat L --lon L [--tz 5.5] [--sidereal]

person.json: {"name","dob":"YYYY-MM-DD","tob":"HH:MM","lat":19.99,"lon":73.79,"tz":5.5,"place":"Nashik"}
Defaults: Lahiri (Chitrapaksha) ayanamsa, Whole-Sign (Rashi Tulya Bhava) + Sripati Bhava Chalit overlay.
\"\"\"
import argparse
import json
import math
from datetime import datetime, timedelta
try:
    import swisseph as swe
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    HAS_SWISSEPH = True
except ImportError:
    HAS_SWISSEPH = False

    class _PurePythonSweFallback:
        \"\"\"Zero-dependency pure-Python NASA JPL / Meeus Sidereal (Lahiri) Ephemeris fallback for Gemini Gems & offline sandboxes.\"\"\"
        SIDM_LAHIRI = 1
        FLG_MOSEPH = 4
        FLG_SIDEREAL = 65536
        FLG_SPEED = 256
        FLG_EQUATORIAL = 2048
        SUN = 0
        CALC_RISE = 1
        BIT_DISC_CENTER = 256
        EQU2HOR = 0

        _ELEMENTS = {
            "Earth":   ((1.00000261, 0.01671123, -0.00001531, 100.46457166, 102.93768193, 0.0),
                        (0.00000562, -0.00004392, -0.01294668, 35999.37244981, 0.32327364, 0.0)),
            "Mercury": ((0.38709927, 0.20563593, 7.00497902, 252.25032350, 77.45779628, 48.33076593),
                        (0.00000037, 0.00001906, -0.00594749, 149472.67411175, 0.16047689, -0.12534081)),
            "Venus":   ((0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255),
                        (0.00000390, -0.00004107, -0.00078890, 58517.81538729, 0.00268329, -0.27769418)),
            "Mars":    ((1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891),
                        (0.00001847, 0.00007882, -0.00813131, 19140.30268499, 0.44441088, -0.29257343)),
            "Jupiter": ((5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909),
                        (-0.00011607, -0.00013253, -0.00183714, 3034.74612775, 0.21252668, 0.20469106)),
            "Saturn":  ((9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448),
                        (-0.00125060, -0.00050991, 0.00193609, 1222.49362201, -0.41897216, -0.28867794)),
            "Uranus":  ((19.18916464, 0.04725744, 0.77263783, 313.23810451, 170.95427630, 74.01692503),
                        (-0.00196176, -0.00004397, -0.00242939, 428.48202785, 0.40805281, 0.04240589)),
            "Neptune": ((30.06992276, 0.00859048, 1.77004347, -55.12002969, 44.96476227, 131.78422574),
                        (0.00026291, 0.00005105, 0.00035372, 218.45945325, -0.32241464, -0.00508664)),
        }

        def set_sid_mode(self, mode):
            pass

        def julday(self, y, m, d, h_ut=0.0):
            if m <= 2:
                y -= 1
                m += 12
            A = int(y // 100)
            B = 2 - A + int(A // 4)
            return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + h_ut / 24.0 + B - 1524.5

        def revjul(self, jd):
            Z = int(jd + 0.5)
            F = (jd + 0.5) - Z
            if Z < 2299161:
                A = Z
            else:
                alpha = int((Z - 1867216.25) / 36524.25)
                A = Z + 1 + alpha - int(alpha / 4)
            B = A + 1524
            C = int((B - 122.1) / 365.25)
            D = int(365.25 * C)
            E = int((B - D) / 30.6001)
            day = B - D - int(30.6001 * E)
            month = E - 1 if E < 14 else E - 13
            year = C - 4716 if month > 2 else C - 4715
            return year, month, day, F * 24.0

        def _lahiri(self, jd):
            T = (jd - 2451545.0) / 36525.0
            return 23.85308 + (50.290966 / 3600.0) * (T * 100.0) + 0.00011 * (T ** 2)

        def _helio_xyz(self, name, T):
            (a0, e0, I0, L0, wb0, Om0), (da, de, dI, dL, dwb, dOm) = self._ELEMENTS[name]
            a = a0 + da * T
            e = e0 + de * T
            I = math.radians(I0 + dI * T)
            L = (L0 + dL * T) % 360.0
            wb = (wb0 + dwb * T) % 360.0
            Om = math.radians((Om0 + dOm * T) % 360.0)
            w = math.radians((wb - math.degrees(Om)) % 360.0)
            M_deg = (L - wb + 180.0) % 360.0 - 180.0
            zeta = math.radians(5 * ((49.954 + 1222.494 * T) % 360.0) - 2 * ((34.396 + 3034.746 * T) % 360.0) - 67.9)
            if name == "Jupiter":
                M_deg += -0.332 * math.sin(zeta)
            elif name == "Saturn":
                M_deg += 0.812 * math.sin(zeta)
            M = math.radians(M_deg)
            E = M + e * math.sin(M)
            for _ in range(8):
                E += (M - (E - e * math.sin(E))) / (1.0 - e * math.cos(E))
            xp = a * (math.cos(E) - e)
            yp = a * math.sqrt(1.0 - e * e) * math.sin(E)
            cw, sw = math.cos(w), math.sin(w)
            cO, sO = math.cos(Om), math.sin(Om)
            cI, sI = math.cos(I), math.sin(I)
            x = (cw * cO - sw * sO * cI) * xp + (-sw * cO - cw * sO * cI) * yp
            y = (cw * sO + sw * cO * cI) * xp + (-sw * sO + cw * cO * cI) * yp
            z = (sw * sI) * xp + (cw * sI) * yp
            return x, y, z

        def _pos_at(self, jd, body, sidereal=True):
            T = (jd - 2451545.0) / 36525.0
            ay = self._lahiri(jd) if sidereal else 0.0
            if body == 1:  # Moon
                Lp = (218.3164477 + 481267.88123421 * T) % 360.0
                D = math.radians((297.8501921 + 445267.1114034 * T) % 360.0)
                M = math.radians((357.5291092 + 35999.0502909 * T) % 360.0)
                Mp = math.radians((134.9633964 + 477198.8675055 * T) % 360.0)
                F = math.radians((93.2720950 + 483202.0175233 * T) % 360.0)
                Ec = 1.0 - 0.002516 * T
                dl = (
                    6.288774 * math.sin(Mp) + 1.274027 * math.sin(2 * D - Mp)
                    + 0.658314 * math.sin(2 * D) + 0.213618 * math.sin(2 * Mp)
                    - 0.185116 * Ec * math.sin(M) - 0.114332 * math.sin(2 * F)
                    + 0.058793 * math.sin(2 * D - 2 * Mp) + 0.057066 * Ec * math.sin(2 * D - M - Mp)
                    + 0.053322 * math.sin(2 * D + Mp) + 0.045758 * Ec * math.sin(2 * D - M)
                    - 0.040923 * Ec * math.sin(M - Mp) - 0.034720 * math.sin(D)
                    - 0.030383 * Ec * math.sin(M + Mp) + 0.015327 * math.sin(2 * D - 2 * F)
                )
                lat = 5.128 * math.sin(F) + 0.280 * math.sin(Mp + F) + 0.277 * math.sin(Mp - F)
                return (Lp + dl - ay) % 360.0, lat, 0.00257
            if body == 10:  # Rahu (Mean Node)
                lon = (125.0445550 - 1934.1361849 * T + 0.0020762 * T * T - ay) % 360.0
                return lon, 0.0, 0.00257
            ex, ey, ez = self._helio_xyz("Earth", T)
            if body == 0:
                gx, gy, gz = -ex, -ey, -ez
            else:
                bmap = {2: "Mercury", 3: "Venus", 4: "Mars", 5: "Jupiter", 6: "Saturn", 7: "Uranus", 8: "Neptune"}
                px, py, pz = self._helio_xyz(bmap.get(body, "Mars"), T)
                gx, gy, gz = px - ex, py - ey, pz - ez
            dist = math.sqrt(gx * gx + gy * gy + gz * gz)
            lon_trop = math.degrees(math.atan2(gy, gx)) % 360.0
            lat = math.degrees(math.atan2(gz, math.hypot(gx, gy)))
            return (lon_trop - ay) % 360.0, lat, dist

        def calc_ut(self, jd, body, flags=0):
            sid = bool(flags & self.FLG_SIDEREAL)
            lon0, lat0, dist0 = self._pos_at(jd, body, sidereal=sid)
            lon1, _, _ = self._pos_at(jd + 0.1, body, sidereal=sid)
            spd = ((lon1 - lon0 + 180.0) % 360.0 - 180.0) * 10.0
            return ((lon0, lat0, dist0, spd, 0.0, 0.0), flags)

        def houses_ex(self, jd, lat_deg, lon_deg, hsys=b'W', flags=0):
            T = (jd - 2451545.0) / 36525.0
            gmst = (280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * T * T) % 360.0
            ramc = math.radians((gmst + lon_deg) % 360.0)
            eps = math.radians(23.4392911 - 0.0130042 * T)
            lat = math.radians(lat_deg)
            y = math.cos(ramc)
            x = -math.sin(ramc) * math.cos(eps) - math.tan(lat) * math.sin(eps)
            asc_trop = math.degrees(math.atan2(y, x)) % 360.0
            mc_trop = math.degrees(math.atan2(math.sin(ramc), math.cos(ramc) * math.cos(eps))) % 360.0
            ay = self._lahiri(jd) if (flags & self.FLG_SIDEREAL) else 0.0
            asc = (asc_trop - ay) % 360.0
            mc = (mc_trop - ay) % 360.0
            # Sripati (Porphyry) trisected cusps
            ic = (mc + 180.0) % 360.0
            dsc = (asc + 180.0) % 360.0
            s1 = ((ic - asc) % 360.0) / 3.0
            s2 = ((dsc - ic) % 360.0) / 3.0
            cusps = [
                asc, (asc + s1) % 360.0, (asc + 2 * s1) % 360.0,
                ic, (ic + s2) % 360.0, (ic + 2 * s2) % 360.0,
                dsc, (dsc + s1) % 360.0, (dsc + 2 * s1) % 360.0,
                mc, (mc + s2) % 360.0, (mc + 2 * s2) % 360.0,
            ]
            return (tuple(cusps), (asc, mc, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0))

        def rise_trans(self, jd, body, rsmi, geopos, atpress, attemp):
            return (-1, (0.0,))

        def azalt(self, jd, calc_flag, geopos, atpress, attemp, xin):
            return (180.0, 45.0, 0.0)

        def pheno_ut(self, jd, body, flags=0):
            return (0.0, 0.0, 45.0, 0.0, 0.0)

    swe = _PurePythonSweFallback()

FL = swe.FLG_MOSEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED

SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]
SIGNS_HI = [
    "मेष (Aries)", "वृषभ (Taurus)", "मिथुन (Gemini)", "कर्क (Cancer)",
    "सिंह (Leo)", "कन्या (Virgo)", "तुला (Libra)", "वृश्चिक (Scorpio)",
    "धनु (Sagittarius)", "मकर (Capricorn)", "कुंभ (Aquarius)", "मीन (Pisces)",
]
NAK = [
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni",
    "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha",
    "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha",
    "Purva Bhadrapada", "Uttara Bhadrapada", "Revati",
]
NAK_HI = [
    "अश्विनी", "भरणी", "कृत्तिका", "रोहिणी", "मृगशिरा", "आर्द्रा",
    "पुनर्वसु", "पुष्य", "आश्लेषा", "मघा", "पूर्वाफाल्गुनी", "उत्तराफाल्गुनी",
    "हस्त", "चित्रा", "स्वाति", "विशाखा", "अनुराधा", "ज्येष्ठा",
    "मूल", "पूर्वाषाढ़ा", "उत्तराषाढ़ा", "श्रवण", "धनिष्ठा", "शतभिषा",
    "पूर्वाभाद्रपद", "उत्तराभाद्रपद", "रेवती",
]

# 108 Avakahada Nama-Aksharas (27 Nakshatras x 4 Padas)
AVAKAHADA_108 = [
    ["चु", "चे", "चो", "ला"], ["ली", "लू", "ले", "लो"], ["अ", "ई", "उ", "ए"],
    ["ओ", "वा", "वी", "वू"], ["वे", "वो", "का", "की"], ["कू", "घ", "ङ", "छ"],
    ["के", "को", "हा", "ही"], ["हू", "हे", "हो", "डा"], ["डी", "डू", "डे", "डो"],
    ["मा", "मी", "मू", "मे"], ["मो", "टा", "टी", "टू"], ["टे", "टो", "पा", "पी"],
    ["पू", "ष", "ण", "ठ"], ["पे", "पो", "रा", "री"], ["रू", "रे", "रो", "ता"],
    ["ती", "तू", "ते", "तो"], ["ना", "नी", "नू", "ने"], ["नो", "या", "यी", "यू"],
    ["ये", "यो", "भा", "भी"], ["भू", "धा", "फा", "ढा"], ["भे", "भो", "जा", "जी"],
    ["खी", "खू", "खे", "खो"], ["गा", "गी", "गू", "गे"], ["गो", "सा", "सी", "सू"],
    ["से", "सो", "दा", "दी"], ["दू", "थ", "झ", "ञ"], ["दे", "दो", "चा", "ची"],
]

LORD = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
SIGNLORD = [
    "Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
    "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter",
]
DYEARS = {
    "Ketu": 7, "Venus": 20, "Sun": 6, "Moon": 10, "Mars": 7,
    "Rahu": 18, "Jupiter": 16, "Saturn": 19, "Mercury": 17,
}
BODIES = [
    ("Sun", 0), ("Moon", 1), ("Mars", 4), ("Mercury", 2),
    ("Jupiter", 5), ("Venus", 3), ("Saturn", 6), ("Rahu", 10),
]
OWN = {
    "Sun": [4], "Moon": [3], "Mars": [0, 7], "Mercury": [2, 5],
    "Jupiter": [8, 11], "Venus": [1, 6], "Saturn": [9, 10],
}
EXA = {"Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5, "Jupiter": 3, "Venus": 11, "Saturn": 6}
EXA_DEG = {"Sun": 10.0, "Moon": 33.0, "Mars": 298.0, "Mercury": 165.0, "Jupiter": 95.0, "Venus": 357.0, "Saturn": 200.0}
DEB = {k: (v + 6) % 12 for k, v in EXA.items()}

MEAN_SPEED = {
    "Sun": 0.9856, "Moon": 13.1764, "Mars": 0.5240, "Mercury": 1.3833,
    "Jupiter": 0.0831, "Venus": 1.2000, "Saturn": 0.0335, "Rahu": 0.0530, "Ketu": 0.0530,
}

# Natural Friendship Table (Naisargika Maitri - BPHS Ch. 3)
FR = {
    "Sun": (["Moon", "Mars", "Jupiter"], ["Mercury"]),
    "Moon": (["Sun", "Mercury"], ["Mars", "Jupiter", "Venus", "Saturn"]),
    "Mars": (["Sun", "Moon", "Jupiter"], ["Venus", "Saturn"]),
    "Mercury": (["Sun", "Venus"], ["Mars", "Jupiter", "Saturn"]),
    "Jupiter": (["Sun", "Moon", "Mars"], ["Saturn"]),
    "Venus": (["Mercury", "Saturn"], ["Mars", "Jupiter"]),
    "Saturn": (["Mercury", "Venus"], ["Jupiter"]),
}

# Exact Parashari Bhinna Ashtakavarga (BAV) Benefic Houses (1-indexed offsets from each contributor)
# Total Bindus across all 7 planets = 48 + 49 + 39 + 54 + 56 + 52 + 39 = 337 Bindus (BPHS Ch. 66)
BAV_RULES = {
    "Sun": {
        "Sun": [1, 2, 4, 7, 8, 9, 10, 11],
        "Moon": [3, 6, 10, 11],
        "Mars": [1, 2, 4, 7, 8, 9, 10, 11],
        "Mercury": [3, 5, 6, 9, 10, 11, 12],
        "Jupiter": [5, 6, 9, 11],
        "Venus": [6, 7, 12],
        "Saturn": [1, 2, 4, 7, 8, 9, 10, 11],
        "Lagna": [3, 4, 6, 10, 11, 12],
    },
    "Moon": {
        "Sun": [3, 6, 7, 8, 10, 11],
        "Moon": [1, 3, 6, 7, 10, 11],
        "Mars": [2, 3, 5, 6, 9, 10, 11],
        "Mercury": [1, 3, 4, 5, 7, 8, 10, 11],
        "Jupiter": [1, 4, 7, 8, 10, 11, 12],
        "Venus": [3, 4, 5, 7, 9, 10, 11],
        "Saturn": [3, 5, 6, 11],
        "Lagna": [3, 6, 10, 11],
    },
    "Mars": {
        "Sun": [3, 5, 6, 10, 11],
        "Moon": [3, 6, 11],
        "Mars": [1, 2, 4, 7, 8, 10, 11],
        "Mercury": [3, 5, 6, 11],
        "Jupiter": [6, 10, 11, 12],
        "Venus": [6, 8, 11, 12],
        "Saturn": [1, 4, 7, 8, 9, 10, 11],
        "Lagna": [1, 3, 6, 10, 11],
    },
    "Mercury": {
        "Sun": [5, 6, 9, 11, 12],
        "Moon": [2, 4, 6, 8, 10, 11],
        "Mars": [1, 2, 4, 7, 8, 9, 10, 11],
        "Mercury": [1, 3, 5, 6, 9, 10, 11, 12],
        "Jupiter": [6, 8, 11, 12],
        "Venus": [1, 2, 3, 4, 5, 8, 9, 11],
        "Saturn": [1, 2, 4, 7, 8, 9, 10, 11],
        "Lagna": [1, 2, 4, 6, 8, 10, 11],
    },
    "Jupiter": {
        "Sun": [1, 2, 3, 4, 7, 8, 9, 10, 11],
        "Moon": [2, 5, 7, 9, 11],
        "Mars": [1, 2, 4, 7, 8, 10, 11],
        "Mercury": [1, 2, 4, 5, 6, 9, 10, 11],
        "Jupiter": [1, 2, 3, 4, 7, 8, 10, 11],
        "Venus": [2, 5, 6, 9, 10, 11],
        "Saturn": [3, 5, 6, 12],
        "Lagna": [1, 2, 4, 5, 6, 7, 9, 10, 11],
    },
    "Venus": {
        "Sun": [8, 11, 12],
        "Moon": [1, 2, 3, 4, 5, 8, 9, 11, 12],
        "Mars": [3, 5, 6, 9, 11, 12],
        "Mercury": [3, 5, 6, 9, 11],
        "Jupiter": [5, 8, 9, 10, 11],
        "Venus": [1, 2, 3, 4, 5, 8, 9, 10, 11],
        "Saturn": [3, 4, 5, 8, 9, 10, 11],
        "Lagna": [1, 2, 3, 4, 5, 8, 9, 11],
    },
    "Saturn": {
        "Sun": [1, 2, 4, 7, 8, 10, 11],
        "Moon": [3, 6, 11],
        "Mars": [3, 5, 6, 10, 11, 12],
        "Mercury": [6, 8, 9, 10, 11, 12],
        "Jupiter": [5, 6, 11, 12],
        "Venus": [6, 11, 12],
        "Saturn": [3, 5, 6, 11],
        "Lagna": [1, 3, 4, 6, 10, 11],
    },
}

PUSHKARA_BHAGA_DEG = {
    0: 21.0, 1: 14.0, 2: 18.0, 3: 8.0, 4: 19.0, 5: 9.0,
    6: 24.0, 7: 11.0, 8: 23.0, 9: 14.0, 10: 19.0, 11: 9.0,
}

# Classical BPHS Ch. 84-97 Sattvika & Shastric Upayas (No commercial gemstone selling)
BPHS_SHASTRIC_UPAYAS = {
    "Sun": {
        "avatara_deity": "भगवान श्रीराम / प्रत्यक्ष सूर्य नारायण (BPHS Ch. 84)",
        "vedic_mantra": "ॐ घृणि सूर्याय नमः / आदित्य हृदय स्तोत्र",
        "dana_seva": "रविवार को गेहूं, गुड़ या तांबे के पात्र का दान; पिता व वरिष्ठों का आदर",
        "aushadhi_lifestyle": "प्रातः सूर्योदय के समय 10 मिनट सूर्य-दर्शन व अर्घ्य; बेल-पत्र/इलायची जल स्नान",
        "behavioral_karma": "अहंकार त्यागे बिना नेतृत्व करें, सत्य बोलें और प्रशासनिक पारदर्शिता रखें",
    },
    "Moon": {
        "avatara_deity": "भगवान श्रीकृष्ण / भगवान शिव (चंद्रशेखर)",
        "vedic_mantra": "ॐ सों सोमाय नमः / नमः शिवाय पंचाक्षर जप",
        "dana_seva": "सोमवार को चावल, दूध या स्वच्छ जल की सेवा; माता व स्त्रियों का सम्मान",
        "aushadhi_lifestyle": "चांदी के पात्र में जल पीना, प्राणायाम और रात्रि में समय पर विश्राम",
        "behavioral_karma": "अति-सोच (overthinking) और भावनात्मक आवेग से बचें; मन को रचनात्मक सेवा में लगाएं",
    },
    "Mars": {
        "avatara_deity": "भगवान कार्तिकेय / श्री नरसिंह / हनुमान जी",
        "vedic_mantra": "ॐ अं अंगारकाय नमः / हनुमान चालीसा या सुंदरकांड पाठ",
        "dana_seva": "मंगलवार को मसूर दाल, गुड़ या रक्तदान/श्रमदान; छोटे भाइयों व सैनिकों/रक्षकों की सहायता",
        "aushadhi_lifestyle": "नियमित शारीरिक व्यायाम, भूमि पर नंगे पैर चलना और लाल चंदन/खस का प्रयोग",
        "behavioral_karma": "क्रोध, जल्दबाजी और तीखी वाणी पर संयम रखें; ऊर्जा को अनुशासित लक्ष्यों में मोड़ें",
    },
    "Mercury": {
        "avatara_deity": "भगवान श्रीविष्णु (त्रिविक्रम / बुद्ध अवतार)",
        "vedic_mantra": "ॐ बुं बुधाय नमः / विष्णु सहस्रनाम पाठ",
        "dana_seva": "बुधवार को हरी मूंग, शिक्षण सामग्री या पुस्तकों का दान; विद्यार्थियों की सहायता",
        "aushadhi_lifestyle": "तुलसी पत्र का सेवन, लेखन-अध्ययन और प्रातः हरियाली में भ्रमण",
        "behavioral_karma": "वाणी में सत्यता और वित्तीय/व्यापारिक अनुबंधों में पूर्ण लिखित स्पष्टता रखें",
    },
    "Jupiter": {
        "avatara_deity": "भगवान वामन / दक्षिणामूर्ति / गुरु तत्व",
        "vedic_mantra": "ॐ बृं बृहस्पतये नमः / गुरु स्तोत्र",
        "dana_seva": "गुरुवार को चने की दाल, हल्दी, केसर या ज्ञान/शिक्षा का दान; आचार्यों का सम्मान",
        "aushadhi_lifestyle": "माथे या कंठ पर केसर/हल्दी तिलक और पीपल/केले के वृक्ष का संरक्षण",
        "behavioral_karma": "नैतिकता, स्वाध्याय और विनम्रता बनाए रखें; अपने ज्ञान का दुरुपयोग या दंभ न करें",
    },
    "Venus": {
        "avatara_deity": "भगवान परशुराम / महालक्ष्मी",
        "vedic_mantra": "ॐ शुं शुक्राय नमः / श्रीसूक्त पाठ",
        "dana_seva": "शुक्रवार को दही, चावल, घी या श्वेत वस्त्र का दान; जीवनसाथी व महिलाओं का सम्मान",
        "aushadhi_lifestyle": "स्वच्छ व सुव्यवस्थित निवास, इलायची/गुलाब जल का प्रयोग और सात्विक आहार",
        "behavioral_karma": "संबंधों में निष्ठा, आर्थिक संयम और दिखावे से दूर रहकर कलात्मक संतुलन रखें",
    },
    "Saturn": {
        "avatara_deity": "भगवान कूर्म / कालभैरव / हनुमान जी",
        "vedic_mantra": "ॐ शं शनैश्चराय नमः / दशरथ कृत शनि स्तोत्र",
        "dana_seva": "शनिवार को काले तिल, उड़द, तेल या श्रमिकों/दिव्यांगजनों/वृद्धों की निःस्वार्थ सेवा",
        "aushadhi_lifestyle": "पीपल के नीचे सरसों तेल का दीपक, त्रिफला/काले तिल का प्रयोग और कठोर समय-पालन",
        "behavioral_karma": "शॉर्टकट, आलस्य और अन्याय से पूर्णतः दूर रहें; अधीनस्थों के साथ न्यायपूर्ण व्यवहार करें",
    },
    "Rahu": {
        "avatara_deity": "भगवान वराह / माँ दुर्गा",
        "vedic_mantra": "ॐ रां राहवे नमः / दुर्गा सप्तशती कवच या अर्गला स्तोत्र",
        "dana_seva": "सफाई कर्मियों की सहायता, सप्तधान्य या नारियल का दान और पक्षियों को दाना",
        "aushadhi_lifestyle": "दूर्वा/चंदन जल स्नान, डिजिटल डिटॉक्स और रात्रि जागरण से बचाव",
        "behavioral_karma": "भ्रम, सट्टेबाजी और अस्पष्ट योजनाओं से बचें; हर कार्य में तथ्य व अनुशासन रखें",
    },
    "Ketu": {
        "avatara_deity": "भगवान मत्स्य / भगवान श्रीगणेश",
        "vedic_mantra": "ॐ कें केतवे नमः / गणपति अथर्वशीर्ष पाठ",
        "dana_seva": "श्वान (कुत्तों) व निराश्रित जीवों को भोजन, कंबल दान और आध्यात्मिक/शोध संस्थाओं में सहयोग",
        "aushadhi_lifestyle": "कुशा/तुलसी जल स्नान, प्रतिदिन 15 मिनट मौन ध्यान और आत्म-निरीक्षण",
        "behavioral_karma": "अनावश्यक संशय और अलगाव छोड़कर अपने सूक्ष्म ज्ञान को समाज-उपयोगी कार्यों में लगाएं",
    },
}


def sign(l):
    return int((l % 360) // 30)


def nak(l):
    return int((l % 360) // (360 / 27))


def pada(l):
    return int(((l % 360) % (360 / 27)) // (360 / 27 / 4)) + 1


def rel(a, c):
    if a == c:
        return "F"
    if a in ("Rahu", "Ketu") or c in ("Rahu", "Ketu"):
        return "N"
    return "F" if c in FR[a][0] else "N" if c in FR[a][1] else "E"


# Classical BPHS Ch. 3 Moolatrikona sign & degree ranges: (sign_idx, start_deg, end_deg)
MOOLATRIKONA_ZONES = {
    "Sun": (4, 0.0, 20.0),      # Leo 0°-20° (20°-30° is Own sign)
    "Moon": (1, 3.0, 30.0),     # Taurus 3°-30° (0°-3° is Exalted)
    "Mars": (0, 0.0, 12.0),     # Aries 0°-12° (12°-30° is Own sign)
    "Mercury": (5, 15.0, 20.0), # Virgo 15°-20° (0°-15° Exalted, 20°-30° Own sign)
    "Jupiter": (8, 0.0, 10.0),  # Sagittarius 0°-10° (10°-30° is Own sign)
    "Venus": (6, 0.0, 15.0),    # Libra 0°-15° (15°-30° is Own sign)
    "Saturn": (10, 0.0, 20.0),  # Aquarius 0°-20° (20°-30° is Own sign)
}


def panchadha_maitri(p, target_sign, P=None):
    \"\"\"Compute BPHS Ch. 3 5-fold compound relationship (Naisargika + Tatkalika Maitri).\"\"\"
    if p in ("Rahu", "Ketu"):
        return "neutral"
    lord = SIGNLORD[target_sign]
    if p == lord:
        return "own sign"
    nat = rel(p, lord)
    nat_score = 1 if nat == "F" else -1 if nat == "E" else 0
    if P is None or p not in P or lord not in P:
        return "friendly" if nat == "F" else "enemy" if nat == "E" else "neutral"
    p_s = sign(P[p])
    l_s = sign(P[lord])
    h_dist = (l_s - p_s) % 12 + 1
    # Tatkalika Mitra: 2nd, 3rd, 4th, 10th, 11th, 12th from the planet
    tat_score = 1 if h_dist in (2, 3, 4, 10, 11, 12) else -1
    tot = nat_score + tat_score
    if tot >= 2:
        return "great friend"
    if tot == 1:
        return "friendly"
    if tot == 0:
        return "neutral"
    if tot == -1:
        return "enemy"
    return "great enemy"


def dignity(p, s, deg=None, P=None):
    \"\"\"Evaluate planetary dignity in sign s (with optional degree deg for exact Exaltation/Moolatrikona and P for Panchadha Maitri).\"\"\"
    if p in ("Rahu", "Ketu"):
        return ""
    if deg is not None:
        # Special degree-sensitive cases: Moon in Taurus (0-3° Exalted, 3-30° Moolatrikona) & Mercury in Virgo (0-15° Exalted, 15-20° Moolatrikona, 20-30° Own)
        if p == "Moon" and s == 1:
            return "exalted" if deg <= 3.0 else "moolatrikona"
        if p == "Mercury" and s == 5:
            return "exalted" if deg <= 15.0 else "moolatrikona" if deg <= 20.0 else "own sign"
        mt = MOOLATRIKONA_ZONES.get(p)
        if mt and s == mt[0] and mt[1] <= deg < mt[2]:
            return "moolatrikona"
    if s == EXA[p]:
        return "exalted"
    if s == DEB[p]:
        return "debilitated"
    if s in OWN[p]:
        return "own sign"
    if P is not None:
        pm = panchadha_maitri(p, s, P)
        if pm in ("great friend", "friendly"):
            return "friendly"
        if pm in ("enemy", "great enemy"):
            return "enemy"
        return "neutral"
    lord = SIGNLORD[s]
    r = rel(p, lord)
    return "friendly" if r == "F" else "enemy" if r == "E" else "neutral"


def kp_sub_lord(l):
    \"\"\"Compute KP (Krishnamurti Paddhati) Vimshottari Sub-Lord for ecliptic longitude l.\"\"\"
    span = 360.0 / 27.0
    n_idx = nak(l)
    rem = (l % 360.0) - (n_idx * span)
    start_lord_idx = n_idx % 9
    acc = 0.0
    for i in range(9):
        sub_l = LORD[(start_lord_idx + i) % 9]
        sub_span = span * (DYEARS[sub_l] / 120.0)
        if acc + sub_span >= rem or i == 8:
            return sub_l
        acc += sub_span
    return LORD[start_lord_idx]


# ---------------------------------------------------------------------------
# SHODASHAVARGA (16 PARASHARI DIVISIONAL CHARTS: D1 TO D60 — BPHS CH. 6)
# ---------------------------------------------------------------------------
def d2_hora(l):
    s = sign(l)
    deg = l % 30
    odd = (s % 2 == 0)  # 0=Aries is 1st sign (odd)
    if odd:
        return 4 if deg < 15 else 3  # Leo (4) then Cancer (3)
    return 3 if deg < 15 else 4      # Cancer (3) then Leo (4)


def d3_drekkana(l):
    s = sign(l)
    part = int((l % 30) // 10)
    return (s + part * 4) % 12


def d4_chaturthamsa(l):
    s = sign(l)
    part = int((l % 30) // 7.5)
    return (s + part * 3) % 12


def d7_saptamsa(l):
    s = sign(l)
    part = int((l % 30) // (30.0 / 7.0))
    start = s if s % 2 == 0 else (s + 6) % 12
    return (start + part) % 12


def d9(l):
    s = sign(l)
    idx = int((l % 30) // (30.0 / 9.0))
    st = [s, (s + 8) % 12, (s + 4) % 12][s % 3]
    return (st + idx) % 12


def d10(l):
    s = sign(l)
    idx = int((l % 30) // 3.0)
    st = s if s % 2 == 0 else (s + 8) % 12
    return (st + idx) % 12


def d12_dwadasamsa(l):
    s = sign(l)
    idx = int((l % 30) // 2.5)
    return (s + idx) % 12


def d16_shodasamsa(l):
    s = sign(l)
    idx = int((l % 30) // (30.0 / 16.0))
    st = [0, 4, 8][s % 3]  # Chara->Aries(0), Sthira->Leo(4), Dwiswabhava->Sag(8)
    return (st + idx) % 12


def d20_vimsamsa(l):
    s = sign(l)
    idx = int((l % 30) // 1.5)
    st = [0, 8, 4][s % 3]  # Chara->Aries(0), Sthira->Sag(8), Dwiswabhava->Leo(4)
    return (st + idx) % 12


def d24_chaturvimsamsa(l):
    s = sign(l)
    idx = int((l % 30) // 1.25)
    st = 4 if s % 2 == 0 else 3  # Odd->Leo(4), Even->Cancer(3)
    return (st + idx) % 12


def d27_bhamsha(l):
    s = sign(l)
    idx = int((l % 30) // (30.0 / 27.0))
    st = [0, 3, 6, 9][s % 4]  # Fire->Aries, Earth->Cancer, Air->Libra, Water->Capricorn
    return (st + idx) % 12


def d30_trimsamsa(l):
    s = sign(l)
    deg = l % 30
    if s % 2 == 0:  # Odd signs: Mars 5(0), Sat 5(10), Jup 8(8), Mer 7(2), Ven 5(1)
        if deg < 5: return 0
        if deg < 10: return 10
        if deg < 18: return 8
        if deg < 25: return 2
        return 1
    else:  # Even signs: Ven 5(1), Mer 7(5), Jup 8(11), Sat 5(9), Mars 5(7)
        if deg < 5: return 1
        if deg < 12: return 5
        if deg < 20: return 11
        if deg < 25: return 9
        return 7


def d40_khavedamsa(l):
    s = sign(l)
    idx = int((l % 30) // 0.75)
    st = 0 if s % 2 == 0 else 6  # Odd->Aries(0), Even->Libra(6)
    return (st + idx) % 12


def d45_akshavedamsa(l):
    s = sign(l)
    idx = int((l % 30) // (30.0 / 45.0))
    st = [0, 4, 8][s % 3]
    return (st + idx) % 12


def d60_shashtyamsa(l):
    s = sign(l)
    idx = int((l % 30) // 0.5)
    return (s + idx) % 12


def all_vargas(l):
    return {
        "D1": SIGNS[sign(l)],
        "D2": SIGNS[d2_hora(l)],
        "D3": SIGNS[d3_drekkana(l)],
        "D4": SIGNS[d4_chaturthamsa(l)],
        "D7": SIGNS[d7_saptamsa(l)],
        "D9": SIGNS[d9(l)],
        "D10": SIGNS[d10(l)],
        "D12": SIGNS[d12_dwadasamsa(l)],
        "D16": SIGNS[d16_shodasamsa(l)],
        "D20": SIGNS[d20_vimsamsa(l)],
        "D24": SIGNS[d24_chaturvimsamsa(l)],
        "D27": SIGNS[d27_bhamsha(l)],
        "D30": SIGNS[d30_trimsamsa(l)],
        "D40": SIGNS[d40_khavedamsa(l)],
        "D45": SIGNS[d45_akshavedamsa(l)],
        "D60": SIGNS[d60_shashtyamsa(l)],
    }


def is_pushkara_navamsa(l):
    \"\"\"Check if longitude l falls in one of the 24 auspicious Pushkara Navamsas.\"\"\"
    s = sign(l)
    d9_s = d9(l)
    elem = s % 4  # 0=Fire, 1=Earth, 2=Air, 3=Water
    # Fire signs: Libra(6) & Sagittarius(8) navamsas; Earth: Pisces(11) & Taurus(1);
    # Air: Pisces(11) & Gemini(2); Water: Cancer(3) & Virgo(5)
    targets = {0: (6, 8), 1: (11, 1), 2: (11, 2), 3: (3, 5)}
    return d9_s in targets[elem]


def is_pushkara_bhaga(l):
    s = sign(l)
    deg = l % 30
    return abs(deg - PUSHKARA_BHAGA_DEG[s]) <= 1.0


def check_sandhi_and_gandanta(l):
    s = sign(l)
    deg = l % 30
    rashi_sandhi = (deg < 1.0 or deg > 29.0)
    # Gandanta: Water-to-Fire junctions (Cancer->Leo, Scorpio->Sagittarius, Pisces->Aries)
    gandanta = False
    core_gandanta = False
    gandanta_type = None
    if s in (3, 7, 11) and deg >= 26.6667:
        gandanta = True
        core_gandanta = deg >= 29.2
        gandanta_type = f"Water-End Gandanta ({SIGNS[s]} {deg:.2f}°)"
    elif s in (0, 4, 8) and deg <= 3.3333:
        gandanta = True
        core_gandanta = deg <= 0.8
        gandanta_type = f"Fire-Start Gandanta ({SIGNS[s]} {deg:.2f}°)"
    return {
        "rashi_sandhi": rashi_sandhi,
        "gandanta": gandanta,
        "core_gandanta_48min": core_gandanta,
        "gandanta_detail": gandanta_type,
    }


def classify_gati(p, speed):
    \"\"\"Classify planetary motion state (Gati — Surya Siddhanta & BPHS).\"\"\"
    if p in ("Sun", "Moon"):
        return "Sama (Mean Direct)"
    if p in ("Rahu", "Ketu"):
        return "Vakra (Nitya Vakra / Mean Retrograde Node)"
    m = MEAN_SPEED.get(p, 0.5)
    if abs(speed) < 0.02 * m:
        return "Vikala / Stambhana (Stationary — स्तंभन/विकल)"
    if speed < 0:
        return "Vakra (Retrograde — वक्री)"
    if speed < 0.85 * m:
        return "Manda (Slow Direct — मंद)"
    if speed > 1.15 * m:
        return "Sheeghra / Atichara (Fast Direct — शीघ्र/अतिचारी)"
    return "Sama (Mean Direct — सम गति)"


def check_combustion(p, p_lon, sun_lon, is_retro):
    \"\"\"Check Surya Siddhanta Ch. 9 exact combustion (Asta / Moudhya) orbs.\"\"\"
    if p in ("Sun", "Rahu", "Ketu"):
        return {"combust": False, "orb_deg": None, "separation_deg": 0.0 if p == "Sun" else None}
    orbs = {
        "Moon": 12.0,
        "Mars": 17.0,
        "Mercury": 12.0 if is_retro else 14.0,
        "Jupiter": 11.0,
        "Venus": 8.0 if is_retro else 10.0,
        "Saturn": 15.0,
    }
    sep = abs((p_lon - sun_lon + 180) % 360 - 180)
    limit = orbs[p]
    return {
        "combust": sep <= limit,
        "orb_limit_deg": limit,
        "separation_from_sun_deg": round(sep, 2),
    }


def detect_graha_yuddha(P, Lats):
    \"\"\"Detect Planetary War (Graha Yuddha — Surya Siddhanta) among Mars, Mercury, Jupiter, Venus, Saturn (< 1 deg).\"\"\"
    true_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    wars = []
    for i in range(len(true_planets)):
        for j in range(i + 1, len(true_planets)):
            p1, p2 = true_planets[i], true_planets[j]
            sep = abs((P[p1] - P[p2] + 180) % 360 - 180)
            if sep <= 1.0:
                victor = p1 if Lats.get(p1, 0) >= Lats.get(p2, 0) else p2
                defeated = p2 if victor == p1 else p1
                wars.append({
                    "planets": [p1, p2],
                    "separation_deg": round(sep, 3),
                    "victor_jayee": victor,
                    "defeated_parajita": defeated,
                    "note_hi": f"{p1} और {p2} के मध्य ग्रह-युद्ध ({sep:.2f}° अंतर): उत्तरी अक्षांश के कारण {victor} विजयी (जयी) है।",
                })
    return wars


def parse_dt(p):
    return datetime.strptime(p["dob"] + " " + p["tob"], "%Y-%m-%d %H:%M")


def jd_of(dt_local, tz):
    ut = dt_local - timedelta(hours=tz)
    return swe.julday(ut.year, ut.month, ut.day, ut.hour + ut.minute / 60 + ut.second / 3600)


def compute_local_sunrise(dt_local, lat, lon, tz):
    \"\"\"Compute true local Vedic sunrise time (upper limb with atmospheric refraction) for birth date.\"\"\"
    midnight_local = datetime(dt_local.year, dt_local.month, dt_local.day, 0, 0)
    jd_midnight_ut = jd_of(midnight_local, tz)
    try:
        res, tret = swe.rise_trans(
            jd_midnight_ut, swe.SUN, swe.CALC_RISE, (lon, lat, 0.0), 1013.25, 15.0
        )
        if res == 0 and tret[0] > 0:
            sr_ut_jd = tret[0]
            y, m, d, hr_ut = swe.revjul(sr_ut_jd)
            sr_dt = datetime(y, m, d) + timedelta(hours=hr_ut + tz)
            return sr_dt.strftime("%H:%M")
    except Exception:
        pass
    # Analytical fallback using solar declination & equation of time
    day_of_year = dt_local.timetuple().tm_yday
    b = 2 * math.pi * (day_of_year - 81) / 365.0
    eot_min = 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)
    decl = math.radians(23.45 * math.sin(2 * math.pi * (284 + day_of_year) / 365.0))
    lat_r = math.radians(max(-60.0, min(60.0, lat)))
    cos_ha = max(-1.0, min(1.0, -math.tan(lat_r) * math.tan(decl)))
    ha_deg = math.degrees(math.acos(cos_ha))
    sr_hours = 12.0 - (ha_deg / 15.0) - (lon / 15.0 - tz) - (eot_min / 60.0)
    sr_h = int(sr_hours) % 24
    sr_m = int(round((sr_hours - int(sr_hours)) * 60)) % 60
    return f"{sr_h:02d}:{sr_m:02d}"


def compute_local_sunset(dt_local, lat, lon, tz):
    \"\"\"Compute true local Vedic sunset time (upper limb with atmospheric refraction) for birth date.\"\"\"
    midnight_local = datetime(dt_local.year, dt_local.month, dt_local.day, 0, 0)
    jd_midnight_ut = jd_of(midnight_local, tz)
    try:
        res, tret = swe.rise_trans(
            jd_midnight_ut, swe.SUN, swe.CALC_SET, (lon, lat, 0.0), 1013.25, 15.0
        )
        if res == 0 and tret[0] > 0:
            ss_ut_jd = tret[0]
            y, m, d, hr_ut = swe.revjul(ss_ut_jd)
            ss_dt = datetime(y, m, d) + timedelta(hours=hr_ut + tz)
            return ss_dt.strftime("%H:%M")
    except Exception:
        pass
    day_of_year = dt_local.timetuple().tm_yday
    b = 2 * math.pi * (day_of_year - 81) / 365.0
    eot_min = 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)
    decl = math.radians(23.45 * math.sin(2 * math.pi * (284 + day_of_year) / 365.0))
    lat_r = math.radians(max(-60.0, min(60.0, lat)))
    cos_ha = max(-1.0, min(1.0, -math.tan(lat_r) * math.tan(decl)))
    ha_deg = math.degrees(math.acos(cos_ha))
    ss_hours = 12.0 + (ha_deg / 15.0) - (lon / 15.0 - tz) - (eot_min / 60.0)
    ss_h = int(ss_hours) % 24
    ss_m = int(round((ss_hours - int(ss_hours)) * 60)) % 60
    return f"{ss_h:02d}:{ss_m:02d}"


def compute_panchanga(dt_local, P, sunrise_str):
    \"\"\"Compute authentic 5-limb Janma Panchanga including Sunrise Vedic Vara (Savana Dina).\"\"\"
    sun_lon = P["Sun"]
    moon_lon = P["Moon"]
    diff = (moon_lon - sun_lon) % 360.0

    # 1. Tithi (1..30)
    tithi_idx = int(diff // 12.0) + 1
    paksha = "Shukla Paksha (शुक्ल पक्ष)" if tithi_idx <= 15 else "Krishna Paksha (कृष्ण पक्ष)"
    tithi_names = [
        "Pratipada (प्रतिपदा)", "Dwitiya (द्वितीया)", "Tritiya (तृतीया)", "Chaturthi (चतुर्थी)", "Panchami (पंचमी)",
        "Shashthi (षष्ठी)", "Saptami (सप्तमी)", "Ashtami (अष्टमी)", "Navami (नवमी)", "Dashami (दशमी)",
        "Ekadashi (एकादशी)", "Dwadashi (द्वादशी)", "Trayodashi (त्रयोदशी)", "Chaturdashi (चतुर्दशी)", "Purnima (पूर्णिमा)",
        "Pratipada (प्रतिपदा)", "Dwitiya (द्वितीया)", "Tritiya (तृतीया)", "Chaturthi (चतुर्थी)", "Panchami (पंचमी)",
        "Shashthi (षष्ठी)", "Saptami (सप्तमी)", "Ashtami (अष्टमी)", "Navami (नवमी)", "Dashami (दशमी)",
        "Ekadashi (एकादशी)", "Dwadashi (द्वादशी)", "Trayodashi (त्रयोदशी)", "Chaturdashi (चतुर्दशी)", "Amavasya (अमावस्या)",
    ]

    # 2. Sunrise & Vedic Vara (Savana Dina)
    tob_str = dt_local.strftime("%H:%M")
    tob_min = dt_local.hour * 60 + dt_local.minute
    sr_parts = [int(x) for x in sunrise_str.split(":")]
    sr_min = sr_parts[0] * 60 + sr_parts[1]
    before_sunrise = tob_min < sr_min

    weekdays = [
        ("Monday", "सोमवार (Somavara)", "Moon", 2),
        ("Tuesday", "मंगलवार (Mangalavara)", "Mars", 9),
        ("Wednesday", "बुधवार (Budhavara)", "Mercury", 5),
        ("Thursday", "गुरुवार (Guruvara)", "Jupiter", 3),
        ("Friday", "शुक्रवार (Shukravara)", "Venus", 6),
        ("Saturday", "शनिवार (Shanivara)", "Saturn", 8),
        ("Sunday", "रविवार (Ravivara)", "Sun", 1),
    ]
    civil_wd = weekdays[dt_local.weekday()]
    vedic_wd = weekdays[(dt_local.weekday() - 1) % 7] if before_sunrise else civil_wd

    # 3. Nakshatra, Pada & Avakahada Nama-Akshara
    n_idx = nak(moon_lon)
    p_idx = pada(moon_lon)
    nama_akshara = AVAKAHADA_108[n_idx][p_idx - 1]

    # 4. Nitya Yoga (1..27)
    yoga_idx = int(((sun_lon + moon_lon) % 360.0) // (360.0 / 27.0))
    yoga_names = [
        "Vishkumbha (विष्कुम्भ)", "Priti (प्रीति)", "Ayushman (आयुष्मान)", "Saubhagya (सौभाग्य)", "Shobhana (शोभन)",
        "Atiganda (अतिगण्ड)", "Sukarma (सुकर्मा)", "Dhriti (धृति)", "Shula (शूल)", "Ganda (गण्ड)",
        "Vriddhi (वृद्धि)", "Dhruva (ध्रुव)", "Vyaghata (व्याघात)", "Harshana (हर्षण)", "Vajra (वज्र)",
        "Siddhi (सिद्धि)", "Vyatipata (व्यतीपात)", "Variyan (वरीयान)", "Parigha (परिघ)", "Shiva (शिव)",
        "Siddha (सिद्ध)", "Sadhya (साध्य)", "Shubha (शुभ)", "Shukla (शुक्ल)", "Brahma (ब्रह्म)",
        "Indra (इन्द्र)", "Vaidhriti (वैधृति)",
    ]

    # 5. Karana (60 half-tithis)
    k_idx = int(diff // 6.0)
    movable_karanas = [
        "Bava (बव)", "Balava (बालव)", "Kaulava (कौलाव)", "Taitila (तैतिल)",
        "Gara (गर)", "Vanija (वणिज)", "Vishti / Bhadra (विष्टि/भद्रा)",
    ]
    if k_idx == 0:
        karana_name = "Kimstughna (किंस्तुघ्न)"
    elif k_idx == 57:
        karana_name = "Shakuni (शकुनि)"
    elif k_idx == 58:
        karana_name = "Chatushpada (चतुष्पाद)"
    elif k_idx == 59:
        karana_name = "Naga (नाग)"
    else:
        karana_name = movable_karanas[(k_idx - 1) % 7]

    return {
        "local_sunrise": sunrise_str,
        "birth_time": tob_str,
        "born_before_sunrise": before_sunrise,
        "civil_weekday": {"en": civil_wd[0], "hi": civil_wd[1], "lord": civil_wd[2], "anka": civil_wd[3]},
        "vedic_savana_vara": {"en": vedic_wd[0], "hi": vedic_wd[1], "lord": vedic_wd[2], "anka": vedic_wd[3]},
        "tithi": {"index": tithi_idx, "name": tithi_names[tithi_idx - 1], "paksha": paksha},
        "janma_nakshatra": {
            "name": NAK[n_idx],
            "name_hi": NAK_HI[n_idx],
            "pada": p_idx,
            "lord": LORD[n_idx % 9],
            "avakahada_nama_akshara": nama_akshara,
        },
        "nitya_yoga": {"index": yoga_idx + 1, "name": yoga_names[yoga_idx]},
        "karana": {"half_tithi_index": k_idx + 1, "name": karana_name},
    }


def raw_chart(p):
    tz = p.get("tz", 5.5)
    dt = parse_dt(p)
    jd = jd_of(dt, tz)
    P = {}
    retro = {}
    speeds = {}
    lats = {}
    for n, i in BODIES:
        r = swe.calc_ut(jd, i, FL)[0]
        P[n] = r[0] % 360
        lats[n] = r[1]
        speeds[n] = r[3]
        retro[n] = r[3] < 0
    P["Ketu"] = (P["Rahu"] + 180) % 360
    lats["Ketu"] = -lats["Rahu"]
    speeds["Ketu"] = speeds["Rahu"]
    retro["Rahu"] = retro["Ketu"] = True
    asc_res = swe.houses_ex(jd, p["lat"], p["lon"], b'W', swe.FLG_SIDEREAL)
    asc = asc_res[1][0] % 360
    return dt, jd, P, retro, asc, speeds, lats


def compute_sripati_chalit(jd, lat, lon, P, la):
    \"\"\"Compute Sripati (Porphyry) Bhava Chalit cusps and check if any planet shifts house.\"\"\"
    try:
        cusps, _ = swe.houses_ex(jd, lat, lon, b'O', swe.FLG_SIDEREAL)
        # swe.houses_ex returns 12 cusps (0-indexed 0..11 or 1..12 depending on binding)
        c_list = list(cusps[:12]) if len(cusps) == 12 else list(cusps[1:13])
    except Exception:
        c_list = [((la + i) * 30.0) % 360.0 for i in range(12)]

    # Midpoints (Bhava Sandhis) between adjacent cusps
    sandhis = []
    for i in range(12):
        prev_c = c_list[(i - 1) % 12]
        cur_c = c_list[i]
        span = (cur_c - prev_c) % 360.0
        sandhis.append((prev_c + span / 2.0) % 360.0)

    def chalit_house_of(lon_deg):
        for h_idx in range(12):
            start = sandhis[h_idx]
            end = sandhis[(h_idx + 1) % 12]
            if start < end:
                if start <= lon_deg < end:
                    return h_idx + 1
            else:
                if lon_deg >= start or lon_deg < end:
                    return h_idx + 1
        return (sign(lon_deg) - la) % 12 + 1

    planet_chalit = {}
    shifted = []
    for k, v in P.items():
        rashi_h = (sign(v) - la) % 12 + 1
        ch_h = chalit_house_of(v)
        planet_chalit[k] = {
            "rashi_house": rashi_h,
            "chalit_house": ch_h,
            "shifted": rashi_h != ch_h,
        }
        if rashi_h != ch_h:
            shifted.append({
                "planet": k,
                "from_rashi_house": rashi_h,
                "to_chalit_house": ch_h,
                "note_hi": f"{k} राशि कुंडली में भाव {rashi_h} में है, किंतु श्रीपति भाव चलित में भाव {ch_h} का फल भी देगा।",
            })

    return {
        "system": "Sripati Bhava Chalit (Porphyry Midpoint Cusps)",
        "bhava_madhya_deg": [round(x, 2) for x in c_list],
        "bhava_sandhi_start_deg": [round(x, 2) for x in sandhis],
        "planets": planet_chalit,
        "shifted_planets": shifted,
    }


def compute_shadbala_and_avasthas(P, speeds, retro, asc, dt_local, sunrise_str, jd=None, sunset_str=None):
    \"\"\"Compute authentic BPHS Ch. 27 Shadbala (Virupas & Rupas), Ishta/Kashta Phala, and BPHS Ch. 45 Avasthas (Baladi, Jagradadi, Lajjitadi).\"\"\"
    la = sign(asc)
    house = lambda l: (sign(l) - la) % 12 + 1
    naisargika = {
        "Sun": 60.0, "Moon": 51.43, "Venus": 42.86, "Jupiter": 34.29,
        "Mercury": 25.71, "Mars": 17.14, "Saturn": 8.57,
    }
    min_rupas = {
        "Sun": 6.5, "Moon": 6.0, "Mars": 5.0, "Mercury": 7.0,
        "Jupiter": 6.5, "Venus": 5.5, "Saturn": 5.0,
    }
    dig_best_house = {
        "Jupiter": 1, "Mercury": 1, "Sun": 10, "Mars": 10,
        "Saturn": 7, "Moon": 4, "Venus": 4,
    }

    sr_parts = [int(x) for x in sunrise_str.split(":")]
    sr_min = sr_parts[0] * 60 + sr_parts[1]
    if sunset_str:
        ss_parts = [int(x) for x in sunset_str.split(":")]
        sunset_min = ss_parts[0] * 60 + ss_parts[1]
    else:
        sunset_min = 24 * 60 - sr_min
    tob_min = dt_local.hour * 60 + dt_local.minute
    is_day = sr_min <= tob_min < sunset_min
    paksha_angle = abs((P["Moon"] - P["Sun"] + 180.0) % 360.0 - 180.0)  # 0 at Amavasya, 180 at Purnima

    # Tribhaga ruler (1/3rd of true day or night)
    day_len = max(1.0, float(sunset_min - sr_min))
    night_len = max(1.0, float(24 * 60 - day_len))
    if is_day:
        third_idx = min(2, int(((tob_min - sr_min) / day_len) * 3.0))
        tribhaga_lord = ["Mercury", "Sun", "Saturn"][third_idx]
    else:
        elapsed_night = (tob_min - sunset_min) if tob_min >= sunset_min else (tob_min + 24 * 60 - sunset_min)
        third_idx = min(2, int((elapsed_night / night_len) * 3.0))
        tribhaga_lord = ["Moon", "Venus", "Mars"][third_idx]

    # Savana Weekday Lord (Dina Bala = 45 Virupas) & True Vedic Hora Lord (12 equal Horas of day / 12 of night)
    wd_lords = ["Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun"]
    savana_wd_idx = (dt_local.weekday() - 1) % 7 if tob_min < sr_min else dt_local.weekday()
    dina_lord = wd_lords[savana_wd_idx]
    chaldean_order = ["Sun", "Venus", "Mercury", "Moon", "Saturn", "Jupiter", "Mars"]
    if is_day:
        hora_idx = min(11, int(((tob_min - sr_min) / day_len) * 12.0))
    else:
        elapsed_night = (tob_min - sunset_min) if tob_min >= sunset_min else (tob_min + 24 * 60 - sunset_min)
        hora_idx = 12 + min(11, int((elapsed_night / night_len) * 12.0))
    hora_lord = chaldean_order[(chaldean_order.index(dina_lord) + hora_idx) % 7]

    # Saptavarga functions: D1, D2, D3, D7, D9, D12, D30
    saptavarga_fns = [sign, d2_hora, d3_drekkana, d7_saptamsa, d9, d12_dwadasamsa, d30_trimsamsa]
    saptavarga_scores = {
        "moolatrikona": 45.0,
        "own sign": 30.0,
        "great friend": 22.5,
        "friendly": 15.0,
        "neutral": 7.5,
        "enemy": 3.75,
        "great enemy": 1.875,
    }

    out = {}
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        lon = P[p]
        s = sign(lon)
        deg = lon % 30.0
        h = house(lon)
        dig = dignity(p, s, deg=deg, P=P)

        # 1. Sthana Bala = Uchcha + Saptavargaja + Ojhayugma (D1 & D9) + Kendradi + Drekkana
        deb_deg = (EXA_DEG[p] + 180.0) % 360.0
        arc_from_deb = abs((lon - deb_deg + 180.0) % 360.0 - 180.0)
        uchcha_bala = (arc_from_deb / 180.0) * 60.0

        saptavargaja = 0.0
        for v_idx, v_fn in enumerate(saptavarga_fns):
            v_s = v_fn(lon)
            if v_idx == 0:
                mt = MOOLATRIKONA_ZONES.get(p)
                if mt and v_s == mt[0] and mt[1] <= deg < mt[2]:
                    saptavargaja += 45.0
                    continue
            if v_s in OWN[p]:
                saptavargaja += 30.0
            else:
                # Compound Panchadha relationship in each varga
                v_P = {k: v_fn(val) * 30.0 + 15.0 for k, val in P.items()}
                pm = panchadha_maitri(p, v_s, P=v_P)
                saptavargaja += saptavarga_scores.get(pm, 7.5)

        kendradi = 60.0 if h in (1, 4, 7, 10) else 30.0 if h in (2, 5, 8, 11) else 15.0
        d9_s = d9(lon)
        ojha_d1 = 15.0 if ((s % 2 == 1 and p in ("Moon", "Venus")) or (s % 2 == 0 and p not in ("Moon", "Venus"))) else 0.0
        ojha_d9 = 15.0 if ((d9_s % 2 == 1 and p in ("Moon", "Venus")) or (d9_s % 2 == 0 and p not in ("Moon", "Venus"))) else 0.0
        drek_part = int(deg // 10.0)  # 0, 1, 2
        drekkana_bala = 15.0 if (
            (drek_part == 0 and p in ("Sun", "Mars", "Jupiter"))
            or (drek_part == 1 and p in ("Mercury", "Saturn"))
            or (drek_part == 2 and p in ("Moon", "Venus"))
        ) else 0.0
        sthana_bala = uchcha_bala + saptavargaja + kendradi + ojha_d1 + ojha_d9 + drekkana_bala

        # 2. Dig Bala (0..60 Virupas)
        best_h = dig_best_house[p]
        powerless_lon = ((la + best_h - 1 + 6) % 12) * 30.0 + 15.0
        dig_arc = abs((lon - powerless_lon + 180.0) % 360.0 - 180.0)
        dig_bala = (dig_arc / 180.0) * 60.0

        # 3. Kala Bala = Nathonnatha + Paksha + Tribhaga (Jupiter always 60!) + Dina/Hora + Ayana
        dist_from_midnight_min = min(tob_min, 1440 - tob_min)  # 0 at midnight, 720 at noon
        noon_fraction = dist_from_midnight_min / 720.0
        if p == "Mercury":
            nathonnatha = 60.0
        elif p in ("Sun", "Jupiter", "Venus"):
            nathonnatha = noon_fraction * 60.0
        else:
            nathonnatha = (1.0 - noon_fraction) * 60.0

        paksha_bala = (paksha_angle / 180.0) * 60.0 if p in ("Moon", "Jupiter", "Venus", "Mercury") else ((180.0 - paksha_angle) / 180.0) * 60.0
        if p == "Moon":
            paksha_bala *= 2.0  # BPHS: Chandra's Paksha Bala is doubled

        # BPHS Ch. 27: Jupiter ALWAYS receives 60 Virupas in Tribhaga Bala, plus the active 1/3rd lord receives 60 Virupas
        tribhaga_bala = 60.0 if (p == "Jupiter" or p == tribhaga_lord) else 0.0
        dina_hora_bala = (45.0 if p == dina_lord else 0.0) + (60.0 if p == hora_lord else 0.0)

        # Ayana Bala from exact Swiss Ephemeris Equatorial Declination (with true obliquity & latitude)
        eps_deg = 23.44
        decl_deg = None
        if jd is not None:
            try:
                body_map = {"Sun": 0, "Moon": 1, "Mercury": 2, "Venus": 3, "Mars": 4, "Jupiter": 5, "Saturn": 6}
                eps_deg = swe.calc_ut(jd, swe.ECL_NUT, 0)[0][0]
                decl_deg = swe.calc_ut(jd, body_map[p], swe.FLG_SWIEPH | swe.FLG_EQUATORIAL)[0][1]
            except Exception:
                decl_deg = None
        if decl_deg is None:
            aya = swe.get_ayanamsa_ut(jd) if jd is not None else 24.0
            trop_lon = (lon + aya) % 360.0
            decl_deg = eps_deg * math.sin(math.radians(trop_lon))
        if p in ("Sun", "Mars", "Jupiter", "Venus"):
            ayana_bala = max(0.0, min(60.0, ((eps_deg + decl_deg) / (2.0 * eps_deg)) * 60.0))
        elif p in ("Moon", "Saturn"):
            ayana_bala = max(0.0, min(60.0, ((eps_deg - decl_deg) / (2.0 * eps_deg)) * 60.0))
        else:
            ayana_bala = max(0.0, min(60.0, ((eps_deg + abs(decl_deg)) / (2.0 * eps_deg)) * 60.0))

        kala_bala = nathonnatha + paksha_bala + tribhaga_bala + dina_hora_bala + ayana_bala

        # 4. Cheshta Bala (0..60 Virupas)
        if p == "Sun":
            cheshta_bala = ayana_bala
        elif p == "Moon":
            cheshta_bala = (paksha_angle / 180.0) * 60.0
        else:
            if retro.get(p, False):
                cheshta_bala = 60.0
            else:
                sun_sep = abs((lon - P["Sun"] + 180.0) % 360.0 - 180.0)
                cheshta_bala = max(12.0, min(55.0, (sun_sep / 180.0) * 55.0))

        # 5. Naisargika Bala
        nais_bala = naisargika[p]

        # 6. Drik Bala (BPHS Ch. 27: +1/4 of benefic aspect strength minus 1/4 of malefic aspect strength)
        drik_sum = 0.0
        for other_p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if other_p == p:
                continue
            h_diff = (s - sign(P[other_p])) % 12 + 1
            asp_val = 0.0
            if h_diff == 7:
                asp_val = 60.0
            elif other_p == "Mars" and h_diff in (4, 8):
                asp_val = 60.0
            elif other_p == "Jupiter" and h_diff in (5, 9):
                asp_val = 60.0
            elif other_p == "Saturn" and h_diff in (3, 10):
                asp_val = 60.0
            elif h_diff in (4, 8):
                asp_val = 45.0
            elif h_diff in (5, 9):
                asp_val = 30.0
            elif h_diff in (3, 10):
                asp_val = 15.0
            if asp_val > 0:
                is_benefic = other_p in ("Jupiter", "Venus", "Mercury") or (other_p == "Moon" and paksha_angle >= 90.0)
                drik_sum += (asp_val / 4.0) if is_benefic else -(asp_val / 4.0)
        drik_bala = round(drik_sum, 1)

        total_virupas = round(sthana_bala + dig_bala + kala_bala + cheshta_bala + nais_bala + drik_bala, 1)
        total_rupas = round(total_virupas / 60.0, 2)
        req_rupas = min_rupas[p]
        ratio = round(total_rupas / req_rupas, 2)

        # Ishta Phala & Kashta Phala (BPHS Ch. 27)
        ishta = round(math.sqrt(max(0.0, uchcha_bala * cheshta_bala)), 1)
        kashta = round(math.sqrt(max(0.0, (60.0 - uchcha_bala) * (60.0 - cheshta_bala))), 1)

        # Avasthas (BPHS Ch. 45)
        tier_idx = min(4, int(deg // 6.0))
        if s % 2 == 1:
            tier_idx = 4 - tier_idx
        baladi_names = [
            "Bala (बाल — 25% फल)",
            "Kumara (कुमार — 50% फल)",
            "Yuva (युवा — 100% पूर्ण फल)",
            "Vriddha (वृद्ध — परिपक्व/न्यून फल)",
            "Mrita (मृत — सुप्त फल)",
        ]

        # B. Jagradadi
        if dig in ("exalted", "moolatrikona", "own sign"):
            jagradadi = "Jagrat (जाग्रत — 100% सजग फल)"
        elif dig in ("friendly", "neutral"):
            jagradadi = "Swapna (स्वप्न — 50% मध्यम फल)"
        else:
            jagradadi = "Sushupti (सुषुप्ति — संघर्षपूर्ण फल)"

        # C. Lajjitadi (BPHS Ch. 45 — uses exact planet combustion threshold!)
        same_sign_planets = [k for k, v in P.items() if k != p and sign(v) == s]
        malefics_with = [k for k in same_sign_planets if k in ("Sun", "Mars", "Saturn", "Rahu", "Ketu")]
        benefics_with = [k for k in same_sign_planets if k in ("Jupiter", "Venus", "Mercury")]
        is_comb = check_combustion(p, lon, P["Sun"], retro.get(p, False))["combust"]

        if dig in ("exalted", "moolatrikona", "own sign"):
            lajjitadi = "Garvita (गर्वित — आत्मविश्वास व उच्च उपलब्धि)"
        elif h == 5 and any(k in same_sign_planets for k in ("Rahu", "Ketu", "Saturn", "Mars")):
            lajjitadi = "Lajjita (लज्जित — संकोच या पंचम भाव में सतर्कता)"
        elif is_comb:
            lajjitadi = "Kshobhita (क्षोभित — सूर्य से अस्त/सान्निध्य प्रभाव)"
        elif benefics_with or dig == "friendly":
            lajjitadi = "Mudita (मुदित — प्रसन्न व सहयोगी अवस्था)"
        elif dig == "enemy" or malefics_with:
            lajjitadi = "Kshudhita (क्षुधित — अतिरिक्त प्रयास की आवश्यकता)"
        else:
            lajjitadi = "Svastha / Normal (स्वस्थ/सामान्य)"

        out[p] = {
            "sthana_bala": round(sthana_bala, 1),
            "saptavargaja_bala": round(saptavargaja, 1),
            "dig_bala": round(dig_bala, 1),
            "kala_bala": round(kala_bala, 1),
            "tribhaga_bala": round(tribhaga_bala, 1),
            "ayana_bala": round(ayana_bala, 1),
            "cheshta_bala": round(cheshta_bala, 1),
            "naisargika_bala": round(nais_bala, 1),
            "drik_bala": round(drik_bala, 1),
            "uchcha_bala": round(uchcha_bala, 1),
            "total_virupas": total_virupas,
            "total_rupas": total_rupas,
            "minimum_required_rupas": req_rupas,
            "shadbala_ratio": ratio,
            "meets_bphs_threshold": ratio >= 1.0,
            "ishta_phala_virupas": ishta,
            "kashta_phala_virupas": kashta,
            "ishta_dominant": ishta >= kashta,
            "panchadha_maitri": panchadha_maitri(p, s, P=P),
            "avasthas": {
                "baladi": baladi_names[tier_idx],
                "jagradadi": jagradadi,
                "lajjitadi": lajjitadi,
            },
        }
    return out


def compute_functional_nature_and_badhaka(la, P):
    \"\"\"Compute functional benefics/malefics/yogakaraka, Kendradhipati Dosha, Badhaka & Maraka for Lagna la (BPHS Ch. 34).\"\"\"
    house_of_sign = lambda s: (s - la) % 12 + 1
    lord_houses = {}
    for h in range(1, 13):
        s = (la + h - 1) % 12
        L = SIGNLORD[s]
        lord_houses.setdefault(L, []).append(h)

    trikonas = {1, 5, 9}
    kendras = {1, 4, 7, 10}
    trishadayas = {3, 6, 11}
    dusthanas = {6, 8, 12}

    benefics = []
    malefics = []
    yogakarakas = []
    neutrals = []
    kendradhipati_notes = []

    for p, hs in lord_houses.items():
        h_set = set(hs)
        owns_trikona = bool(h_set & trikonas)
        owns_kendra = bool(h_set & {4, 7, 10})
        if owns_trikona and owns_kendra and 1 not in h_set:
            yogakarakas.append(p)
            benefics.append(p)
        elif owns_trikona:
            benefics.append(p)
        elif h_set <= trishadayas or (bool(h_set & {6, 8, 12}) and not owns_trikona):
            if p in ("Jupiter", "Venus", "Mercury") and owns_kendra:
                kendradhipati_notes.append(
                    f"{p} को केंद्राधिपति दोष (भाव {hs} का स्वामी) लगता है, अतः इसकी शुभता कुंडली में इसके बल व युति पर निर्भर करेगी।"
                )
            malefics.append(p)
        else:
            if p in ("Jupiter", "Venus", "Mercury") and owns_kendra and not owns_trikona:
                kendradhipati_notes.append(
                    f"नैसर्गिक शुभ ग्रह {p} केंद्र भाव ({hs}) का स्वामी होने से केंद्राधिपति दोष से प्रभावित (तटस्थ/मिश्रित फलदाता) है।"
                )
            neutrals.append(p)

    # Badhaka Sthana (Prasna Marga & Jataka Parijata): Chara (0,3,6,9)->11th, Sthira (1,4,7,10)->9th, Dwiswabhava (2,5,8,11)->7th
    modality = la % 3
    badhaka_house = 11 if modality == 0 else 9 if modality == 1 else 7
    badhaka_sign = (la + badhaka_house - 1) % 12
    badhakesh = SIGNLORD[badhaka_sign]
    badhakesh_in_house = house_of_sign(sign(P[badhakesh]))

    # Maraka Sthana (2nd and 7th houses)
    maraka_2_lord = SIGNLORD[(la + 1) % 12]
    maraka_7_lord = SIGNLORD[(la + 6) % 12]

    return {
        "lagna_sign": SIGNS[la],
        "lagna_modality": "Chara (चर राशि)" if modality == 0 else "Sthira (स्थिर राशि)" if modality == 1 else "Dwiswabhava (द्विस्वभाव राशि)",
        "planet_house_lordships": lord_houses,
        "yogakarakas": yogakarakas,
        "functional_benefics_shubha": benefics,
        "functional_malefics_papa": malefics,
        "functional_neutrals_sama": neutrals,
        "kendradhipati_dosha_notes": kendradhipati_notes,
        "badhaka": {
            "badhaka_house": badhaka_house,
            "badhaka_sign": SIGNS[badhaka_sign],
            "badhakesh_planet": badhakesh,
            "badhakesh_placed_in_house": badhakesh_in_house,
            "note_hi": f"{SIGNS_HI[la]} लग्न ({'चर' if modality == 0 else 'स्थिर' if modality == 1 else 'द्विस्वभाव'}) के लिए भाव {badhaka_house} बाधक स्थान तथा {badhakesh} बाधकेश्वर है (वर्तमान में भाव {badhakesh_in_house} में स्थित)।",
        },
        "maraka": {
            "second_lord": maraka_2_lord,
            "seventh_lord": maraka_7_lord,
            "primary_marakas": list(dict.fromkeys([maraka_2_lord, maraka_7_lord])),
        },
    }


def compute_jaimini_system(P, asc):
    \"\"\"Compute Jaimini Sutras 7 Chara Karakas (AK..DK), Karakamsha, Swamsha, and Arudha Padas (with 1/7/4/10 exception & dual lordship).\"\"\"
    la = sign(asc)
    d9_la = d9(asc)
    seven = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    ranked = sorted(seven, key=lambda k: P[k] % 30.0, reverse=True)
    karaka_labels = [
        ("AK", "Atmakaraka (आत्मकारक — आत्मा व जीवन का सर्वोच्च उद्देश्य)"),
        ("AmK", "Amatyakaraka (अमात्यकारक — करियर, पद व सलाहकार)"),
        ("BK", "Bhratrukaraka (भ्रातृकारक — गुरु, भाई-बहन व साहस)"),
        ("MK", "Matrukaraka (मातृकारक — माता, भूमि व भावनात्मक सुख)"),
        ("PK", "Putrakaraka (पुत्रकारक — बुद्धि, संतान व सृजन)"),
        ("GK", "Gnatikaraka (ज्ञातिकारक — प्रतिस्पर्धा, रोग व बाधा-निवारण)"),
        ("DK", "Darakaraka (दाराकारक — जीवनसाथी, विवाह व साझेदारी)"),
    ]
    chara_karakas = {}
    for idx, p_name in enumerate(ranked):
        code, title = karaka_labels[idx]
        chara_karakas[code] = {
            "code": code,
            "title": title,
            "planet": p_name,
            "deg_in_sign": round(P[p_name] % 30.0, 2),
            "d1_sign": SIGNS[sign(P[p_name])],
            "d1_house": (sign(P[p_name]) - la) % 12 + 1,
            "d9_sign": SIGNS[d9(P[p_name])],
        }

    ak_planet = ranked[0]
    ak_d9_sign_idx = d9(P[ak_planet])
    ishta_devata_sign_idx = (ak_d9_sign_idx + 11) % 12  # 12th from Karakamsha
    d9_occupants_12th = [k for k, v in P.items() if d9(v) == ishta_devata_sign_idx]
    ishta_planet = d9_occupants_12th[0] if d9_occupants_12th else SIGNLORD[ishta_devata_sign_idx]

    # Jaimini Dual Lordship helper for Scorpio (7: Mars vs Ketu) & Aquarius (10: Saturn vs Rahu)
    def jaimini_sign_lord(s_idx):
        if s_idx not in (7, 10):
            return SIGNLORD[s_idx]
        p1, p2 = ("Mars", "Ketu") if s_idx == 7 else ("Saturn", "Rahu")
        s1, s2 = sign(P[p1]), sign(P[p2])
        # If one is in the sign itself and the other is not, the one outside is used for counting
        if s1 == s_idx and s2 != s_idx:
            return p2
        if s2 == s_idx and s1 != s_idx:
            return p1
        # Compare number of conjoined planets
        c1 = sum(1 for k, v in P.items() if k != p1 and sign(v) == s1)
        c2 = sum(1 for k, v in P.items() if k != p2 and sign(v) == s2)
        if c1 != c2:
            return p1 if c1 > c2 else p2
        # Tie-breaker: degree in sign (for Rahu/Ketu use 30 - deg)
        d1_deg = P[p1] % 30.0
        d2_deg = 30.0 - (P[p2] % 30.0)
        return p1 if d1_deg >= d2_deg else p2

    # 2. Arudha Padas A1..A12 with complete Jaimini "Swasthe Darasthe" 1st/7th/4th/10th exception (BPHS Ch. 29)
    arudhas = {}
    for h in range(1, 13):
        h_sign = (la + h - 1) % 12
        L = jaimini_sign_lord(h_sign)
        l_sign = sign(P[L])
        dist = (l_sign - h_sign) % 12
        raw_arudha = (l_sign + dist) % 12
        # Rule: Arudha can NEVER fall in 1st (dist==0 or dist==6) or 7th (dist==3 or dist==9) from the Bhava!
        if dist == 0:
            arudha_sign = (h_sign + 9) % 12
            exception = "Lord in 1st from Bhava -> shifted to 10th from Bhava"
        elif dist == 6:
            arudha_sign = (h_sign + 3) % 12
            exception = "Lord in 7th from Bhava -> shifted to 4th from Bhava"
        elif dist == 3:
            arudha_sign = (h_sign + 3) % 12
            exception = "Lord in 4th from Bhava (raw 7th forbidden) -> shifted to 4th from Bhava"
        elif dist == 9:
            arudha_sign = (h_sign + 3) % 12
            exception = "Lord in 10th from Bhava (raw 7th forbidden) -> shifted to 4th from Bhava"
        else:
            arudha_sign = raw_arudha
            exception = None

        code = "AL" if h == 1 else "UL" if h == 12 else f"A{h}"
        arudhas[code] = {
            "house_number": h,
            "code": code,
            "sign": SIGNS[arudha_sign],
            "sign_hi": SIGNS_HI[arudha_sign],
            "house_from_lagna": (arudha_sign - la) % 12 + 1,
            "bhava_lord_used": L,
            "lord_of_arudha": SIGNLORD[arudha_sign],
            "occupants": [k for k, v in P.items() if sign(v) == arudha_sign],
            "exception_applied": exception,
        }

    return {
        "chara_karakas": chara_karakas,
        "karakamsha": {
            "atmakaraka_planet": ak_planet,
            "karakamsha_sign": SIGNS[ak_d9_sign_idx],
            "karakamsha_sign_hi": SIGNS_HI[ak_d9_sign_idx],
            "karakamsha_house_in_d1": (ak_d9_sign_idx - la) % 12 + 1,
            "karakamsha_house_in_d9": (ak_d9_sign_idx - d9_la) % 12 + 1,
            "tenth_from_karakamsha_sign": SIGNS[(ak_d9_sign_idx + 9) % 12],
            "twelfth_from_karakamsha_ishta_sign": SIGNS[ishta_devata_sign_idx],
            "d9_occupants_in_12th_from_kl": d9_occupants_12th,
            "ishta_sign_lord": ishta_planet,
        },
        "arudha_padas": arudhas,
        "key_padas": {
            "AL_arudha_lagna": arudhas["AL"],
            "UL_upapada_lagna": arudhas["UL"],
            "A7_darapada": arudhas["A7"],
            "A10_rajyapada": arudhas["A10"],
        },
    }


def compute_ashtakavarga(P, asc):
    \"\"\"Compute exact Parashari Bhinna Ashtakavarga (BAV) and Sarvashtakavarga (SAV = 337 Bindus).\"\"\"
    la = sign(asc)
    contributors = {p: sign(P[p]) for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]}
    contributors["Lagna"] = la

    bav_by_sign = {}
    bav_by_house = {}
    sav_by_sign_idx = [0] * 12

    for target_p, rules in BAV_RULES.items():
        sign_scores = [0] * 12
        for contrib_name, offsets in rules.items():
            c_sign = contributors[contrib_name]
            for off in offsets:
                s_idx = (c_sign + off - 1) % 12
                sign_scores[s_idx] += 1
                sav_by_sign_idx[s_idx] += 1

        bav_by_sign[target_p] = {SIGNS[i]: sign_scores[i] for i in range(12)}
        bav_by_house[target_p] = {h: sign_scores[(la + h - 1) % 12] for h in range(1, 13)}

    sav_houses = {h: sav_by_sign_idx[(la + h - 1) % 12] for h in range(1, 13)}
    sav_signs = {SIGNS[i]: sav_by_sign_idx[i] for i in range(12)}

    vitta_aya_ratio = f"11th House ({sav_houses[11]} bindus) vs 12th House ({sav_houses[12]} bindus) & 10th House ({sav_houses[10]} bindus)"
    strongest_houses = sorted(sav_houses.items(), key=lambda kv: kv[1], reverse=True)[:3]
    weakest_houses = sorted(sav_houses.items(), key=lambda kv: kv[1])[:3]

    return {
        "total_sav_bindus": sum(sav_by_sign_idx),
        "sarvashtakavarga_houses": sav_houses,
        "sarvashtakavarga_signs": sav_signs,
        "bhinna_ashtakavarga_houses": bav_by_house,
        "bhinna_ashtakavarga_signs": bav_by_sign,
        "planet_natal_bav_scores": {
            p: bav_by_sign[p][SIGNS[sign(P[p])]]
            for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        },
        "summary": {
            "vitta_aya_balance": vitta_aya_ratio,
            "savings_surplus_favorable": sav_houses[11] > sav_houses[12] and sav_houses[2] >= 25,
            "strongest_houses": [{"house": h, "sign": SIGNS[(la + h - 1) % 12], "bindus": b} for h, b in strongest_houses],
            "weakest_houses": [{"house": h, "sign": SIGNS[(la + h - 1) % 12], "bindus": b} for h, b in weakest_houses],
        },
    }


def _add_calendar_years(dt_obj, int_years):
    \"\"\"Add exact integer calendar years to a datetime without leap-year date drift.\"\"\"
    try:
        return dt_obj.replace(year=dt_obj.year + int_years)
    except ValueError:
        return dt_obj.replace(year=dt_obj.year + int_years, day=28)


def dasha_tree(moon, birth):
    \"\"\"Compute Vimshottari Mahadasha -> Antardasha -> Pratyantardasha tree with exact calendar-year anniversaries.\"\"\"
    n = nak(moon)
    frac = (moon % (360.0 / 27.0)) / (360.0 / 27.0)
    idx = LORD.index(LORD[n % 9])
    t = birth
    out = []
    for k in range(9):
        L = LORD[(idx + k) % 9]
        if k == 0:
            rem_yrs = DYEARS[L] * (1.0 - frac)
            e = t + timedelta(days=rem_yrs * 365.2425)
            full_start = _add_calendar_years(e, -DYEARS[L])
        else:
            e = _add_calendar_years(t, DYEARS[L])
            full_start = t
        full_tot = (e - full_start).total_seconds()
        ts = full_start
        sub = []
        for j in range(9):
            A = LORD[(idx + k + j) % 9]
            d = full_tot * DYEARS[A] / 120.0
            s2 = ts
            e2 = e if j == 8 else (ts + timedelta(seconds=d))
            ts = e2
            if e2 <= t:
                continue
            p_ts = s2
            p_tot = (e2 - s2).total_seconds()
            pratyantars = []
            for m_idx in range(9):
                P_lord = LORD[(idx + k + j + m_idx) % 9]
                p_sec = p_tot * DYEARS[P_lord] / 120.0
                ps = p_ts
                pe = e2 if m_idx == 8 else (p_ts + timedelta(seconds=p_sec))
                p_ts = pe
                if pe <= t:
                    continue
                pratyantars.append({
                    "lord": P_lord,
                    "start": max(ps, t).date().isoformat(),
                    "end": pe.date().isoformat(),
                })
            sub.append({
                "lord": A,
                "start": max(s2, t).date().isoformat(),
                "end": e2.date().isoformat(),
                "pratyantardashas": pratyantars,
            })
        out.append({
            "lord": L,
            "start": t.date().isoformat(),
            "end": e.date().isoformat(),
            "antardashas": sub,
        })
        t = e
    return out


def compute_yogini_dasha(moon, birth, target_date=None):
    \"\"\"Compute classical 36-year Yogini Dasha (BPHS Ch. 46) as a secondary conditional Dasha check.\"\"\"
    if target_date is None:
        target_date = datetime.now().date().isoformat()
    yoginis = [
        ("Mangala (मंगला)", "Moon", 1),
        ("Pingala (पिंगला)", "Sun", 2),
        ("Dhanya (धान्या)", "Jupiter", 3),
        ("Bhramari (भ्रामरी)", "Mars", 4),
        ("Bhadrika (भद्रिका)", "Mercury", 5),
        ("Ulka (उल्का)", "Saturn", 6),
        ("Siddha (सिद्धा)", "Venus", 7),
        ("Sankata (संकटा)", "Rahu", 8),
    ]
    n_idx = nak(moon)
    frac = (moon % (360.0 / 27.0)) / (360.0 / 27.0)
    start_y_idx = ((n_idx + 1 + 3) % 8) - 1
    if start_y_idx < 0:
        start_y_idx = 7

    cur = birth
    periods = []
    active = None
    for step in range(24):
        y_name, y_lord, y_yrs = yoginis[(start_y_idx + step) % 8]
        if step == 0:
            eff_yrs = y_yrs * (1.0 - frac)
            end = cur + timedelta(days=eff_yrs * 365.2425)
        else:
            eff_yrs = y_yrs
            end = _add_calendar_years(cur, y_yrs)
        entry = {
            "yogini": y_name,
            "lord": y_lord,
            "years": round(eff_yrs, 2),
            "start": cur.date().isoformat(),
            "end": end.date().isoformat(),
        }
        periods.append(entry)
        if entry["start"] <= target_date < entry["end"]:
            active = entry
        cur = end
    return {"active_yogini": active, "timeline_sample": periods[:12]}


def aspects_on(P, asc, h):
    la = sign(asc)
    hs = (la + h - 1) % 12
    out = []
    # Parashari Drishti: 7th for all 7 planets; special aspects for Mars (4,8), Jupiter (5,9), Saturn (3,10); trinal (5,9) for Rahu/Ketu
    A = {"Mars": [4, 7, 8], "Jupiter": [5, 7, 9], "Saturn": [3, 7, 10], "Rahu": [5, 9], "Ketu": [5, 9]}
    for k, v in P.items():
        d = (hs - sign(v)) % 12 + 1
        if (k not in ("Rahu", "Ketu") and d == 7) or d in A.get(k, []):
            out.append(k)
    return out


def yogas(P, asc):
    \"\"\"Evaluate classical Parashari Rajayogas, Dhana Yogas, Pancha Mahapurusha, Lunar/Solar Yogas & Neecha Bhanga.\"\"\"
    la = sign(asc)
    pos = {k: sign(v) for k, v in P.items()}
    H = lambda k: (pos[k] - la) % 12 + 1
    out = []

    # 1. Pancha Mahapurusha Yogas
    names = {"Mars": "Ruchaka", "Mercury": "Bhadra", "Jupiter": "Hamsa", "Venus": "Malavya", "Saturn": "Shasha"}
    for p, nm in names.items():
        dig_p = dignity(p, pos[p], deg=P[p] % 30.0)
        if dig_p in ("own sign", "moolatrikona", "exalted") and H(p) in (1, 4, 7, 10):
            out.append({
                "name": f"{nm} (Pancha Mahapurusha Rajayoga)",
                "strength": "strong",
                "detail": f"{p} in {dig_p} in Kendra house {H(p)}",
            })
        elif dig_p in ("own sign", "moolatrikona", "exalted") and (pos[p] - pos["Moon"]) % 12 in (0, 3, 6, 9):
            out.append({
                "name": f"{nm} (Chandra-Kendra Mahapurusha)",
                "strength": "medium-strong",
                "detail": f"{p} in {dig_p} in Kendra from Moon (house {H(p)} from Lagna)",
            })

    # 2. Gaja Kesari, Budhaditya, Chandra-Mangala, Guru-Mangala
    if (pos["Jupiter"] - pos["Moon"]) % 12 in (0, 3, 6, 9):
        out.append({"name": "Gaja Kesari Yoga", "strength": "strong" if dignity("Jupiter", pos["Jupiter"]) != "debilitated" else "medium", "detail": "Jupiter in a Kendra from the Moon"})
    if pos["Sun"] == pos["Mercury"]:
        sep = abs((P["Sun"] - P["Mercury"] + 180) % 360 - 180)
        out.append({
            "name": "Budhaditya Yoga",
            "strength": "medium (combust proximity)" if sep < 14 else "strong",
            "detail": f"Sun-Mercury conjunct in house {H('Sun')} ({sep:.1f}° apart)",
        })
    if pos["Moon"] == pos["Mars"] or (pos["Mars"] - pos["Moon"]) % 12 == 6:
        out.append({"name": "Chandra-Mangala Dhana Yoga", "strength": "medium-strong", "detail": "Moon and Mars conjunct or mutually aspecting"})
    if pos["Jupiter"] == pos["Mars"] or (pos["Mars"] - pos["Jupiter"]) % 12 == 6:
        out.append({"name": "Guru-Mangala Dharma-Karma Yoga", "strength": "strong", "detail": f"Jupiter and Mars linked in house {H('Jupiter')}/{H('Mars')}"})

    # 3. Classical Lunar Yogas: Sunapha, Anapha, Durudhura
    m_s = pos["Moon"]
    second_from_m = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn") if pos[p] == (m_s + 1) % 12]
    twelfth_from_m = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn") if pos[p] == (m_s - 1) % 12]
    if second_from_m and twelfth_from_m:
        out.append({"name": "Durudhura Yoga", "strength": "strong", "detail": f"Moon flanked by {second_from_m} (2nd) and {twelfth_from_m} (12th)"})
    elif second_from_m:
        out.append({"name": "Sunapha Yoga", "strength": "medium-strong", "detail": f"Self-earned wealth/intelligence via {second_from_m} in 2nd from Moon"})
    elif twelfth_from_m:
        out.append({"name": "Anapha Yoga", "strength": "medium-strong", "detail": f"Dignity and influence via {twelfth_from_m} in 12th from Moon"})

    # 4. Solar Yogas: Vesi, Vasi, Ubhayachari (distinguishing Shubha vs Mishra vs Papa Ubhayachari)
    s_s = pos["Sun"]
    second_from_s = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn") if pos[p] == (s_s + 1) % 12]
    twelfth_from_s = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn") if pos[p] == (s_s - 1) % 12]
    if second_from_s and twelfth_from_s:
        flanking = set(second_from_s + twelfth_from_s)
        has_mal = bool(flanking & {"Mars", "Saturn"})
        has_ben = bool(flanking & {"Jupiter", "Venus", "Mercury"})
        if has_ben and not has_mal:
            u_name = "Shubha Ubhayachari Yoga (शुभ उभयचारी योग)"
        elif has_mal and not has_ben:
            u_name = "Papa Ubhayachari Yoga (पाप उभयचारी / सूर्य पाप-कर्तरी)"
        else:
            u_name = "Mishra Ubhayachari Yoga (मिश्रित उभयचारी सूर्य योग)"
        out.append({"name": u_name, "strength": "strong" if has_ben else "medium", "detail": f"Sun flanked by {second_from_s} (2nd) and {twelfth_from_s} (12th)"})

    # 5. Parashari Kendra-Trikona Rajayoga & Dharma-Karmadhipati (9L + 10L)
    l1 = SIGNLORD[la]
    l5 = SIGNLORD[(la + 4) % 12]
    l9 = SIGNLORD[(la + 8) % 12]
    l10 = SIGNLORD[(la + 9) % 12]
    if pos[l9] == pos[l10] or (pos[l9] == (la + 9) % 12 and pos[l10] == (la + 8) % 12):
        out.append({"name": "Dharma-Karmadhipati Rajayoga (9th & 10th Lords)", "strength": "strong", "detail": f"9th lord {l9} and 10th lord {l10} united in house {H(l9)}"})
    if pos[l1] == pos[l5] or pos[l1] == pos[l9]:
        partner = l5 if pos[l1] == pos[l5] else l9
        out.append({"name": "Lagnadhipati-Trikona Rajayoga", "strength": "strong", "detail": f"Lagna lord {l1} conjunct Trikona lord {partner} in house {H(l1)}"})

    # 6. Parivartana Yoga (Mutual Exchange of Signs)
    seven_p = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    checked_pairs = set()
    for p1 in seven_p:
        s1 = pos[p1]
        p2 = SIGNLORD[s1]
        if p1 != p2 and (p2, p1) not in checked_pairs:
            s2 = pos[p2]
            if SIGNLORD[s2] == p1:
                checked_pairs.add((p1, p2))
                h1, h2 = H(p1), H(p2)
                p_type = "Dainya Parivartana" if (h1 in (6, 8, 12) or h2 in (6, 8, 12)) else "Khala Parivartana" if (3 in (h1, h2)) else "Maha Parivartana Rajayoga"
                out.append({
                    "name": f"{p_type} ({p1} <-> {p2})",
                    "strength": "strong" if "Maha" in p_type else "medium",
                    "detail": f"{p1} (in house {h1}) and {p2} (in house {h2}) exchange signs",
                })

    # 7. Neecha Bhanga Rajayoga
    for p in seven_p:
        if dignity(p, pos[p]) == "debilitated":
            disp = SIGNLORD[pos[p]]
            exa_lord = next((k for k, v in EXA.items() if v == pos[p]), None)
            ok = []
            if (pos[disp] - la) % 12 in (0, 3, 6, 9):
                ok.append(f"dispositor {disp} in Kendra from Lagna")
            if (pos[disp] - pos["Moon"]) % 12 in (0, 3, 6, 9):
                ok.append(f"dispositor {disp} in Kendra from Moon")
            if exa_lord and (pos[exa_lord] - la) % 12 in (0, 3, 6, 9):
                ok.append(f"exaltation lord {exa_lord} in Kendra from Lagna")
            if d9(P[p]) == EXA[p] or d9(P[p]) in OWN[p]:
                ok.append(f"{p} strong (own/exalted) in Navamsa D9")
            out.append({
                "name": "Neecha Bhanga Rajayoga" if ok else "Debilitation (Neecha)",
                "planet": p,
                "strength": "strong" if len(ok) >= 2 else "medium" if ok else "caution",
                "detail": "; ".join(ok) or f"{p} debilitated in house {H(p)}",
            })

    # 8. Vipareeta Rajayoga (Harsha, Sarala, Vimala)
    for h, nm in ((6, "Harsha"), (8, "Sarala"), (12, "Vimala")):
        L = SIGNLORD[(la + h - 1) % 12]
        if H(L) in (6, 8, 12):
            out.append({
                "name": f"{nm} (Vipareeta Raja Yoga)",
                "strength": "medium-strong",
                "detail": f"{h}th lord {L} placed in Dusthana house {H(L)}",
            })
    return out


def mangal(P, asc):
    \"\"\"Strict Parashari Mangal Dosha (BPHS Ch. 80 & Phaladeepika):
    - 7th (Saptama) & 8th (Ashtama) house Mars from Lagna are severe Lagna Manglik placements.
      Benefic aspect or dignity mitigates harshness (mitigations), NEVER cancelling present_from_lagna to False.
    - 1st, 2nd, 4th, 12th house Mars from Lagna are moderate-to-strong Lagna Manglik placements.
    - If Mars is NOT in {1, 2, 4, 7, 8, 12} from Lagna (e.g., 9th house Mars with Jupiter), classify clearly as
      Non-Manglik from Lagna (अमांगलिक) or Mild Chandra-Manglik (Moon-chart only).
    \"\"\"
    la = sign(asc)
    m = sign(P["Mars"])
    fl = (m - la) % 12 + 1
    fm = (m - sign(P["Moon"])) % 12 + 1
    fv = (m - sign(P["Venus"])) % 12 + 1
    bad = (1, 2, 4, 7, 8, 12)

    lagna_manglik = fl in bad
    moon_manglik = fm in bad
    venus_manglik = fv in bad

    mitigations = []
    jh = (m - sign(P["Jupiter"])) % 12 + 1
    if jh in (5, 7, 9) or sign(P["Jupiter"]) == m:
        mitigations.append("Jupiter aspects or conjoins Mars (बृहस्पति की शुभ दृष्टि/युति से उग्रता में कमी)")
    if dignity("Mars", m) in ("own sign", "exalted"):
        mitigations.append("Mars in own/exalted sign (स्वराशि/उच्च का मंगल — रचनात्मक ऊर्जा)")
    if sign(P["Venus"]) == m or sign(P["Moon"]) == m:
        mitigations.append("Benefic conjunction softens interpersonal friction")

    if fl in (7, 8):
        subtype = "Saptama Manglik (सप्तम भाव लग्न मांगलिक)" if fl == 7 else "Ashtama Manglik (अष्टम भाव लग्न मांगलिक)"
        severity = "High (Severe Parashari Lagna Manglik — Never Cancelled to Non-Manglik)"
        status_hi = (
            f"पूर्ण लग्न मांगलिक ({subtype}): मंगल लग्न से भाव {fl} में स्थित है। "
            f"शास्त्रीय नियम के अनुसार सप्तम/अष्टम मंगल में शुभ दृष्टि या राशि बल से कठोरता कम होती है, पर मांगलिक दोष समाप्त नहीं होता; "
            f"विवाह में मांगलिक/सम-बल मिलान एवं कुंभ/अर्क विवाह अथवा मंगल शांति आवश्यक है।"
        )
        present_primary = True
    elif fl in (1, 2, 4, 12):
        subtype = f"Lagna Manglik (House {fl})"
        severity = "Moderate Lagna Manglik (मध्यम लग्न मांगलिक)"
        status_hi = (
            f"लग्न मांगलिक (भाव {fl}): मंगल लग्न से भाव {fl} में स्थित है। "
            + ("शुभ प्रभावों से इसकी तीव्रता नियंत्रित है, फिर भी विवाह मिलान में भाव-संतुलन देखें।" if mitigations else "विवाह मिलान में मंगल संतुलन का ध्यान रखें।")
        )
        present_primary = True
    elif moon_manglik:
        subtype = f"Non-Manglik from Lagna / Mild Chandra-Manglik (Moon House {fm})"
        severity = "Low (Non-Manglik from Lagna; Mild Moon-Chart Placement Only)"
        status_hi = (
            f"लग्न कुंडली से अमांगलिक (मंगल भाव {fl} में शुभ/तटस्थ स्थान पर है)। "
            f"केवल चंद्र कुंडली से भाव {fm} में होने से आंशिक चंद्र-मांगलिक प्रभाव है"
            + (f", जो गुरु/शुभ प्रभाव ({'; '.join(mitigations)}) से पूर्णतः सौम्य व निष्प्रभावी है।" if mitigations else "।")
        )
        present_primary = False
    else:
        subtype = "Purely Non-Manglik (पूर्णतः अमांगलिक)"
        severity = "None (Non-Manglik)"
        status_hi = f"पूर्णतः अमांगलिक: मंगल लग्न से भाव {fl} तथा चंद्र से भाव {fm} में दोष-मुक्त स्थित है।"
        present_primary = False

    return {
        "from_lagna": fl,
        "from_moon": fm,
        "from_venus": fv,
        "present_from_lagna": lagna_manglik,
        "present_from_moon": moon_manglik,
        "present_from_venus": venus_manglik,
        "present": present_primary,
        "subtype": subtype,
        "severity": severity,
        "status_hi": status_hi,
        "mitigations": mitigations,
        "cancellations": mitigations,  # backward-compatible key
    }


RATNA_CATALOG = {
    "Sun": {"ratna_hi": "माणिक्य (Ruby)", "upratna_hi": "गार्नेट / लालड़ी (Red Garnet)", "metal": "सोना या तांबा (Gold/Copper)", "finger": "अनामिका (Ring Finger)", "day": "रविवार प्रातः (सूर्य होरा)", "mantra": "ॐ घृणि सूर्याय नमः"},
    "Moon": {"ratna_hi": "सच्चा मोती (Natural Pearl)", "upratna_hi": "मूनस्टोन (Moonstone)", "metal": "चांदी (Silver)", "finger": "कनिष्ठिका (Little Finger)", "day": "सोमवार प्रातः (चंद्र होरा)", "mantra": "ॐ सों सोमाय नमः"},
    "Mars": {"ratna_hi": "लाल मूंगा (Red Coral)", "upratna_hi": "रेड कार्नेलियन (Red Carnelian)", "metal": "सोना या तांबा (Gold/Copper)", "finger": "अनामिका (Ring Finger)", "day": "मंगलवार प्रातः (मंगल होरा)", "mantra": "ॐ अं अंगारकाय नमः"},
    "Mercury": {"ratna_hi": "पन्ना (Emerald)", "upratna_hi": "पेरिडॉट / ओनिक्स (Peridot/Green Tourmaline)", "metal": "सोना या चांदी (Gold/Silver)", "finger": "कनिष्ठिका (Little Finger)", "day": "बुधवार प्रातः (बुध होरा)", "mantra": "ॐ बुं बुधाय नमः"},
    "Jupiter": {"ratna_hi": "पीला पुखराज (Yellow Sapphire)", "upratna_hi": "सुनहला (Golden Topaz / Citrine)", "metal": "सोना या पंचधातु (Gold/Panchdhatu)", "finger": "तर्जनी (Index Finger)", "day": "गुरुवार प्रातः (गुरु होरा)", "mantra": "ॐ बृं बृहस्पतये नमः"},
    "Venus": {"ratna_hi": "हीरा / फायर ओपल (Diamond / White Opal)", "upratna_hi": "सफेद जरकन / स्फटिक (White Zircon/Quartz)", "metal": "चांदी या प्लैटिनम/सोना (Silver/White Gold)", "finger": "मध्यमा या अनामिका (Middle/Ring Finger)", "day": "शुक्रवार प्रातः (शुक्र होरा)", "mantra": "ॐ शुं शुक्राय नमः"},
    "Saturn": {"ratna_hi": "नीलम (Blue Sapphire)", "upratna_hi": "कटैला / नीली (Amethyst / Iolite)", "metal": "पंचधातु या चांदी/लोहा (Panchdhatu/Silver)", "finger": "मध्यमा (Middle Finger)", "day": "शनिवार सायं (शनि होरा)", "mantra": "ॐ शं शनैश्चराय नमः"},
    "Rahu": {"ratna_hi": "गोमेद (Hessonite)", "upratna_hi": "ब्राउन जिरकॉन", "metal": "चांदी या अष्टधातु", "finger": "मध्यमा (Middle Finger)", "day": "शनिवार सायं", "mantra": "ॐ रां राहवे नमः"},
    "Ketu": {"ratna_hi": "लहसुनिया (Cat's Eye)", "upratna_hi": "टाइगर आई", "metal": "चांदी या पंचधातु", "finger": "मध्यमा या कनिष्ठिका", "day": "मंगलवार या शनिवार", "mantra": "ॐ कें केतवे नमः"},
}


def compute_ratna_vigyan_matrix(la, P, shadbala, func_nature):
    \"\"\"Compute Shastric Trikona-based Gemstone Prescription (1L, 9L, 5L) & Forbidden Stones with full logic.\"\"\"
    H = lambda k: (sign(P[k]) - la) % 12 + 1
    l1 = SIGNLORD[la]
    l5 = SIGNLORD[(la + 4) % 12]
    l9 = SIGNLORD[(la + 8) % 12]
    lord_houses = func_nature["planet_house_lordships"]

    recommended = []
    seen = set()
    for role_hi, p in [
        ("1. जीवन एवं लग्न-रक्षा रत्न (Life & Immunity Stone — Lagnesh 1L)", l1),
        ("2. भाग्य एवं धर्म-उन्नति रत्न (Fortune & Dharma Stone — Bhagyesh 9L)", l9),
        ("3. प्रज्ञा, मेधा एवं निर्णय रत्न (Intellect & Authority Stone — Panchamesh 5L)", l5),
    ]:
        if p in seen:
            continue
        seen.add(p)
        cat = RATNA_CATALOG[p]
        h_p = H(p)
        hs_owned = lord_houses.get(p, [])
        sb = shadbala.get(p, {})
        dig_p = dignity(p, sign(P[p]), deg=P[p] % 30.0, P=P)
        caution_note = ""
        if h_p in (6, 8, 12):
            caution_note = f" (चूँकि {p} भाव {h_p} में स्थित है, अतः धारण करने से पूर्व 3 दिन तकिए के नीचे रखकर परीक्षण करें)"
        recommended.append({
            "role": role_hi,
            "planet": p,
            "houses_owned": hs_owned,
            "placed_in_house": h_p,
            "dignity": dig_p,
            "shadbala_ratio": sb.get("shadbala_ratio"),
            "primary_ratna": cat["ratna_hi"],
            "upratna": cat["upratna_hi"],
            "metal": cat["metal"],
            "finger": cat["finger"],
            "wearing_day": cat["day"],
            "mantra": cat["mantra"],
            "shastric_logic_hi": (
                f"{SIGNS_HI[la]} लग्न में {p} त्रिकोण भाव ({hs_owned}) का स्वामी होकर परम योगकारक/शुभ स्तंभ है और वर्तमान में भाव {h_p} ({dig_p}) में स्थित है। "
                f"{cat['ratna_hi']} धारण करने से {p} की रश्मियाँ बढ़कर आत्मबल, स्वास्थ्य, भाग्य और करियर को प्रत्यक्ष बल देंगी{caution_note}।"
            ),
        })

    forbidden = []
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]:
        if p in seen:
            continue
        cat = RATNA_CATALOG[p]
        hs_owned = lord_houses.get(p, [])
        h_p = H(p)
        if p in ("Rahu", "Ketu") or any(x in (6, 8, 12) for x in hs_owned) or p in func_nature["functional_malefics_papa"]:
            forbidden.append({
                "planet": p,
                "ratna": cat["ratna_hi"],
                "houses_owned": hs_owned,
                "placed_in_house": h_p,
                "why_avoid_logic_hi": (
                    f"{SIGNS_HI[la]} लग्न के लिए {p} दुःस्थान/अकारक भाव ({hs_owned if hs_owned else 'छाया ग्रह'}) से संबंधित होकर भाव {h_p} में स्थित है। "
                    f"{cat['ratna_hi']} पहनने से भाव {hs_owned or [h_p]} (रोग, ऋण, अष्टम बाधा या व्यय/तनाव) की ऊर्जा अनावश्यक रूप से भड़क सकती है; अतः इसके लिए रत्न के बजाय सात्विक मंत्र/दान ही करें।"
                ),
            })

    return {
        "principle_hi": "वैदिक रत्न-विज्ञान सिद्धांत: केवल त्रिकोण स्वामियों (लग्नेश 1L, पंचमेश 5L, भाग्येश 9L) के रत्न ही जीवन-बल और सौभाग्य बढ़ाते हैं; 6, 8, 12 के अकारक स्वामियों का रत्न कभी धारण न करें।",
        "recommended_gemstones": recommended,
        "forbidden_gemstones_with_logic": forbidden,
    }


def compute_life_diagnostics(P, asc, shadbala, sav, jaimini, func_nature, mangal_info, retro=None):
    \"\"\"Synthesize evidence-backed Career, Runa/Debt, Marriage (Known-vs-Stranger, D9+DK+UL), Ratna-Vigyan & Life-Trouble diagnostics.\"\"\"
    la = sign(asc)
    H = lambda k: (sign(P[k]) - la) % 12 + 1
    sav_h = sav["sarvashtakavarga_houses"]
    retro = retro or {}

    # 1. Career: Technical vs Managerial Aptitude (10th House, 10L, D10, AmK, SAV)
    l10 = SIGNLORD[(la + 9) % 12]
    amk = jaimini["chara_karakas"]["AmK"]["planet"]
    tech_planets = {"Mars", "Saturn", "Rahu", "Ketu", "Mercury"}
    mgr_planets = {"Sun", "Jupiter", "Venus", "Moon"}
    occ_10 = [k for k in P if H(k) == 10]
    tech_score = sum(1 for x in ([l10, amk] + occ_10) if x in tech_planets)
    mgr_score = sum(1 for x in ([l10, amk] + occ_10) if x in mgr_planets)

    career_orientation = (
        "Technical + Strategic Hybrid (तकनीकी विशेषज्ञता के साथ उच्च प्रबंधकीय नेतृत्व)"
        if (tech_score > 0 and mgr_score > 0)
        else "Hardcore Technical / Analytical / Systems Specialist (तकनीकी, इंजीनियरिंग व विश्लेषणात्मक क्षेत्र)"
        if tech_score > mgr_score
        else "Executive Management, Advisory & Administration (प्रबंधन, प्रशासन व परामर्श क्षेत्र)"
    )

    # 2. Financial & Debt / Runa Yoga Audit (2nd/11th vs 6th/12th SAV & Lords)
    l2 = SIGNLORD[(la + 1) % 12]
    l6 = SIGNLORD[(la + 5) % 12]
    l11 = SIGNLORD[(la + 10) % 12]
    l12 = SIGNLORD[(la + 11) % 12]
    sav_income = sav_h[2] + sav_h[11]
    sav_outflow = sav_h[6] + sav_h[12]
    runa_flags = []
    if H(l2) in (6, 8, 12) or H(l11) in (6, 8, 12):
        runa_flags.append(f"धनेश ({l2}, भाव {H(l2)}) अथवा लाभेश ({l11}, भाव {H(l11)}) का दुःस्थान (6/8/12) से संबंध")
    if sav_h[12] > sav_h[11]:
        runa_flags.append(f"व्यय भाव (12वें भाव में {sav_h[12]} बिंदु) का लाभ भाव (11वें भाव में {sav_h[11]} बिंदु) से अधिक होना")
    if any(H(k) == 6 for k in ("Mars", "Saturn", "Rahu")):
        occ6 = [k for k in ("Mars", "Saturn", "Rahu") if H(k) == 6]
        runa_flags.append(f"छठे भाव (ऋण/प्रतिस्पर्धा) में {occ6} की उपस्थिति (शत्रु-हंता पर ऋण में सावधानी)")

    # 3. Marriage & Partner Profile (7th House, 7L, D9, DK, UL + Known vs Stranger logic)
    l7 = SIGNLORD[(la + 6) % 12]
    l5 = SIGNLORD[(la + 4) % 12]
    dk = jaimini["chara_karakas"]["DK"]["planet"]
    ul = jaimini["key_padas"]["UL_upapada_lagna"]
    h_l7 = H(l7)
    known_circle = h_l7 in (1, 2, 3, 4, 5, 11) or retro.get(l7, False) or sign(P[l7]) == sign(P[l5])
    known_vs_stranger_hi = (
        f"सप्तमेश {l7} भाव {h_l7} में स्थित होने से जीवनसाथी पूर्व-परिचित सर्कल (शिक्षा, कार्यक्षेत्र, मित्र-परिवार या जान-पहचान के माध्यम) से जुड़ने की प्रबल संभावना है।"
        if known_circle
        else f"सप्तमेश {l7} भाव {h_l7} में होने से जीवनसाथी दूरस्थ स्थान, भिन्न पृष्ठभूमि या पारिवारिक/नवीन माध्यम से जुड़ेगा।"
    )

    # 4. Ratna-Vigyan Gemstone Matrix & BPHS Shastric Upayas
    ratna_matrix = compute_ratna_vigyan_matrix(la, P, shadbala, func_nature)
    priority_planets = []
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        sb = shadbala[p]
        if dignity(p, sign(P[p]), deg=P[p] % 30.0, P=P) == "debilitated" or not sb["meets_bphs_threshold"] or not sb["ishta_dominant"]:
            priority_planets.append(p)
    if mangal_info["present"] and "Mars" not in priority_planets:
        priority_planets.insert(0, "Mars")
    if not priority_planets:
        priority_planets = [SIGNLORD[la], SIGNLORD[(la + 8) % 12]]

    recommended_upayas = {p: BPHS_SHASTRIC_UPAYAS[p] for p in priority_planets[:4]}

    return {
        "career_and_vocation": {
            "tenth_lord": l10,
            "tenth_lord_house": H(l10),
            "tenth_lord_d10_sign": SIGNS[d10(P[l10])],
            "amatyakaraka_amk": amk,
            "tenth_house_sav_bindus": sav_h[10],
            "aptitude_classification": career_orientation,
        },
        "wealth_and_runa_debt_audit": {
            "second_house_sav": sav_h[2],
            "sixth_house_sav": sav_h[6],
            "eleventh_house_sav": sav_h[11],
            "twelfth_house_sav": sav_h[12],
            "income_vs_outflow_sav_ratio": f"{sav_income} (2H+11H) vs {sav_outflow} (6H+12H)",
            "runa_caution_triggers": runa_flags,
            "financial_guidance_hi": (
                "अष्टकवर्ग में लाभ व संचय बलवान है; अनुशासित निवेश से स्थायी संपत्ति बनेगी।"
                if sav_income >= sav_outflow and not runa_flags
                else "ऋण/व्यय प्रबंधन में विशेष अनुशासन रखें: बिना लिखित अनुबंध के उधार न दें और उच्च ब्याज वाले ऋण (Unsecured Debt) से बचें।"
            ),
        },
        "marriage_and_partnership": {
            "seventh_lord": l7,
            "seventh_lord_house": h_l7,
            "seventh_lord_d9_sign": SIGNS[d9(P[l7])],
            "darakaraka_dk": dk,
            "darakaraka_d9_sign": SIGNS[d9(P[dk])],
            "upapada_lagna_ul_sign": ul["sign"],
            "upapada_lord": ul["lord_of_arudha"],
            "known_vs_stranger_assessment_hi": known_vs_stranger_hi,
            "mangal_dosha_summary": mangal_info["status_hi"],
        },
        "ratna_vigyan_gemstone_matrix": ratna_matrix,
        "bphs_shastric_upayas": {
            "basis": "Brihat Parashara Hora Shastra (BPHS Ch. 84–97) — Sattvika Mantra, Dana/Seva, Aushadhi & Behavioral Karma",
            "priority_planets": list(recommended_upayas.keys()),
            "remedies": recommended_upayas,
        },
    }


KAAL_SARP_TYPES = {
    1:  ("Ananta", "अनंत कालसर्प योग", "लग्न-सप्तम अक्ष — व्यक्तित्व संघर्ष व जीवनसाथी/साझेदारी में उतार-चढ़ाव"),
    2:  ("Kulik", "कुलिक कालसर्प योग", "द्वितीय-अष्टम अक्ष — वाणी, पारिवारिक धन व संचित संपत्ति में उतार-चढ़ाव"),
    3:  ("Vasuki", "वासुकि कालसर्प योग", "तृतीय-नवम अक्ष — पराक्रम, भाई-बंधु व भाग्य में विलंब के बाद सफलता"),
    4:  ("Shankhpal", "शंखपाल कालसर्प योग", "चतुर्थ-दशम अक्ष — गृह-सुख, माता व करियर में बड़े परिवर्तन"),
    5:  ("Padma", "पद्म कालसर्प योग", "पंचम-एकादश अक्ष — शिक्षा, संतान, निवेश व मित्र-मंडली में परीक्षा"),
    6:  ("Mahapadma", "महापद्म कालसर्प योग", "षष्ठ-द्वादश अक्ष — शत्रु/प्रतिस्पर्धा, स्वास्थ्य व व्यय में सतर्कता"),
    7:  ("Takshak", "तक्षक कालसर्प योग", "सप्तम-लग्न अक्ष — दांपत्य/व्यापारिक साझेदारी व आत्म-अन्वेषण में तनाव-संतुलन"),
    8:  ("Karkotak", "कर्कोटक कालसर्प योग", "अष्टम-द्वितीय अक्ष — आकस्मिक परिवर्तन, शोध व पैतृक संपत्ति में उतार-चढ़ाव"),
    9:  ("Shankhachood", "शंखचूड़ कालसर्प योग", "नवम-तृतीय अक्ष — भाग्य, पिता व उच्च मार्गदर्शन में संघर्ष के बाद उत्थान"),
    10: ("Ghatak", "घातक कालसर्प योग", "दशम-चतुर्थ अक्ष — कार्यक्षेत्र, पद-प्रतिष्ठा व घरेलू संतुलन में उच्च महत्वाकांक्षा"),
    11: ("Vishdhar", "विषधर कालसर्प योग", "एकादश-पंचम अक्ष — आय, यात्रा व बड़े लक्ष्यों में अस्थिरता के बाद लाभ"),
    12: ("Sheshnag", "शेषनाग कालसर्प योग", "द्वादश-षष्ठ अक्ष — विदेशी संबंध, व्यय व गुप्त शत्रुओं से विजय"),
}


def compute_kaal_sarp_dosha(P, asc, planets=None):
    \"\"\"
    Exact 360-degree sidereal Kaal Sarp / Kaal Amrit Yoga & Bhanga (cancellation) engine.
    - Checks exact longitudes of all 7 Grahas (Sun..Saturn) against the Rahu-Ketu axis.
    - Distinguishes:
      * Purna Kaal Sarp (all 7 in Ketu->Rahu arc, moving toward Rahu's mouth)
      * Purna Kaal Amrit (all 7 in Rahu->Ketu arc, moving toward Ketu's tail)
      * Anshik (Partial) Kaal Sarp / Kaal Amrit (6 of 7 hemmed, 1 planet outside -> Bhanga)
      * Absent (5-2 or 4-3 split)
    - Identifies classical Bhanga / mitigation factors (breaking planet, Lagna outside, Guru in Kendra, Vargottama/Exalted).
    \"\"\"
    la = int(asc // 30)
    rahu_lon = P["Rahu"] % 360.0
    ketu_lon = P["Ketu"] % 360.0
    rahu_house = ((int(rahu_lon // 30) - la) % 12) + 1
    ketu_house = ((int(ketu_lon // 30) - la) % 12) + 1

    seven = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    arc_rahu_to_ketu = []  # 0 < (lon - rahu) % 360 < 180 -> moving toward Ketu (Kaal Amrit side)
    arc_ketu_to_rahu = []  # 180 < (lon - rahu) % 360 < 360 -> moving toward Rahu (Kaal Sarp side)
    exact_node_conj = []

    for p_name in seven:
        lon = P[p_name] % 360.0
        dist_r = (lon - rahu_lon) % 360.0
        dist_k = (lon - ketu_lon) % 360.0
        if min(dist_r, 360.0 - dist_r) <= 3.0:
            exact_node_conj.append(f"{p_name} conjunct Rahu ({min(dist_r, 360.0 - dist_r):.1f}°)")
        elif min(dist_k, 360.0 - dist_k) <= 3.0:
            exact_node_conj.append(f"{p_name} conjunct Ketu ({min(dist_k, 360.0 - dist_k):.1f}°)")
        if dist_r < 180.0:
            arc_rahu_to_ketu.append(p_name)
        else:
            arc_ketu_to_rahu.append(p_name)

    asc_dist_r = (asc % 360.0 - rahu_lon) % 360.0
    asc_in_ketu_to_rahu = (asc_dist_r >= 180.0)

    n_ks = len(arc_ketu_to_rahu)
    n_ka = len(arc_rahu_to_ketu)
    ks_en, ks_hi, ks_theme_hi = KAAL_SARP_TYPES[rahu_house]

    # Determine status
    if n_ks == 7:
        present = True
        severity = "Purna (Full)"
        variant = f"Purna {ks_en} Kaal Sarp Yoga"
        variant_hi = f"पूर्ण {ks_hi}"
        breaking_planets = []
        hemmed_arc = "Ketu -> Rahu"
        lagna_breaks = not asc_in_ketu_to_rahu
    elif n_ka == 7:
        present = True
        severity = "Purna (Full — Kaal Amrit)"
        variant = f"Purna {ks_en} Kaal Amrit Yoga"
        variant_hi = f"पूर्ण {ks_en} काल-अमृत योग (आध्यात्मिक व रूपांतरणकारी)"
        breaking_planets = []
        hemmed_arc = "Rahu -> Ketu"
        lagna_breaks = asc_in_ketu_to_rahu
    elif n_ks == 6:
        present = False  # Strictly broken in classical degree check, flagged as Anshik
        severity = "Anshik (Partial — Bhanga by 1 Planet Outside)"
        variant = f"Anshik {ks_en} Kaal Sarp Yoga (Broken by {arc_rahu_to_ketu[0]})"
        variant_hi = f"आंशिक {ks_hi} ({arc_rahu_to_ketu[0]} द्वारा कालसर्प भंग)"
        breaking_planets = list(arc_rahu_to_ketu)
        hemmed_arc = "Ketu -> Rahu (6/7 planets)"
        lagna_breaks = not asc_in_ketu_to_rahu
    elif n_ka == 6:
        present = False
        severity = "Anshik (Partial Kaal Amrit — Bhanga by 1 Planet Outside)"
        variant = f"Anshik {ks_en} Kaal Amrit Yoga (Broken by {arc_ketu_to_rahu[0]})"
        variant_hi = f"आंशिक {ks_en} काल-अमृत योग ({arc_ketu_to_rahu[0]} द्वारा भंग)"
        breaking_planets = list(arc_ketu_to_rahu)
        hemmed_arc = "Rahu -> Ketu (6/7 planets)"
        lagna_breaks = asc_in_ketu_to_rahu
    else:
        present = False
        severity = "None (Absent)"
        variant = "No Kaal Sarp / Kaal Amrit Dosha"
        variant_hi = "कालसर्प दोष अनुपस्थित (पूर्णतः मुक्त)"
        breaking_planets = arc_rahu_to_ketu if n_ks >= n_ka else arc_ketu_to_rahu
        hemmed_arc = f"Balanced split ({n_ks} Ketu->Rahu vs {n_ka} Rahu->Ketu)"
        lagna_breaks = False

    # Classical Bhanga / Mitigation factors
    mitigations = []
    if breaking_planets and (n_ks == 6 or n_ka == 6):
        bp = breaking_planets[0]
        bp_lon = P[bp] % 360.0
        sep_r = min((bp_lon - rahu_lon) % 360.0, (rahu_lon - bp_lon) % 360.0)
        sep_k = min((bp_lon - ketu_lon) % 360.0, (ketu_lon - bp_lon) % 360.0)
        mitigations.append(f"{bp} sits clearly outside the Rahu-Ketu axis (min {min(sep_r, sep_k):.1f}° outside) — breaks full Kaal Sarp (कालसर्प भंग)")
    if lagna_breaks and (n_ks >= 6 or n_ka >= 6):
        mitigations.append("Ascendant (Lagna) lies outside the hemmed arc — mitigates personal restriction")
    jup_h = ((int(P["Jupiter"] // 30) - la) % 12) + 1
    moon_s = int(P["Moon"] // 30)
    jup_s = int(P["Jupiter"] // 30)
    if jup_h in (1, 4, 7, 10) or ((jup_s - moon_s) % 12) in (0, 3, 6, 9):
        mitigations.append("Jupiter in Kendra from Lagna/Moon (Gaja Kesari / Guru protection) strongly neutralizes Rahu-Ketu turbulence")
    # Benefics in Lagna/7th or conjoined with Rahu/Ketu soften/break Kaal Sarp prematurely
    ben_kendra17 = [
        b for b in ("Jupiter", "Venus", "Mercury")
        if ((int(P[b] // 30) - la) % 12 + 1) in (1, 7)
    ]
    if ben_kendra17 and (n_ks >= 6 or n_ka >= 6):
        mitigations.append(f"Natural benefics in 1st/7th ({', '.join(ben_kendra17)}) soften/break nodal hemming")
    if planets:
        varg_list = [k for k, v in planets.items() if v.get("vargottama")]
        if len(varg_list) >= 2:
            mitigations.append(f"Multiple Vargottama planets ({', '.join(varg_list)}) provide deep structural stability")
    if exact_node_conj:
        mitigations.append("Close nodal conjunction noted: " + "; ".join(exact_node_conj))

    golardha_dir = (
        "Udita Golardha (उदित गोलार्ध — planets moving toward Rahu)"
        if n_ks >= 6 else
        "Anudita Golardha (अनुदित गोलार्ध — planets moving toward Ketu / Kaal Amrit side)"
        if n_ka >= 6 else
        "Balanced (उभय गोलार्ध — no nodal hemming)"
    )

    if n_ks == 7 or n_ka == 7:
        summary_hi = (
            f"{variant_hi} (राहु भाव {rahu_house}, केतु भाव {ketu_house}): सभी 7 ग्रह राहु-केतु अक्ष के एक ही ओर स्थित हैं। "
            f"{ks_theme_hi}। ध्यान दें: बृहत् पाराशर होरा शास्त्र (BPHS) में इसे शाप नहीं माना गया है; यह तीव्र कर्म-केंद्रण व अचानक उत्थान का योग है। "
            f"सरल सात्त्विक उपाय: सोमवार को शिव अभिषेक / 'ॐ नमः शिवाय' जप व शनिवार को हनुमान चालीसा।"
        )
    elif n_ks == 6 or n_ka == 6:
        summary_hi = (
            f"{variant_hi} (राहु भाव {rahu_house}, केतु भाव {ketu_house}): 6 ग्रह एक ओर हैं परंतु {breaking_planets[0]} राहु-केतु अक्ष के बाहर स्थित होकर "
            f"पूर्ण कालसर्प दोष को भंग करता है। {ks_theme_hi}। भयभीत होने की कोई आवश्यकता नहीं; केवल सात्त्विक शिव-उपासना पर्याप्त है।"
        )
    else:
        summary_hi = (
            f"कालसर्प दोष नहीं है: ग्रह राहु-केतु अक्ष के दोनों ओर संतुलित रूप से वितरित हैं "
            f"(केतु→राहु: {n_ks} ग्रह, राहु→केतु: {n_ka} ग्रह)।"
        )

    return {
        "present_purna": present,
        "present_anshik": (n_ks == 6 or n_ka == 6),
        "severity": severity,
        "variant": variant,
        "variant_hi": variant_hi,
        "golardha_direction": golardha_dir,
        "rahu_house": rahu_house,
        "ketu_house": ketu_house,
        "planets_ketu_to_rahu_arc": arc_ketu_to_rahu,
        "planets_rahu_to_ketu_arc": arc_rahu_to_ketu,
        "breaking_planets_outside": breaking_planets,
        "hemmed_arc": hemmed_arc,
        "bhanga_and_mitigations": mitigations,
        "classical_note": "Brihat Parashara Hora Shastra (BPHS) does not classify Kaal Sarp as a curse; modern Jyotish evaluates it for nodal axis intensity and karmic focus.",
        "status_hi": summary_hi,
    }


GANDMOOL_PADA_TABLE = {
    0: {  # Ashwini
        "name_hi": "अश्विनी (केतु नक्षत्र)",
        "padas": {
            1: ("Moderate (पिता के लिए सावधानी)", "प्रथम चरण: पिता के स्वास्थ्य व कार्य में कुछ आरंभिक अड़चन; 27वें दिन मूल शांति शुभ।"),
            2: ("Auspicious (शुभ — सुख व समृद्धि)", "द्वितीय चरण: अत्यंत शुभ — भौतिक सुख, बुद्धि और पारिवारिक समृद्धि।"),
            3: ("Auspicious (शुभ — उच्च पद व सम्मान)", "तृतीय चरण: शुभ — शिक्षा, प्रशासन और समाज में सम्मान।"),
            4: ("Auspicious (शुभ — राजकीय व करियर लाभ)", "चतुर्थ चरण: शुभ — करियर उन्नति और दीर्घायु।"),
        },
    },
    8: {  # Ashlesha
        "name_hi": "आश्लेषा (बुध नक्षत्र)",
        "padas": {
            1: ("Auspicious (शुभ — कम दोष)", "प्रथम चरण: सामान्य शुभ — विशेष अनिष्ट नहीं, केवल हल्की शांति पर्याप्त।"),
            2: ("Moderate (धन-संचय में सावधानी)", "द्वितीय चरण: मध्यम — वित्तीय अनुशासन व व्यय नियंत्रण आवश्यक।"),
            3: ("High (माता के स्वास्थ्य हेतु शांति)", "तृतीय चरण: माता के स्वास्थ्य व सुख हेतु गंडमूल शांति अनुशंसित।"),
            4: ("High (पिता के स्वास्थ्य हेतु शांति — गंडांत)", "चतुर्थ चरण (गंडांत): पिता के लिए सावधानी; 27वें दिन मूल शांति अवश्य करें।"),
        },
    },
    9: {  # Magha
        "name_hi": "मघा (केतु नक्षत्र)",
        "padas": {
            1: ("High (माता हेतु सावधानी — गंडांत)", "प्रथम चरण (गंडांत): माता के स्वास्थ्य व मानसिक सुख हेतु मूल शांति शुभ।"),
            2: ("Moderate (पिता हेतु सावधानी)", "द्वितीय चरण: पिता के कार्य व स्वास्थ्य हेतु सामान्य शांति।"),
            3: ("Auspicious (अति शुभ — सुख व ऐश्वर्य)", "तृतीय चरण: शुभ — पारिवारिक सुख, नेतृत्व और समृद्धि।"),
            4: ("Auspicious (शुभ — विद्या व धन)", "चतुर्थ चरण: शुभ — उच्च शिक्षा, सम्मान और धन लाभ।"),
        },
    },
    17: {  # Jyeshtha
        "name_hi": "ज्येष्ठा (बुध नक्षत्र)",
        "padas": {
            1: ("Moderate (बड़े भाई हेतु सावधानी)", "प्रथम चरण: बड़े भाई-बहन के स्वास्थ्य/संबंध हेतु मूल शांति।"),
            2: ("Moderate (छोटे भाई हेतु सावधानी)", "द्वितीय चरण: छोटे भाई-बहन के लिए सामान्य सावधानी।"),
            3: ("High (माता हेतु सावधानी)", "तृतीय चरण: माता के स्वास्थ्य व सुख हेतु शांति अनुशंसित।"),
            4: ("High (स्वयं व पिता हेतु सावधानी — गंडांत)", "चतुर्थ चरण (अभुक्त गंडांत): स्वयं व पिता के स्वास्थ्य हेतु मूल शांति विशेष रूप से करें।"),
        },
    },
    18: {  # Mula
        "name_hi": "मूल (केतु नक्षत्र)",
        "padas": {
            1: ("High (पिता हेतु सावधानी — अभुक्त मूल)", "प्रथम चरण (अभुक्त मूल): पिता के स्वास्थ्य व कार्य में बाधा निवारण हेतु मूल शांति अनिवार्य।"),
            2: ("High (माता हेतु सावधानी)", "द्वितीय चरण: माता के स्वास्थ्य व सुख हेतु गंडमूल शांति करें।"),
            3: ("Moderate (धन-संपत्ति हेतु सावधानी)", "तृतीय चरण: पारिवारिक संपत्ति व धन-प्रबंधन में सतर्कता; शांति लाभकारी।"),
            4: ("Auspicious (शुभ — विशेष दोष नहीं)", "चतुर्थ चरण: अपेक्षाकृत शुभ — सामान्य शांति से पूर्ण सकारात्मक फल।"),
        },
    },
    26: {  # Revati
        "name_hi": "रेवती (बुध नक्षत्र)",
        "padas": {
            1: ("Auspicious (अति शुभ — राजसम्मान)", "प्रथम चरण: अत्यंत शुभ — नेतृत्व, सम्मान और बौद्धिक समृद्धि।"),
            2: ("Auspicious (शुभ — पद व प्रतिष्ठा)", "द्वितीय चरण: शुभ — प्रशासनिक/व्यावसायिक उन्नति।"),
            3: ("Auspicious (शुभ — धन व वैभव)", "तृतीय चरण: शुभ — स्थायी धन, कला व सुख।"),
            4: ("High (स्वयं हेतु सावधानी — गंडांत)", "चतुर्थ चरण (गंडांत): स्वयं के स्वास्थ्य व आरंभिक संघर्ष हेतु गंडमूल शांति करें।"),
        },
    },
}


def compute_natal_doshas(P, asc, planets=None, shadbala=None):
    \"\"\"
    Comprehensive Classical Indian Natal Dosha Suite (with exact degree orbs & Bhanga/Cancellation logic):
      1. Pitra Dosha (पितृ दोष)
      2. Gandmool Dosha (गंडमूल दोष — exact Pada 1..4 classical table)
      3. Kemadruma Dosha & Bhanga (केमद्रुम दोष एवं भंग)
      4. Guru Chandal Dosha (गुरु चांडाल योग/दोष)
      5. Surya & Chandra Grahan Dosha (सूर्य/चंद्र ग्रहण दोष)
      6. Shrapit Dosha (श्रापित दोष — शनि-राहु)
      7. Vish Yoga & Punarphoo Dosha (विष योग व पुनर्फू दोष — शनि-चंद्र)
      8. Angarak Yoga (अंगारक योग — मंगल-राहु/केतु)
      9. Shakata Dosha & Bhanga (शकट दोष एवं भंग)
    \"\"\"
    la = sign(asc)
    pos = {k: sign(v) for k, v in P.items()}
    H = lambda k: (pos[k] - la) % 12 + 1

    def sep_deg(p1, p2):
        d = abs((P[p1] - P[p2]) % 360.0)
        return min(d, 360.0 - d)

    def jup_aspects_sign(s_idx):
        return pos["Jupiter"] == s_idx or ((s_idx - pos["Jupiter"]) % 12 + 1) in (5, 7, 9)

    def sat_aspects_sign(s_idx):
        return pos["Saturn"] == s_idx or ((s_idx - pos["Saturn"]) % 12 + 1) in (3, 7, 10)

    # 1. PITRA DOSHA (पितृ दोष)
    pitra_triggers = []
    pitra_mitigations = []
    l9 = SIGNLORD[(la + 8) % 12]
    l1 = SIGNLORD[la]
    if pos["Sun"] in (pos["Rahu"], pos["Ketu"]):
        node = "Rahu" if pos["Sun"] == pos["Rahu"] else "Ketu"
        pitra_triggers.append(f"Sun (Pitra Karaka) conjunct {node} in house {H('Sun')} ({sep_deg('Sun', node):.1f}°)")
    if pos["Sun"] == pos["Saturn"]:
        pitra_triggers.append(f"Sun conjunct Saturn in house {H('Sun')} ({sep_deg('Sun', 'Saturn'):.1f}°)")
    if pos["Moon"] in (pos["Rahu"], pos["Ketu"]):
        node = "Rahu" if pos["Moon"] == pos["Rahu"] else "Ketu"
        pitra_triggers.append(f"Moon conjunct {node} in house {H('Moon')} ({sep_deg('Moon', node):.1f}°)")
    for mal in ("Rahu", "Ketu", "Saturn"):
        if H(mal) == 9:
            pitra_triggers.append(f"{mal} placed in 9th house (Dharma/Pitra Bhava)")
            if mal == "Saturn":
                s_dig = dignity("Saturn", pos["Saturn"], deg=P["Saturn"] % 30.0)
                if s_dig in ("exalted", "own sign", "moolatrikona") or l1 == "Saturn" or la in (1, 6):
                    pitra_mitigations.append(f"Saturn in 9th is dignified/benefic ({s_dig or 'Lagnesh/Yogakaraka'}) — greatly softens Pitra strain")
    if l9 not in ("Rahu", "Ketu"):
        if pos[l9] in (pos["Rahu"], pos["Ketu"]):
            node = "Rahu" if pos[l9] == pos["Rahu"] else "Ketu"
            pitra_triggers.append(f"9th lord {l9} conjunct {node} in house {H(l9)}")
        elif H(l9) in (6, 8, 12) and (pos[l9] == pos["Saturn"] or sat_aspects_sign(pos[l9])):
            pitra_triggers.append(f"9th lord {l9} in Dusthana house {H(l9)} under Saturn influence")

    if jup_aspects_sign(pos["Sun"]) or jup_aspects_sign((la + 8) % 12):
        pitra_mitigations.append("Jupiter's benefic aspect on Sun or 9th house softens ancestral karmic debt")
    if dignity("Sun", pos["Sun"], deg=P["Sun"] % 30.0) in ("exalted", "own sign", "moolatrikona") or d9(P["Sun"]) == EXA["Sun"]:
        pitra_mitigations.append("Sun strong in D1/D9 provides ancestral blessings")

    pitra_present = len(pitra_triggers) > 0
    pitra_sev = (
        "Strong (प्रबल)" if len(pitra_triggers) >= 2 and not pitra_mitigations
        else "Moderate (मध्यम)" if len(pitra_triggers) >= 2 or (len(pitra_triggers) == 1 and "Sun" in pitra_triggers[0] and not pitra_mitigations)
        else "Mild (आंशिक)" if pitra_present else "None (अनुपस्थित)"
    )
    pitra = {
        "present": pitra_present,
        "severity": pitra_sev,
        "triggers": pitra_triggers,
        "mitigations": pitra_mitigations,
        "remedy_hi": "अमावस्या पर पितृ-तर्पण/ब्राह्मण व जरूरतमंद भोजन, प्रतिदिन सूर्य को अर्घ्य एवं पीपल को जल चढ़ाएँ।" if pitra_present else "कोई विशेष पितृ दोष नहीं है।",
        "status_hi": (
            f"पितृ दोष ({pitra_sev}): {'; '.join(pitra_triggers)}।"
            + (f" शुभ शमन: {'; '.join(pitra_mitigations)}।" if pitra_mitigations else "")
            if pitra_present else "पितृ दोष अनुपस्थित — सूर्य व नवम भाव राहु-केतु/शनि के प्रत्यक्ष पितृ-अभिशाप से मुक्त हैं।"
        ),
    }

    # 2. GANDMOOL DOSHA (गंडमूल दोष)
    m_nak = nak(P["Moon"])
    m_pada = pada(P["Moon"])
    m_sg = check_sandhi_and_gandanta(P["Moon"])
    if m_nak in GANDMOOL_PADA_TABLE:
        gm_meta = GANDMOOL_PADA_TABLE[m_nak]
        p_sev, p_hi = gm_meta["padas"][m_pada]
        gm_needs_shanti = not p_sev.startswith("Auspicious")
        gandmool = {
            "present": True,
            "nakshatra": f"{NAK[m_nak]} ({NAK_HI[m_nak]})",
            "pada": m_pada,
            "is_abhukta_gandanta": bool(m_sg.get("gandanta")),
            "severity": p_sev,
            "shanti_recommended": gm_needs_shanti,
            "remedy_hi": "जन्म के 27वें दिन (या किसी भी शुभ दिन जब वही नक्षत्र आए) वैदिक गंडमूल नक्षत्र शांति व 27 कुओं के जल से अभिषेक कराएँ।" if gm_needs_shanti else "यह चरण शुभ श्रेणी में है; सामान्य गणेश/शिव पूजन पर्याप्त है।",
            "status_hi": f"गंडमूल नक्षत्र ({gm_meta['name_hi']}, चरण {m_pada}): {p_hi}",
        }
    else:
        gandmool = {
            "present": False,
            "nakshatra": f"{NAK[m_nak]} ({NAK_HI[m_nak]})",
            "pada": m_pada,
            "is_abhukta_gandanta": False,
            "severity": "None (अनुपस्थित)",
            "shanti_recommended": False,
            "remedy_hi": "गंडमूल शांति की आवश्यकता नहीं।",
            "status_hi": f"गंडमूल दोष अनुपस्थित — जन्म चंद्र {NAK_HI[m_nak]} (चरण {m_pada}) में गंडमूल-मुक्त है।",
        }

    # 3. KEMADRUMA DOSHA & BHANGA (केमद्रुम दोष एवं भंग)
    # Classical Phaladeepika / BPHS: Uses the 5 Tara Grahas (Mars, Mercury, Jupiter, Venus, Saturn)
    five_p = ("Mars", "Mercury", "Jupiter", "Venus", "Saturn")
    ms = pos["Moon"]
    in_2_from_m = [p for p in five_p if pos[p] == (ms + 1) % 12]
    in_12_from_m = [p for p in five_p if pos[p] == (ms - 1) % 12]
    conj_m = [p for p in five_p if pos[p] == ms]
    kema_raw = (not in_2_from_m and not in_12_from_m and not conj_m)
    kema_bhanga = []
    if kema_raw:
        kendra_lagna = [p for p in five_p if H(p) in (1, 4, 7, 10)]
        kendra_moon = [p for p in five_p if ((pos[p] - ms) % 12 + 1) in (1, 4, 7, 10)]
        moon_disp = SIGNLORD[ms]
        if kendra_lagna:
            kema_bhanga.append(f"Tara Grahas in Kendra from Lagna ({', '.join(kendra_lagna)}) cancel Kemadruma")
        if kendra_moon:
            kema_bhanga.append(f"Tara Grahas in Kendra from Moon ({', '.join(kendra_moon)}) cancel Kemadruma")
        if moon_disp != "Moon" and (H(moon_disp) in (1, 4, 7, 10) or ((pos[moon_disp] - ms) % 12 + 1) in (1, 4, 7, 10)):
            kema_bhanga.append(f"Moon's dispositor {moon_disp} in Kendra cancels Kemadruma")
        if jup_aspects_sign(ms):
            kema_bhanga.append("Jupiter aspects Moon — classical Kemadruma Bhanga")
        m_dig = dignity("Moon", ms, deg=P["Moon"] % 30.0)
        if m_dig in ("exalted", "moolatrikona", "own sign") or ms == d9(P["Moon"]):
            kema_bhanga.append(f"Moon is strong ({m_dig or 'Vargottama'})")
        # Bright Shukla Paksha Moon (distance 120..240 deg from Sun)
        t_deg = (P["Moon"] - P["Sun"]) % 360.0
        if 120.0 <= t_deg <= 240.0:
            kema_bhanga.append("Bright Purnima-zone Moon (पूर्णिमा-पक्ष का बली चंद्र)")
    kema_effective = kema_raw and len(kema_bhanga) == 0
    kemadruma = {
        "present_raw": kema_raw,
        "cancelled_bhanga": kema_raw and len(kema_bhanga) > 0,
        "present_effective": kema_effective,
        "bhanga_reasons": kema_bhanga,
        "remedy_hi": "सोमवार को शिवलिंग पर जल/दूध अर्पित करें, पूर्णिमा ध्यान करें व माता का आशीर्वाद लें।" if kema_raw else "कोई उपाय आवश्यक नहीं।",
        "status_hi": (
            "केमद्रुम दोष सक्रिय — चंद्र के द्वितीय व द्वादश भाव खाली हैं तथा केंद्र-भंग नहीं है; मानसिक एकाकीपन से बचने हेतु नियमित ध्यान व शिव-उपासना करें।"
            if kema_effective else
            f"केमद्रुम दोष भंग (Cancelled): यद्यपि चंद्र के दोनों ओर ग्रह नहीं हैं, परंतु {'; '.join(kema_bhanga)} के कारण यह दोष निष्प्रभावी होकर संघर्ष के बाद सफलता देता है।"
            if kema_raw else
            "केमद्रुम दोष अनुपस्थित — चंद्र को निकटवर्ती ग्रहों का पूर्ण सहारा प्राप्त है।"
        ),
    }

    # 4. GURU CHANDAL DOSHA (गुरु चांडाल योग/दोष)
    gc_node = "Rahu" if pos["Jupiter"] == pos["Rahu"] else ("Ketu" if pos["Jupiter"] == pos["Ketu"] else None)
    gc_orb = round(sep_deg("Jupiter", gc_node), 2) if gc_node else None
    gc_mit = []
    if gc_node:
        j_dig = dignity("Jupiter", pos["Jupiter"], deg=P["Jupiter"] % 30.0)
        if j_dig in ("exalted", "own sign", "moolatrikona"):
            gc_mit.append(f"Jupiter in {j_dig} dominates over {gc_node}")
        if gc_orb > 15.0:
            gc_mit.append(f"Wide degree separation ({gc_orb}°) weakens affliction")
        if shadbala and shadbala.get("Jupiter", {}).get("shadbala_ratio", 0) >= 1.1:
            gc_mit.append("High Jupiter Shadbala protects wisdom and ethics")
    gc_sev = (
        "None (अनुपस्थित)" if not gc_node
        else "Mild / Mitigated (सौम्य/नियंत्रित)" if (gc_mit or gc_orb > 12.0)
        else "Strong (प्रबल)" if gc_orb <= 8.0 else "Moderate (मध्यम)"
    )
    guru_chandal = {
        "present": gc_node is not None,
        "node": gc_node,
        "house": H("Jupiter") if gc_node else None,
        "orb_deg": gc_orb,
        "severity": gc_sev,
        "mitigations": gc_mit,
        "remedy_hi": "गुरुवार को विष्णु सहस्रनाम या 'ॐ बृं बृहस्पतये नमः' जप, केसर तिलक व गुरुजनों का सम्मान करें।" if gc_node else "उपाय आवश्यक नहीं।",
        "status_hi": (
            f"गुरु चांडाल योग ({gc_sev}): भाव {H('Jupiter')} में गुरु-{gc_node} युति ({gc_orb}° अंतर)। "
            f"सकारात्मक रूप में यह लीक से हटकर सोच, शोध व आधुनिक तकनीक में सफलता देता है; नैतिक निर्णय व गुरु-मार्गदर्शन से इसका अशुभ पक्ष शांत रहता है।"
            if gc_node else "गुरु चांडाल दोष अनुपस्थित।"
        ),
    }

    # 5. SURYA & CHANDRA GRAHAN DOSHA (सूर्य व चंद्र ग्रहण दोष)
    def eval_grahan(lum, label_hi):
        nd = "Rahu" if pos[lum] == pos["Rahu"] else ("Ketu" if pos[lum] == pos["Ketu"] else None)
        if not nd:
            return {"present": False, "node": None, "orb_deg": None, "severity": "None (अनुपस्थित)", "mitigations": [], "status_hi": f"{label_hi} ग्रहण दोष अनुपस्थित।"}
        orb = round(sep_deg(lum, nd), 2)
        mits = []
        if jup_aspects_sign(pos[lum]):
            mits.append("Jupiter aspect protects the luminary")
        if dignity(lum, pos[lum], deg=P[lum] % 30.0) in ("exalted", "own sign", "moolatrikona") or pos[lum] == d9(P[lum]):
            mits.append(f"{lum} strong/Vargottama")
        if orb > 14.0:
            mits.append(f"Wide orb ({orb}°)")
        sev = "Strong (प्रबल)" if orb <= 8.0 and not mits else ("Moderate (मध्यम)" if orb <= 14.0 else "Mild (आंशिक)")
        return {
            "present": True,
            "node": nd,
            "house": H(lum),
            "orb_deg": orb,
            "severity": sev,
            "mitigations": mits,
            "remedy_hi": "आदित्य हृदय स्तोत्र व सूर्य अर्घ्य (सूर्य ग्रहण हेतु) / शिव अभिषेक व चंद्र मंत्र (चंद्र ग्रहण हेतु)।" ,
            "status_hi": f"{label_hi} ग्रहण दोष ({sev}): भाव {H(lum)} में {label_hi}-{nd} युति ({orb}° अंतर)।",
        }

    surya_grahan = eval_grahan("Sun", "सूर्य")
    chandra_grahan = eval_grahan("Moon", "चंद्र")

    # 6. SHRAPIT DOSHA (श्रापित दोष — शनि + राहु)
    shrapit_conj = (pos["Saturn"] == pos["Rahu"])
    shrapit_asp = (not shrapit_conj and sat_aspects_sign(pos["Rahu"]))
    shrapit_orb = round(sep_deg("Saturn", "Rahu"), 2) if shrapit_conj else None
    shrapit_mit = []
    if shrapit_conj or shrapit_asp:
        s_dig = dignity("Saturn", pos["Saturn"], deg=P["Saturn"] % 30.0)
        if s_dig in ("exalted", "own sign", "moolatrikona"):
            shrapit_mit.append(f"Saturn in {s_dig} turns karmic struggle into enduring mastery")
        if jup_aspects_sign(pos["Rahu"]):
            shrapit_mit.append("Jupiter's aspect on Rahu/Saturn softens karmic obstacles")
    shrapit_sev = (
        "Strong (प्रबल)" if shrapit_conj and shrapit_orb <= 10.0 and not shrapit_mit
        else "Moderate (मध्यम)" if shrapit_conj
        else "Mild — Aspect Only (आंशिक दृष्टि प्रभाव)" if shrapit_asp
        else "None (अनुपस्थित)"
    )
    shrapit = {
        "present": shrapit_conj,
        "aspect_only": shrapit_asp,
        "house": H("Saturn") if shrapit_conj else None,
        "orb_deg": shrapit_orb,
        "severity": shrapit_sev,
        "mitigations": shrapit_mit,
        "remedy_hi": "शनिवार को पीपल के नीचे तिल के तेल का दीपक, महामृत्युंजय मंत्र या हनुमान चालीसा पाठ एवं श्रमिकों की सेवा करें।" if (shrapit_conj or shrapit_asp) else "उपाय आवश्यक नहीं।",
        "status_hi": (
            f"श्रापित दोष ({shrapit_sev}): भाव {H('Saturn')} में शनि-राहु युति ({shrapit_orb}° अंतर) — निरंतर अनुशासन व सेवा से कर्मिक बाधा दूर होती है।"
            if shrapit_conj else
            f"आंशिक शनि-राहु दृष्टि प्रभाव (पूर्ण श्रापित दोष नहीं): शनि भाव {H('Saturn')} से राहु (भाव {H('Rahu')}) को देख रहे हैं।"
            if shrapit_asp else "श्रापित दोष अनुपस्थित।"
        ),
    }

    # 7. VISH YOGA (Saturn-Moon Conjunction/1-7) & PUNARPHOO DOSHA (KP Saturn-Moon link)
    sm_conj = (pos["Saturn"] == pos["Moon"])
    sm_opp = ((pos["Saturn"] - pos["Moon"]) % 12 == 6)
    sat_on_moon = sat_aspects_sign(pos["Moon"]) and not sm_conj and not sm_opp
    sm_orb = round(sep_deg("Saturn", "Moon"), 2) if sm_conj else None
    vish_present = sm_conj or sm_opp
    punarphoo_present = sm_conj or sm_opp or sat_on_moon
    vp_mit = []
    if punarphoo_present:
        if jup_aspects_sign(pos["Moon"]):
            vp_mit.append("Jupiter's aspect on Moon brings emotional resilience")
        if dignity("Moon", pos["Moon"], deg=P["Moon"] % 30.0) in ("exalted", "own sign") or pos["Moon"] == d9(P["Moon"]):
            vp_mit.append("Strong/Vargottama Moon stabilizes the mind")
    vp_sev = (
        "Strong (प्रबल)" if sm_conj and sm_orb <= 10.0 and not vp_mit
        else "Moderate (मध्यम)" if vish_present
        else "Mild — Punarphoo Aspect Only (आंशिक पुनर्फू दृष्टि; विष योग नहीं)" if sat_on_moon
        else "None (अनुपस्थित)"
    )
    vish_punarphoo = {
        "vish_yoga_present": vish_present,
        "punarphoo_present": punarphoo_present,
        "type": (
            "Saturn-Moon Conjunction (शनि-चंद्र युति)" if sm_conj
            else "Saturn-Moon Mutual 1-7 Aspect (समसप्तक दृष्टि)" if sm_opp
            else "Saturn 3rd/10th Aspect on Moon (शनि की चंद्र पर दृष्टि — केवल पुनर्फू)" if sat_on_moon
            else "None"
        ),
        "orb_deg": sm_orb,
        "severity": vp_sev,
        "mitigations": vp_mit,
        "remedy_hi": "सोमवार को शिवलिंग पर जल/दूध, नियमित प्राणायाम (अति-चिंतन से बचाव) व विवाह/बड़े निर्णयों में धैर्य रखें।" if punarphoo_present else "उपाय आवश्यक नहीं।",
        "status_hi": (
            f"विष योग व पुनर्फू दोष ({vp_sev}): शनि-चंद्र युति/समसप्तक संबंध के कारण भावनात्मक गंभीरता व अकारण चिंता से बचने हेतु शिव-उपासना व प्राणायाम लाभकारी है।"
            if vish_present else
            f"आंशिक पुनर्फू योग (विष योग नहीं): शनि की चंद्र पर 3री/10वीं दृष्टि से विवाह या बड़े निर्णयों में एक बार रुककर पुनः गति पकड़ने (Punarphoo) की प्रवृत्ति रहती है।"
            if sat_on_moon else "विष योग एवं पुनर्फू दोष अनुपस्थित।"
        ),
    }

    # 8. ANGARAK YOGA (अंगारक योग — मंगल + राहु/केतु)
    ang_node = "Rahu" if pos["Mars"] == pos["Rahu"] else ("Ketu" if pos["Mars"] == pos["Ketu"] else None)
    ang_orb = round(sep_deg("Mars", ang_node), 2) if ang_node else None
    ang_mit = []
    if ang_node:
        if jup_aspects_sign(pos["Mars"]):
            ang_mit.append("Jupiter aspect channels fiery energy constructively")
        if dignity("Mars", pos["Mars"], deg=P["Mars"] % 30.0) in ("exalted", "own sign", "moolatrikona"):
            ang_mit.append("Strong Mars gives high courage and technical/surgical mastery")
    ang_sev = (
        "None (अनुपस्थित)" if not ang_node
        else "Strong (प्रबल)" if ang_orb <= 8.0 and not ang_mit
        else "Moderate (मध्यम)" if ang_orb <= 15.0 else "Mild (आंशिक)"
    )
    angarak = {
        "present": ang_node is not None,
        "node": ang_node,
        "house": H("Mars") if ang_node else None,
        "orb_deg": ang_orb,
        "severity": ang_sev,
        "mitigations": ang_mit,
        "remedy_hi": "मंगलवार को हनुमान चालीसा/सुंदरकांड पाठ, क्रोध व वाहन गति पर नियंत्रण एवं नियमित व्यायाम करें।" if ang_node else "उपाय आवश्यक नहीं।",
        "status_hi": (
            f"अंगारक योग ({ang_sev}): भाव {H('Mars')} में मंगल-{ang_node} युति ({ang_orb}° अंतर) — प्रचंड ऊर्जा व साहस देता है, परंतु क्रोध व जल्दबाजी पर संयम आवश्यक है।"
            if ang_node else "अंगारक योग अनुपस्थित।"
        ),
    }

    # 9. SHAKATA DOSHA & BHANGA (शकट दोष एवं भंग)
    jup_from_moon = ((pos["Jupiter"] - pos["Moon"]) % 12) + 1
    shakata_raw = jup_from_moon in (6, 8, 12)
    shakata_bhanga = []
    if shakata_raw:
        if H("Jupiter") in (1, 4, 7, 10):
            shakata_bhanga.append(f"Jupiter in Kendra from Lagna (House {H('Jupiter')}) cancels Shakata")
        if dignity("Jupiter", pos["Jupiter"], deg=P["Jupiter"] % 30.0) in ("exalted", "own sign", "moolatrikona"):
            shakata_bhanga.append("Strong Jupiter (own/exalted) cancels Shakata")
        if dignity("Moon", pos["Moon"], deg=P["Moon"] % 30.0) in ("exalted", "own sign"):
            shakata_bhanga.append("Strong Moon softens Shakata fluctuations")
    shakata_eff = shakata_raw and len(shakata_bhanga) == 0
    shakata = {
        "present_raw": shakata_raw,
        "cancelled_bhanga": shakata_raw and len(shakata_bhanga) > 0,
        "present_effective": shakata_eff,
        "jupiter_house_from_moon": jup_from_moon,
        "bhanga_reasons": shakata_bhanga,
        "remedy_hi": "गुरुवार को पीले फल/चने की दाल का दान एवं वित्तीय बैकअप (Emergency Fund) बनाए रखें।" if shakata_raw else "उपाय आवश्यक नहीं।",
        "status_hi": (
            f"शकट दोष सक्रिय (गुरु चंद्र से भाव {jup_from_moon} में): जीवन व धन में चक्रीय उतार-चढ़ाव के बाद पुनः उत्थान होता है; स्थिर बचत योजना रखें।"
            if shakata_eff else
            f"शकट दोष भंग (Cancelled): गुरु चंद्र से भाव {jup_from_moon} में हैं, परंतु {'; '.join(shakata_bhanga)} के कारण यह दोष निष्प्रभावी है।"
            if shakata_raw else "शकट दोष अनुपस्थित।"
        ),
    }

    active_list = []
    if pitra["present"]:
        active_list.append(f"Pitra Dosha ({pitra['severity']})")
    if gandmool["present"] and gandmool["shanti_recommended"]:
        active_list.append(f"Gandmool Dosha ({gandmool['nakshatra']} P{gandmool['pada']})")
    if kemadruma["present_effective"]:
        active_list.append("Kemadruma Dosha (Active)")
    if guru_chandal["present"]:
        active_list.append(f"Guru Chandal ({guru_chandal['severity']})")
    if surya_grahan["present"]:
        active_list.append(f"Surya Grahan ({surya_grahan['severity']})")
    if chandra_grahan["present"]:
        active_list.append(f"Chandra Grahan ({chandra_grahan['severity']})")
    if shrapit["present"]:
        active_list.append(f"Shrapit Dosha ({shrapit['severity']})")
    if vish_punarphoo["vish_yoga_present"]:
        active_list.append(f"Vish Yoga & Punarphoo ({vish_punarphoo['severity']})")
    elif vish_punarphoo["punarphoo_present"]:
        active_list.append("Punarphoo Aspect (Mild — Not Vish Yoga)")
    if angarak["present"]:
        active_list.append(f"Angarak Yoga ({angarak['severity']})")
    if shakata["present_effective"]:
        active_list.append("Shakata Dosha (Active)")

    return {
        "active_doshas_summary": active_list,
        "total_active_count": len(active_list),
        "pitra_dosha": pitra,
        "gandmool_dosha": gandmool,
        "kemadruma_dosha": kemadruma,
        "guru_chandal_dosha": guru_chandal,
        "surya_grahan_dosha": surya_grahan,
        "chandra_grahan_dosha": chandra_grahan,
        "shrapit_dosha": shrapit,
        "vish_and_punarphoo_dosha": vish_punarphoo,
        "angarak_yoga": angarak,
        "shakata_dosha": shakata,
    }


def chart(p):
    dt, jd, P, retro, asc, speeds, lats = raw_chart(p)
    la = sign(asc)
    house = lambda l: (sign(l) - la) % 12 + 1
    sunrise_str = compute_local_sunrise(dt, p["lat"], p["lon"], p.get("tz", 5.5))
    sunset_str = compute_local_sunset(dt, p["lat"], p["lon"], p.get("tz", 5.5))
    panchanga = compute_panchanga(dt, P, sunrise_str)
    chalit = compute_sripati_chalit(jd, p["lat"], p["lon"], P, la)
    shadbala = compute_shadbala_and_avasthas(P, speeds, retro, asc, dt, sunrise_str, jd=jd, sunset_str=sunset_str)
    sav = compute_ashtakavarga(P, asc)
    jaimini = compute_jaimini_system(P, asc)
    func_nature = compute_functional_nature_and_badhaka(la, P)
    wars = detect_graha_yuddha(P, lats)

    planets = {}
    for k, v in P.items():
        s_idx = sign(v)
        d9_idx = d9(v)
        comb = check_combustion(k, v, P["Sun"], retro.get(k, False))
        sg = check_sandhi_and_gandanta(v)
        vargas = all_vargas(v)
        sb = shadbala.get(k, {})

        planets[k] = {
            "lon": round(v, 4),
            "sign": SIGNS[s_idx],
            "sign_hi": SIGNS_HI[s_idx],
            "deg": round(v % 30, 2),
            "speed_deg_per_day": round(speeds.get(k, 0.0), 4),
            "gati": classify_gati(k, speeds.get(k, 0.0)),
            "nakshatra": NAK[nak(v)],
            "nakshatra_hi": NAK_HI[nak(v)],
            "pada": pada(v),
            "nakshatra_lord": LORD[nak(v) % 9],
            "kp_sub_lord": kp_sub_lord(v),
            "house": house(v),
            "chalit_house": chalit["planets"][k]["chalit_house"],
            "chalit_shifted": chalit["planets"][k]["shifted"],
            "dignity": dignity(k, s_idx, deg=v % 30.0, P=P),
            "panchadha_maitri": panchadha_maitri(k, s_idx, P=P),
            "retrograde": retro.get(k, False),
            "combust": comb["combust"],
            "combustion_detail": comb,
            "vargottama": s_idx == d9_idx,
            "pushkara_navamsa": is_pushkara_navamsa(v),
            "pushkara_bhaga": is_pushkara_bhaga(v),
            "rashi_sandhi": sg["rashi_sandhi"],
            "gandanta": sg["gandanta"],
            "gandanta_detail": sg["gandanta_detail"],
            "d9_sign": SIGNS[d9_idx],
            "d9_dignity": dignity(k, d9_idx),
            "d10_sign": SIGNS[d10(v)],
            "vargas": vargas,
            "bav_bindus_in_natal_sign": sav["planet_natal_bav_scores"].get(k),
            "shadbala_rupas": sb.get("total_rupas"),
            "shadbala_ratio": sb.get("shadbala_ratio"),
            "ishta_phala": sb.get("ishta_phala_virupas"),
            "kashta_phala": sb.get("kashta_phala_virupas"),
            "avasthas": sb.get("avasthas"),
        }

    houses = {}
    for h in range(1, 13):
        s_idx = (la + h - 1) % 12
        L = SIGNLORD[s_idx]
        houses[h] = {
            "sign": SIGNS[s_idx],
            "sign_hi": SIGNS_HI[s_idx],
            "lord": L,
            "lord_in_house": house(P[L]),
            "occupants": [k for k, v in P.items() if house(v) == h],
            "chalit_occupants": [k for k, info in chalit["planets"].items() if info["chalit_house"] == h],
            "aspected_by": aspects_on(P, asc, h),
            "sav_bindus": sav["sarvashtakavarga_houses"][h],
        }

    mangal_info = mangal(P, asc)
    kaal_sarp_info = compute_kaal_sarp_dosha(P, asc, planets)
    natal_doshas_info = compute_natal_doshas(P, asc, planets, shadbala)
    diagnostics = compute_life_diagnostics(P, asc, shadbala, sav, jaimini, func_nature, mangal_info, retro=retro)
    asc_sg = check_sandhi_and_gandanta(asc)

    res = {
        "name": p.get("name"),
        "engine": "swisseph-moshier-astro-devaish-v3-shastric",
        "ayanamsa": "Lahiri (Chitrapaksha)",
        "house_system": "Whole-Sign (Rashi Tulya Bhava) + Sripati Bhava Chalit",
        "panchanga": panchanga,
        "ascendant": {
            "lon": round(asc, 4),
            "sign": SIGNS[la],
            "sign_hi": SIGNS_HI[la],
            "deg": round(asc % 30, 2),
            "nakshatra": NAK[nak(asc)],
            "nakshatra_hi": NAK_HI[nak(asc)],
            "pada": pada(asc),
            "nakshatra_lord": LORD[nak(asc) % 9],
            "kp_sub_lord": kp_sub_lord(asc),
            "vargottama": la == d9(asc),
            "rashi_sandhi": asc_sg["rashi_sandhi"],
            "gandanta": asc_sg["gandanta"],
            "d9_sign": SIGNS[d9(asc)],
            "d10_sign": SIGNS[d10(asc)],
            "vargas": all_vargas(asc),
        },
        "planets": planets,
        "houses": houses,
        "bhava_chalit": chalit,
        "shadbala_and_avasthas": shadbala,
        "functional_nature_and_badhaka": func_nature,
        "jaimini_system": jaimini,
        "ashtakavarga": sav,
        "graha_yuddha": wars,
        "yogas": yogas(P, asc),
        "mangal_dosha": mangal_info,
        "kaal_sarp_dosha": kaal_sarp_info,
        "natal_doshas": natal_doshas_info,
        "life_diagnostics_and_upayas": diagnostics,
        "dasha": dasha_tree(P["Moon"], dt),
        "yogini_dasha": compute_yogini_dasha(P["Moon"], dt),
        "confidence": {
            "birth_time_accuracy": p.get("birth_time_accuracy", "unknown"),
            "note": "Ascendant, D9 lagna, D10 and finer vargas (D16-D60) are birth-time sensitive.",
        },
    }
    mb = P["Moon"] % 30
    if mb < 2 or mb > 28:
        res["confidence"]["moon_near_sign_boundary"] = True
    return res


# ---------- Ashtakoota ----------
VAR = [3, 2, 1, 4, 3, 2, 1, 4, 3, 2, 1, 4]
YONI = [
    "Horse", "Elephant", "Sheep", "Serpent", "Serpent", "Dog", "Cat", "Sheep", "Cat",
    "Rat", "Rat", "Cow", "Buffalo", "Tiger", "Buffalo", "Tiger", "Deer", "Deer",
    "Dog", "Monkey", "Mongoose", "Monkey", "Lion", "Horse", "Lion", "Cow", "Elephant",
]
AN = [
    "Horse", "Elephant", "Sheep", "Serpent", "Dog", "Cat", "Rat",
    "Cow", "Buffalo", "Tiger", "Deer", "Monkey", "Mongoose", "Lion",
]
YM = [
    [4, 2, 2, 3, 2, 2, 2, 1, 0, 1, 3, 3, 2, 1],
    [2, 4, 3, 3, 2, 2, 2, 2, 3, 1, 2, 3, 2, 0],
    [2, 3, 4, 2, 1, 2, 1, 3, 3, 1, 2, 0, 3, 1],
    [3, 3, 2, 4, 2, 1, 1, 1, 1, 2, 2, 2, 0, 2],
    [2, 2, 1, 2, 4, 2, 1, 2, 2, 1, 0, 2, 1, 1],
    [2, 2, 2, 1, 2, 4, 0, 2, 2, 1, 3, 3, 2, 1],
    [2, 2, 1, 1, 1, 0, 4, 2, 2, 2, 2, 2, 1, 2],
    [1, 2, 3, 1, 2, 2, 2, 4, 3, 0, 3, 2, 2, 1],
    [0, 3, 3, 1, 2, 2, 2, 3, 4, 1, 2, 2, 2, 1],
    [1, 1, 1, 2, 1, 1, 2, 0, 1, 4, 1, 1, 2, 1],
    [3, 2, 2, 2, 0, 3, 2, 3, 2, 1, 4, 2, 2, 1],
    [3, 3, 0, 2, 2, 3, 2, 2, 2, 1, 2, 4, 3, 2],
    [2, 2, 3, 0, 1, 2, 1, 2, 2, 2, 2, 3, 4, 2],
    [1, 0, 1, 2, 1, 1, 2, 1, 1, 1, 1, 2, 2, 4],
]


def vashya(s, d):
    if s in (0, 1):
        return "Chatushpada"
    if s == 8:
        return "Manava" if d < 15 else "Chatushpada"
    if s == 9:
        return "Chatushpada" if d < 15 else "Jalachara"
    if s in (2, 5, 6, 10):
        return "Manava"
    if s in (3, 11):
        return "Jalachara"
    return "Vanachara" if s == 4 else "Keeta"


# Authentic 5x5 Muhurta Chintamani Vashya Koota matrix keyed (groom_vashya, bride_vashya)
# Note: Same Moon Rashi (gs == bs) always short-circuits to 2.0; Manava<->Jalachara is the sole 0.5 cell;
# Jalachara Groom + Vanachara Bride = 1.0, Vanachara Groom + Jalachara Bride = 0.0.
VASHYA_MATRIX = {
    "Chatushpada": {"Chatushpada": 2.0, "Manava": 1.0, "Jalachara": 1.0, "Vanachara": 0.0, "Keeta": 1.0},
    "Manava":      {"Chatushpada": 1.0, "Manava": 2.0, "Jalachara": 0.5, "Vanachara": 0.0, "Keeta": 1.0},
    "Jalachara":   {"Chatushpada": 1.0, "Manava": 0.5, "Jalachara": 2.0, "Vanachara": 1.0, "Keeta": 1.0},
    "Vanachara":   {"Chatushpada": 0.0, "Manava": 0.0, "Jalachara": 0.0, "Vanachara": 2.0, "Keeta": 0.0},
    "Keeta":       {"Chatushpada": 1.0, "Manava": 1.0, "Jalachara": 1.0, "Vanachara": 0.0, "Keeta": 2.0},
}

GANA = {i: "Deva" for i in [0, 4, 6, 7, 12, 14, 16, 21, 26]}
GANA.update({i: "Manushya" for i in [1, 3, 5, 10, 11, 19, 20, 24, 25]})
for _i in range(27):
    GANA.setdefault(_i, "Rakshasa")
# Keyed (bride_gana, groom_gana) per Muhurta Chintamani:
# Deva Groom + Manushya Bride = 6; Manushya Groom + Deva Bride = 5; Rakshasa Groom + Deva Bride = 1; Deva Groom + Rakshasa Bride = 0
GT = {
    ("Deva", "Deva"): 6, ("Deva", "Manushya"): 5, ("Deva", "Rakshasa"): 1,
    ("Manushya", "Deva"): 6, ("Manushya", "Manushya"): 6, ("Manushya", "Rakshasa"): 0,
    ("Rakshasa", "Deva"): 0, ("Rakshasa", "Manushya"): 0, ("Rakshasa", "Rakshasa"): 6,
}
ND = ["Adi", "Madhya", "Antya", "Antya", "Madhya", "Adi"]


RAJJU_CYCLE = [
    ("Pada (पाद रज्जु)", "Arohana (आरोहण)", "यात्रा/प्रवास में सतर्कता"),
    ("Kati (कटि रज्जु)", "Arohana (आरोहण)", "आर्थिक व धन-प्रबंधन में सतर्कता"),
    ("Nabhi (नाभि रज्जु)", "Arohana (आरोहण)", "संतान व पारिवारिक सुख में सतर्कता"),
    ("Kantha (कंठ रज्जु)", "Arohana (आरोहण)", "वधू के स्वास्थ्य व दांपत्य शांति हेतु महत्वपूर्ण"),
    ("Siro (शिरो रज्जु)", "Peak (शिखर)", "वर के स्वास्थ्य व दीर्घायु हेतु अत्यंत महत्वपूर्ण"),
    ("Kantha (कंठ रज्जु)", "Avarohana (अवरोहण)", "वधू के स्वास्थ्य व दांपत्य शांति हेतु महत्वपूर्ण"),
    ("Nabhi (नाभि रज्जु)", "Avarohana (अवरोहण)", "संतान व पारिवारिक सुख में सतर्कता"),
    ("Kati (कटि रज्जु)", "Avarohana (अवरोहण)", "आर्थिक व धन-प्रबंधन में सतर्कता"),
    ("Pada (पाद रज्जु)", "Avarohana (अवरोहण)", "यात्रा/प्रवास में सतर्कता"),
]

VEDHA_PAIRS = [
    (0, 17), (1, 16), (2, 15), (3, 14),
    (5, 21), (6, 20), (7, 19), (8, 18),
    (9, 26), (10, 25), (11, 24), (12, 23),
]
VEDHA_SIRO_TRIAD = {4, 13, 22}


def _has_vedha(n1, n2):
    if n1 == n2:
        return False
    if n1 in VEDHA_SIRO_TRIAD and n2 in VEDHA_SIRO_TRIAD:
        return True
    pair = (min(n1, n2), max(n1, n2))
    return pair in VEDHA_PAIRS


def _graha_maitri_pts(l1, l2):
    if l1 == l2:
        return 5.0
    return {
        ("F", "F"): 5.0, ("F", "N"): 4.0, ("N", "N"): 3.0,
        ("E", "F"): 1.0, ("E", "N"): 0.5, ("E", "E"): 0.0,
    }[tuple(sorted([rel(l1, l2), rel(l2, l1)]))]


def compute_papasamya(P, asc):
    \"\"\"
    Classical Papasamya (पापसाम्य — Sun, Mars, Saturn, Rahu in H1,2,4,7,8,12 from Lagna=1, Moon=0.5, Venus=0.25).
    Ketu is excluded from standard Kerala/Parashari Papasamya count and reported separately for transparency.
    \"\"\"
    la = sign(asc)
    mo = sign(P["Moon"])
    ve = sign(P["Venus"])
    bad_h = (1, 2, 4, 7, 8, 12)
    score = 0.0
    details = []
    heavy_lagna = []
    weak_lagna = []
    for pl in ("Sun", "Mars", "Saturn", "Rahu"):
        ps = sign(P[pl])
        hl = (ps - la) % 12 + 1
        hm = (ps - mo) % 12 + 1
        hv = (ps - ve) % 12 + 1
        if hl in bad_h:
            score += 1.0
            details.append(f"{pl} Lagna H{hl}(+1.0)")
            if hl in (1, 4, 7, 8, 12):
                if pl in ("Mars", "Saturn", "Rahu"):
                    heavy_lagna.append(f"{pl} in Lagna H{hl}")
                else:
                    sg = check_sandhi_and_gandanta(P["Sun"])
                    s_dig = dignity("Sun", ps, deg=P["Sun"] % 30.0)
                    tag = " [weak/Sandhi-Gandanta]" if (sg.get("rashi_sandhi") or sg.get("gandanta") or s_dig == "debilitated") else ""
                    weak_lagna.append(f"Sun in Lagna H{hl}{tag}")
        if hm in bad_h:
            score += 0.5
            details.append(f"{pl} Moon H{hm}(+0.5)")
        if hv in bad_h:
            score += 0.25
            details.append(f"{pl} Venus H{hv}(+0.25)")
    kl = (sign(P["Ketu"]) - la) % 12 + 1
    ketu_note = f"Ketu in Lagna H{kl} (excluded from standard Papasamya)" if kl in (1, 4, 7, 8, 12) else None
    return {
        "total_papa_points": round(score, 2),
        "heavy_lagna_malefics_1_4_7_8_12": heavy_lagna,
        "weak_lagna_sun_1_4_7_8_12": weak_lagna,
        "ketu_note": ketu_note,
        "details": details,
    }


def _audit_marriage_integrity(P, asc, role="Bride"):
    \"\"\"
    Brutally honest D1 + D9 individual marital integrity audit (zero sugarcoating).
    Checks 7th lord, Venus/Jupiter Karakas, D9 7th lord & D9 8th/12th stress, Vish/Amavasya Moon, and nodal-Moon axis.
    \"\"\"
    la = sign(asc)
    d9_la = d9(asc)
    pos = {k: sign(v) for k, v in P.items()}
    d9_pos = {k: d9(v) for k, v in P.items()}
    H1 = lambda k: (pos[k] - la) % 12 + 1
    H9 = lambda k: (d9_pos[k] - d9_la) % 12 + 1

    l1 = SIGNLORD[la]
    l7 = SIGNLORD[(la + 6) % 12]
    d9_l1 = SIGNLORD[d9_la]
    d9_l7 = SIGNLORD[(d9_la + 6) % 12]
    flags = []

    # 1. D1 7th lord in Dusthana (6, 8, 12) or debilitated
    h7l = H1(l7)
    d7l = dignity(l7, pos[l7], deg=P[l7] % 30.0)
    if h7l in (6, 8, 12):
        flags.append(f"{role}: D1 7th lord {l7} placed in Dusthana H{h7l} (marital turbulence/strain)")
    if d7l == "debilitated":
        flags.append(f"{role}: D1 7th lord {l7} is debilitated")

    # 2. Venus (Kalatra Karaka) condition
    v_dig = dignity("Venus", pos["Venus"], deg=P["Venus"] % 30.0)
    v_deg = P["Venus"] % 30.0
    v_mrita = (pos["Venus"] % 2 == 0 and v_deg >= 24.0) or (pos["Venus"] % 2 == 1 and v_deg <= 6.0)
    if v_dig == "debilitated":
        flags.append(f"{role}: Marriage Karaka Venus debilitated in D1 H{H1('Venus')}")
    elif H1("Venus") in (6, 8, 12):
        flags.append(f"{role}: Marriage Karaka Venus in Dusthana D1 H{H1('Venus')}")
    elif v_mrita and pos["Venus"] == pos["Mars"]:
        flags.append(f"{role}: Venus in Mrita Avastha ({v_deg:.1f}°) conjunct Mars (strained/combative Venus)")

    # 3. Bride's Jupiter (husband Karaka) in Dusthana / afflicted
    if role.lower().startswith("bride"):
        if H1("Jupiter") in (6, 8, 12):
            extra = " conjunct debilitated Saturn" if (pos["Jupiter"] == pos["Saturn"] and dignity("Saturn", pos["Saturn"], deg=P["Saturn"] % 30.0) == "debilitated") else ""
            flags.append(f"{role}: Husband Karaka Jupiter in Dusthana D1 H{H1('Jupiter')}{extra}")
        if dignity("Jupiter", pos["Jupiter"], deg=P["Jupiter"] % 30.0) == "debilitated":
            flags.append(f"{role}: Husband Karaka Jupiter debilitated")

    # 4. D9 Navamsha 7th lord in D9 Dusthana (6, 8, 12) or Rahu/Ketu conjunct
    d9_h7l = H9(d9_l7)
    if d9_h7l in (6, 8, 12):
        node_hit = " conjunct Rahu" if d9_pos[d9_l7] == d9_pos["Rahu"] else (" conjunct Ketu" if d9_pos[d9_l7] == d9_pos["Ketu"] else "")
        flags.append(f"{role}: D9 7th lord {d9_l7} falls into D9 Dusthana H{d9_h7l}{node_hit} (severe Navamsha marriage stress)")
    elif d9_pos[d9_l7] in (d9_pos["Rahu"], d9_pos["Ketu"]):
        nd = "Rahu" if d9_pos[d9_l7] == d9_pos["Rahu"] else "Ketu"
        flags.append(f"{role}: D9 7th lord {d9_l7} conjunct {nd} in Navamsha")

    # 5. D9 Lagna Lord or D9 Venus in D9 H8/H12/H6
    if H9("Venus") in (6, 8, 12) and H9(d9_l1) in (6, 8, 12):
        flags.append(f"{role}: Both D9 Lagna lord {d9_l1} (H{H9(d9_l1)}) and D9 Venus (H{H9('Venus')}) fall in Navamsha Dusthana")
    elif H9("Venus") in (8, 12):
        flags.append(f"{role}: D9 Venus placed in Navamsha H{H9('Venus')} (hidden marital dissatisfaction/strain)")

    # 6. Vish Yoga (Saturn-Moon conj/opp) + Amavasya/H6 Moon + Nodal 1-7 from Moon
    ms = pos["Moon"]
    sm_vish = (pos["Saturn"] == ms) or ((pos["Saturn"] - ms) % 12 == 6)
    amavasya_moon = abs(((P["Moon"] - P["Sun"] + 180.0) % 360.0) - 180.0) <= 12.0
    if sm_vish and H1("Moon") in (6, 8, 12):
        flags.append(f"{role}: Active Vish/Punarphoo Yoga (Saturn-Moon axis across H{H1('Moon')}-H{H1('Saturn')})" + (" with Amavasya/combust Moon" if amavasya_moon else ""))
    elif sm_vish:
        flags.append(f"{role}: Saturn-Moon Vish/Punarphoo Yoga (emotional heaviness / marital delay risk)")
    if pos["Rahu"] == ms or pos["Ketu"] == ms:
        if H1("Moon") in (6, 8, 12):
            flags.append(f"{role}: Moon afflicted on Rahu-Ketu 1-7 axis in Dusthana H{H1('Moon')}")

    # 7. Multiple D1 debilitated planets (>= 3)
    debil_list = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn") if dignity(p, pos[p], deg=P[p] % 30.0) == "debilitated"]
    if len(debil_list) >= 3:
        flags.append(f"{role}: {len(debil_list)} debilitated planets in D1 ({', '.join(debil_list)})")

    return {
        "d1_7th_lord": l7,
        "d1_7th_lord_house": h7l,
        "d9_lagna": SIGNS[d9_la],
        "d9_7th_lord": d9_l7,
        "d9_7th_lord_house": d9_h7l,
        "d9_venus_house": H9("Venus"),
        "red_flags": flags,
        "red_flag_count": len(flags),
    }


def match(a, b):
    \"\"\"
    Strict, Zero-Sugarcoating Vedic Marriage Matching Engine (v3.1):
    Ashtakoota + Classical Papasamya + Strict Ashtama/Saptama Manglik + Vadha Tara +
    Multi-Layer 2-12/6-8 Detection + Deep D1/D9 Marriage-Integrity Audit.
    a = bride, b = groom (Gana table is keyed (bride, groom)).
    \"\"\"
    _, _, PA, _, AA, _, _ = raw_chart(a)
    _, _, PB, _, AB, _, _ = raw_chart(b)
    gm, bm = PA["Moon"], PB["Moon"]
    gs, bs = sign(gm), sign(bm)
    gn, bn = nak(gm), nak(bm)
    gp, bp = pada(gm), pada(bm)

    # 1. Core 8-Koota (Ashtakoota — 36 Gunas)
    s = {}
    s["varna"] = 1 if VAR[bs] >= VAR[gs] else 0
    gv, bv = vashya(gs, gm % 30), vashya(bs, bm % 30)
    s["vashya"] = 2.0 if gs == bs else VASHYA_MATRIX[bv][gv]
    r1 = (((bn - gn) % 27) + 1) % 9 or 9
    r2 = (((gn - bn) % 27) + 1) % 9 or 9
    s["tara"] = (0 if r1 in (3, 5, 7) else 1.5) + (0 if r2 in (3, 5, 7) else 1.5)
    s["yoni"] = YM[AN.index(YONI[gn])][AN.index(YONI[bn])]
    gl, bl = SIGNLORD[gs], SIGNLORD[bs]
    s["graha_maitri"] = _graha_maitri_pts(gl, bl)
    s["gana"] = GT[(GANA[gn], GANA[bn])]
    d1 = ((bs - gs) % 12) + 1
    d2 = ((gs - bs) % 12) + 1
    s["bhakoot"] = 0 if (d1, d2) in [(2, 12), (12, 2), (5, 9), (9, 5), (6, 8), (8, 6)] else 7
    nadi_a, nadi_b = ND[gn % 6], ND[bn % 6]
    s["nadi"] = 0 if nadi_a == nadi_b else 8
    tot = sum(s.values())

    # D9 (Navamsha) Moon signs & lords + Lagna signs for Parihara and multi-layer checks
    la_a, la_b = sign(AA), sign(AB)
    lagna_rel = ((la_b - la_a) % 12) + 1
    lagna_rel_rev = ((la_a - la_b) % 12) + 1
    d9_gs, d9_bs = d9(gm), d9(bm)
    d9_gl, d9_bl = SIGNLORD[d9_gs], SIGNLORD[d9_bs]
    d9_maitri = _graha_maitri_pts(d9_gl, d9_bl)
    d9_m_rel = ((d9_bs - d9_gs) % 12) + 1
    d9_m_rel_rev = ((d9_gs - d9_bs) % 12) + 1

    # Check multi-layer 2-12 / 6-8 separation axes across D1 Lagna, D1 Moon, D9 Moon
    stacked_2_12_layers = []
    if tuple(sorted((lagna_rel, lagna_rel_rev))) == (2, 12):
        stacked_2_12_layers.append(f"D1 Lagna ({SIGNS[la_a]}–{SIGNS[la_b]}: 2–12)")
    if tuple(sorted((d1, d2))) == (2, 12):
        stacked_2_12_layers.append(f"D1 Moon ({SIGNS[gs]}–{SIGNS[bs]}: 2–12)")
    if tuple(sorted((d9_m_rel, d9_m_rel_rev))) == (2, 12):
        stacked_2_12_layers.append(f"D9 Moon ({SIGNS[d9_gs]}–{SIGNS[d9_bs]}: 2–12)")

    stacked_6_8_layers = []
    if tuple(sorted((lagna_rel, lagna_rel_rev))) == (6, 8):
        stacked_6_8_layers.append(f"D1 Lagna ({SIGNS[la_a]}–{SIGNS[la_b]}: 6–8)")
    if tuple(sorted((d1, d2))) == (6, 8):
        stacked_6_8_layers.append(f"D1 Moon ({SIGNS[gs]}–{SIGNS[bs]}: 6–8)")
    if tuple(sorted((d9_m_rel, d9_m_rel_rev))) == (6, 8):
        stacked_6_8_layers.append(f"D9 Moon ({SIGNS[d9_gs]}–{SIGNS[d9_bs]}: 6–8)")

    # 1b. VADHA / NAIDHANA TARA CHECK (वध/नैधन तारा जाँच)
    tara_names = {1: "Janma", 2: "Sampat", 3: "Vipat", 4: "Kshema", 5: "Pratyari", 6: "Sadhaka", 7: "Vadha/Naidhana", 8: "Mitra", 9: "Parama Mitra"}
    vadha_tara_present = (r1 == 7 or r2 == 7)
    tara_dosha = {
        "bride_to_groom_tara": f"{r1} ({tara_names[r1]})",
        "groom_to_bride_tara": f"{r2} ({tara_names[r2]})",
        "vadha_tara_present": vadha_tara_present,
        "status_hi": (
            f"वध/नैधन तारा चेतावनी (वधू→वर: {tara_names[r1]}, वर→वधू: {tara_names[r2]}): 7वाँ वध तारा पारंपरिक मिलान में गंभीर बाधा का संकेत माना जाता है।"
            if vadha_tara_present else
            f"तारा कूट सामान्य/शुभ (वधू→वर: {tara_names[r1]}, वर→वधू: {tara_names[r2]})।"
        ),
    }

    # 2. NADI DOSHA & PARIHARA (नाड़ी दोष परिहार)
    nadi_present = (s["nadi"] == 0)
    nadi_cancels = []
    if nadi_present:
        if gs == bs and gn != bn:
            nadi_cancels.append("Same Rashi, Different Nakshatra (एकराशि भिन्न नक्षत्र — शास्त्रीय नाड़ी परिहार)")
        elif gn == bn and gs != bs:
            nadi_cancels.append("Same Nakshatra, Different Rashi (एकनक्षत्र भिन्न राशि — शास्त्रीय नाड़ी परिहार)")
        elif gn == bn and gs == bs and gp != bp:
            nadi_cancels.append(f"Different Nakshatra Pada (पाद भेद: वधू चरण {gp}, वर चरण {bp} — मुहूर्त चिंतामणि परिहार)")
        if gl in ("Jupiter", "Venus", "Mercury") and bl in ("Jupiter", "Venus", "Mercury") and d9_maitri >= 4:
            nadi_cancels.append("Benefic Moon lords with strong Navamsha Maitri (शुभ ग्रह मैत्री आंशिक शमन)")
    nadi_cancelled = nadi_present and any(
        "Same Rashi" in x or "Same Nakshatra" in x or "Different Nakshatra Pada" in x for x in nadi_cancels
    )
    nadi_dosha = {
        "present": nadi_present,
        "nadi_pair": [nadi_a, nadi_b],
        "cancelled": nadi_cancelled,
        "cancellation_reasons": nadi_cancels,
        "effective_status": (
            "Absent (दोष नहीं — उत्तम 8/8)" if not nadi_present
            else "Cancelled / Parihara Applied (नाड़ी दोष परिहार — मान्य)" if nadi_cancelled
            else "Active — High Caution (सक्रिय नाड़ी दोष — स्वास्थ्य/संतान जांच व महामृत्युंजय/नाड़ी शांति आवश्यक)"
        ),
        "explanation_hi": (
            f"दोनों की {nadi_a} नाड़ी है, परंतु {'; '.join(nadi_cancels)} के कारण शास्त्रीय नाड़ी दोष परिहार लागू होता है।"
            if nadi_cancelled else
            f"दोनों की समान {nadi_a} नाड़ी होने से नाड़ी दोष (0/8) बन रहा है। विवाह पूर्व स्वास्थ्य/रक्त-समूह (Rh factor) जांच व वैदिक महामृत्युंजय/स्वर्ण-दान शांति अवश्य करें।"
            if nadi_present else
            f"नाड़ी भिन्न ({nadi_a} – {nadi_b}) होने से 8/8 पूर्ण गुण प्राप्त हैं — संतान व स्वास्थ्य के लिए श्रेष्ठ।"
        ),
    }

    # 3. BHAKOOT DOSHA & PARIHARA (भकूट दोष परिहार)
    bhakoot_present = (s["bhakoot"] == 0)
    bh_pair = tuple(sorted((d1, d2)))
    bh_subtype = (
        "Shadashtaka (षडाष्टक 6–8)" if bh_pair == (6, 8)
        else "Dwirdwadasha (द्विर्द्वादश 2–12)" if bh_pair == (2, 12)
        else "Nava-Panchama (नव-पंचम 5–9)" if bh_pair == (5, 9)
        else "None"
    )
    bh_cancels = []
    if bhakoot_present:
        if gl == bl:
            bh_cancels.append(f"Same Moon Rashi Lord ({gl} — एकराशीश होने से भकूट दोष परिहार)")
        elif s["graha_maitri"] >= 4:
            bh_cancels.append(f"Mutual Friendly Moon Lords ({gl}–{bl}, Graha Maitri {s['graha_maitri']}/5 — मित्र भकूट परिहार)")
        if d9_maitri >= 4:
            bh_cancels.append(f"Friendly Navamsha (D9) Moon Lords ({d9_gl}–{d9_bl}) support emotional harmony")
        if bh_pair == (5, 9):
            bh_cancels.append("Nava-Panchama (5–9) is considered benign/supportive for Dharma & compatibility when Graha Maitri is positive")
    # Classical guards: Uncancelled Nadi + 6-8 blocks Bhakoot Parihara; stacked multi-layer 2-12/6-8 weakens Parihara
    nadi_shadashtaka_block = (bh_pair == (6, 8) and nadi_present and not nadi_cancelled)
    multi_layer_stack = (len(stacked_2_12_layers) >= 2 or len(stacked_6_8_layers) >= 2)
    if nadi_shadashtaka_block:
        bh_cancels.append("Warning: Co-occurring uncancelled Nadi Dosha weakens Shadashtaka Parihara")
    if multi_layer_stack:
        stack_desc = ", ".join(stacked_2_12_layers or stacked_6_8_layers)
        bh_cancels.append(f"Caution: Multi-layer separation axis stacked across {stack_desc} — Parihara softens but does not erase friction")
    bh_cancelled = bhakoot_present and (gl == bl or s["graha_maitri"] >= 4) and not nadi_shadashtaka_block
    bhakoot_dosha = {
        "present": bhakoot_present,
        "moon_sign_relation": [d1, d2],
        "subtype": bh_subtype,
        "cancelled": bh_cancelled,
        "multi_layer_stacked": multi_layer_stack,
        "stacked_axes": stacked_2_12_layers + stacked_6_8_layers,
        "cancellation_reasons": bh_cancels,
        "effective_status": (
            "Absent (दोष नहीं — उत्तम 7/7)" if not bhakoot_present
            else f"Partially Mitigated Only — Stacked Multi-Layer {bh_subtype} (तिहरा/बहु-स्तरीय 2–12/6–8 अक्ष — वास्तविक तनाव शेष)" if (bh_cancelled and multi_layer_stack)
            else f"Cancelled / Parihara ({bh_subtype} परिहार — शुभ)" if bh_cancelled
            else f"Active — {bh_subtype} (सक्रिय भकूट दोष — वित्तीय/वैचारिक सामंजस्य में बाधा)"
        ),
        "explanation_hi": (
            f"{bh_subtype} भकूट दोष में यद्यपि ग्रह-मैत्री परिहार है, परंतु बहु-स्तरीय अक्ष ({', '.join(stacked_2_12_layers + stacked_6_8_layers)}) के कारण व्यावहारिक जीवन में दूरी व आर्थिक खींचतान बनी रह सकती है।"
            if (bh_cancelled and multi_layer_stack) else
            f"{bh_subtype} भकूट दोष बन रहा है, परंतु {'; '.join(bh_cancels)} के कारण इसका अशुभ प्रभाव काफी हद तक शांत होता है।"
            if bh_cancelled else
            f"सक्रिय {bh_subtype} ({gl}–{bl}) भकूट दोष है; दांपत्य संवाद, व्यय नियंत्रण और गुरु/शुक्र शांति उपाय अपनाएँ।"
            if bhakoot_present else
            f"चंद्र राशियों का {d1}–{d2} संबंध शुभ है (7/7 पूर्ण भकूट गुण)।"
        ),
    }

    # 4. GANA DOSHA & PARIHARA (गण दोष परिहार)
    gana_present = (s["gana"] <= 1)
    gana_cancels = []
    if gana_present:
        if s["graha_maitri"] >= 4:
            gana_cancels.append(f"Strong Graha Maitri ({s['graha_maitri']}/5) neutralizes temperament friction")
        if d9_maitri >= 4:
            gana_cancels.append(f"Navamsha Moon lords ({d9_gl}–{d9_bl}) are friendly")
        if not nadi_dosha["present"] and (not bhakoot_present or bh_cancelled):
            gana_cancels.append("Clean Nadi & Bhakoot provide strong marital cushion")
    gana_cancelled = gana_present and (s["graha_maitri"] >= 4 or (d9_maitri >= 4 and not nadi_present))
    gana_dosha = {
        "present": gana_present,
        "gana_pair": [GANA[gn], GANA[bn]],
        "cancelled": gana_cancelled,
        "cancellation_reasons": gana_cancels,
        "effective_status": (
            "Absent (दोष नहीं)" if not gana_present
            else "Mitigated / Cancelled (ग्रह मैत्री से गण दोष शमन)" if gana_cancelled
            else "Active (सक्रिय गण दोष — स्वभाव व जीवनशैली में धैर्य व समझ आवश्यक)"
        ),
    }

    # 5. CLASSICAL PAPASAMYA & STRICT PARASHARI COUPLE MANGAL DOSHA ENGINE
    papa_bride = compute_papasamya(PA, AA)
    papa_groom = compute_papasamya(PB, AB)
    papa_diff = round(papa_bride["total_papa_points"] - papa_groom["total_papa_points"], 2)
    papasamya_balanced = (papa_diff <= 0.5)
    papasamya_report = {
        "bride_papa_points": papa_bride["total_papa_points"],
        "groom_papa_points": papa_groom["total_papa_points"],
        "difference_bride_minus_groom": papa_diff,
        "balanced": papasamya_balanced,
        "bride_detail": papa_bride,
        "groom_detail": papa_groom,
        "status_hi": (
            f"पापसाम्य संतुलित (वधू {papa_bride['total_papa_points']} बनाम वर {papa_groom['total_papa_points']}) — शुभ।"
            if papasamya_balanced else
            f"पापसाम्य असफल / असंतुलित (वधू {papa_bride['total_papa_points']} > वर {papa_groom['total_papa_points']}): पारंपरिक शास्त्रीय नियम के अनुसार वधू का पाप-बल वर से अधिक होना विवाह में गंभीर अशुभता/तनाव दर्शाता है।"
        ),
    }

    m_bride = mangal(PA, AA)
    m_groom = mangal(PB, AB)
    b_m = m_bride["present"]
    g_m = m_groom["present"]

    def check_malefic_counterbalance(P_partner, A_partner, m_partner, papa_partner):
        la_p = sign(A_partner)
        mo_p = sign(P_partner["Moon"])
        bad_h = (1, 4, 7, 8, 12)
        heavy_lagna = list(papa_partner["heavy_lagna_malefics_1_4_7_8_12"])  # Mars, Saturn, Rahu only
        weak_lagna = list(papa_partner["weak_lagna_sun_1_4_7_8_12"])        # Sun (Krura, NOT full Papa)
        moon_hits = []
        for mal in ("Saturn", "Rahu", "Sun"):
            hm = (sign(P_partner[mal]) - mo_p) % 12 + 1
            if hm in bad_h:
                moon_hits.append(f"{mal} in Moon H{hm}")
        if m_partner.get("present_from_moon"):
            moon_hits.append(f"Mars in Moon H{m_partner['from_moon']} (Chandra-Manglik counter-balance)")
        return heavy_lagna, weak_lagna, moon_hits

    mangal_cancels = []
    if not b_m and not g_m:
        m_mismatch = False
        m_cancelled = True
        m_eff = "Both Non-Manglik (दोनों अमांगलिक — मांगलिक दोष मुक्त)"
        m_verdict_hi = "वर और वधू दोनों लग्न कुंडली से अमांगलिक हैं — मांगलिक मिलान पूर्णतः शुभ है।"
    elif b_m and g_m:
        m_mismatch = False
        m_cancelled = True
        mangal_cancels.append("Sam-Manglik Parihara: Both Bride & Groom are Lagna Manglik (सम-मांगलिक परिहार — दोष निरस्त)")
        m_eff = "Cancelled — Both Manglik (सम-मांगलिक मिलान — उत्तम)"
        m_verdict_hi = (
            f"दोनों जातक लग्न मांगलिक हैं (वधू: भाव {m_bride['from_lagna']}, वर: भाव {m_groom['from_lagna']}) — "
            f"शास्त्रीय सम-मांगलिक नियम से मांगलिक दोष आपस में पूर्णतः निरस्त हो जाता है।"
        )
    else:
        m_mismatch = True
        manglik_side = "Bride (वधू)" if b_m else "Groom (वर)"
        non_manglik_side = "Groom (वर)" if b_m else "Bride (वधू)"
        P_nm, A_nm, m_nm, papa_nm = (PB, AB, m_groom, papa_groom) if b_m else (PA, AA, m_bride, papa_bride)
        m_obj = m_bride if b_m else m_groom
        heavy_l, weak_l, mo_hits = check_malefic_counterbalance(P_nm, A_nm, m_nm, papa_nm)

        if heavy_l:
            mangal_cancels.append(f"Heavy Malefic Counter-Balance in {non_manglik_side} Lagna chart ({', '.join(heavy_l)})")
        if weak_l:
            mangal_cancels.append(f"Weak/Partial Sun placement in {non_manglik_side} Lagna ({', '.join(weak_l)}) — NOT sufficient alone for severe H7/H8 Manglik")
        if mo_hits:
            mangal_cancels.append(f"Secondary Moon-chart counter-balance in {non_manglik_side} ({', '.join(mo_hits)})")
        if m_obj["mitigations"]:
            mangal_cancels.append(f"Intrinsic mitigation on {manglik_side} Mars: {'; '.join(m_obj['mitigations'])}")

        # Strict Parashari Rule:
        # Severe 7th/8th Lagna Manglik (Saptama/Ashtama) REQUIRES heavy Lagna Saturn/Rahu counter-balance AND balanced Papasamya!
        # Weak Sun or Ketu in H12 CANNOT cancel Ashtama/Saptama Mars!
        is_severe = m_obj["from_lagna"] in (7, 8)
        if is_severe:
            m_cancelled = bool(heavy_l) and (papasamya_balanced if b_m else True)
        else:
            m_cancelled = (
                bool(heavy_l)
                or (bool(weak_l) and papasamya_balanced)
                or (bool(mo_hits) and bool(m_obj["mitigations"]) and papasamya_balanced)
            )

        if m_cancelled:
            m_eff = "Cancelled via Heavy Malefic Counter-Balance (संतुलित पापग्रह परिहार)"
            m_verdict_hi = (
                f"{manglik_side} मांगलिक (भाव {m_obj['from_lagna']}) हैं और {non_manglik_side} अमांगलिक हैं, "
                f"परंतु {non_manglik_side} की कुंडली में {', '.join(heavy_l or weak_l or mo_hits)} तथा संतुलित पापसाम्य होने से मांगलिक दोष का शास्त्रीय परिहार हो जाता है।"
            )
        else:
            reason_fail = (
                f"अष्टम/सप्तम (भाव {m_obj['from_lagna']}) का कठोर मंगल कमजोर सूर्य/केतु या असंतुलित पापसाम्य (वधू {papa_bride['total_papa_points']} बनाम वर {papa_groom['total_papa_points']}) से निरस्त नहीं होता"
                if is_severe else
                f"पर्याप्त पापग्रह प्रति-संतुलन और पापसाम्य नहीं है"
            )
            m_eff = f"UNRESOLVED Severe Mangal Mismatch ({manglik_side} H{m_obj['from_lagna']} Manglik vs {non_manglik_side} Non-Manglik — गंभीर मांगलिक दोष)"
            m_verdict_hi = (
                f"गंभीर मांगलिक असंतुलन: {manglik_side} लग्न मांगलिक (भाव {m_obj['from_lagna']}) हैं जबकि {non_manglik_side} अमांगलिक हैं — {reason_fail}। "
                f"पारंपरिक ज्योतिष में ऐसे असंतुलित विवाह की सलाह नहीं दी जाती।"
            )

    couple_mangal_dosha = {
        "bride_lagna_manglik": b_m,
        "groom_lagna_manglik": g_m,
        "severe_7th_or_8th_manglik": (b_m and m_bride["from_lagna"] in (7, 8)) or (g_m and m_groom["from_lagna"] in (7, 8)),
        "mismatch_present": m_mismatch,
        "cancelled": m_cancelled,
        "cancellation_reasons": mangal_cancels,
        "effective_status": m_eff,
        "verdict_hi": m_verdict_hi,
    }

    # 6. RAJJU, VEDHA, MAHENDRA & STREE DEERGHA (अतिरिक्त शास्त्रीय कूट)
    raj_b_name, raj_b_dir, raj_b_theme = RAJJU_CYCLE[gn % 9]
    raj_g_name, raj_g_dir, _ = RAJJU_CYCLE[bn % 9]
    same_rajju = (raj_b_name == raj_g_name)
    rajju_opposite_dir = same_rajju and (raj_b_dir != raj_g_dir) and ("Siro" not in raj_b_name)
    rajju_dosha = {
        "present": same_rajju,
        "bride_rajju": f"{raj_b_name} — {raj_b_dir}",
        "groom_rajju": f"{raj_g_name} — {raj_g_dir}",
        "softened_by_opposite_direction": rajju_opposite_dir,
        "severity": (
            "None (उत्तम — भिन्न रज्जु)" if not same_rajju
            else "High (समान शिरो/कंठ रज्जु — विशेष सावधानी)" if ("Siro" in raj_b_name or "Kantha" in raj_b_name) and not rajju_opposite_dir
            else "Mild / Mitigated (आरोहण-अवरोहण भेद से सौम्य)" if rajju_opposite_dir
            else "Moderate (समान रज्जु — " + raj_b_theme + ")"
        ),
    }

    vedha_present = _has_vedha(gn, bn)
    vedha_dosha = {
        "present": vedha_present,
        "nakshatra_pair": [f"{NAK[gn]} ({NAK_HI[gn]})", f"{NAK[bn]} ({NAK_HI[bn]})"],
        "status_hi": (
            f"वेध दोष सक्रिय ({NAK_HI[gn]} – {NAK_HI[bn]}): आपसी सामंजस्य व संवाद में विशेष धैर्य व नक्षत्र शांति अनुशंसित।"
            if vedha_present else "वेध दोष अनुपस्थित (शुभ)।"
        ),
    }

    nak_dist_b_to_g = ((bn - gn) % 27) + 1
    mahendra_ok = nak_dist_b_to_g in (4, 7, 10, 13, 16, 19, 22, 25)
    stree_deergha_ok = nak_dist_b_to_g > 13

    # 7. DEEP NAVAMSHA (D9), LAGNA & INDIVIDUAL MARRIAGE-INTEGRITY AUDIT
    l7_a, l7_b = SIGNLORD[(la_a + 6) % 12], SIGNLORD[(la_b + 6) % 12]
    l1_a, l1_b = SIGNLORD[la_a], SIGNLORD[la_b]
    d9_la_a, d9_la_b = d9(AA), d9(AB)
    bride_integrity = _audit_marriage_integrity(PA, AA, role="Bride")
    groom_integrity = _audit_marriage_integrity(PB, AB, role="Groom")
    synastry = {
        "bride_lagna": SIGNS[la_a],
        "groom_lagna": SIGNS[la_b],
        "lagna_house_distance": lagna_rel,
        "lagna_lords_maitri": _graha_maitri_pts(l1_a, l1_b),
        "seventh_lords_maitri": _graha_maitri_pts(l7_a, l7_b),
        "d9_lagna_pair": [SIGNS[d9_la_a], SIGNS[d9_la_b]],
        "d9_moon_pair": [SIGNS[d9_gs], SIGNS[d9_bs]],
        "d9_moon_lords_maitri": d9_maitri,
        "stacked_2_12_axes": stacked_2_12_layers,
        "stacked_6_8_axes": stacked_6_8_layers,
        "bride_jupiter_dignity": dignity("Jupiter", sign(PA["Jupiter"]), deg=PA["Jupiter"] % 30.0),
        "groom_venus_dignity": dignity("Venus", sign(PB["Venus"]), deg=PB["Venus"] % 30.0),
        "bride_marriage_integrity": bride_integrity,
        "groom_marriage_integrity": groom_integrity,
        "kaal_sarp_comparison": {
            "bride": compute_kaal_sarp_dosha(PA, AA)["variant"],
            "groom": compute_kaal_sarp_dosha(PB, AB)["variant"],
        },
    }

    # 8. STRICT, ZERO-SUGARCOATING OVERALL MARRIAGE VERDICT
    # Do NOT blindly inflate effective_score when multi-layer 2-12/6-8 stacks across Lagna + Moon + D9
    bh_bonus = 7 if (bh_cancelled and not multi_layer_stack) else (3.5 if (bh_cancelled and multi_layer_stack) else 0)
    eff_bonus = (8 if nadi_cancelled else 0) + bh_bonus + (3 if gana_cancelled else 0)
    effective_score = min(36.0, round(tot + eff_bonus, 1))

    active_blockers = []
    if nadi_present and not nadi_cancelled:
        active_blockers.append("Active Nadi Dosha (नाड़ी दोष)")
    if bhakoot_present and not bh_cancelled:
        active_blockers.append(f"Active Bhakoot Dosha ({bh_subtype})")
    if m_mismatch and not m_cancelled:
        active_blockers.append("Unresolved Mangal Dosha Mismatch (गंभीर मांगलिक असंतुलन)")
    if not papasamya_balanced:
        active_blockers.append(f"Failed Papasamya (पापसाम्य असफल: वधू {papa_bride['total_papa_points']} > वर {papa_groom['total_papa_points']})")
    if same_rajju and ("Siro" in raj_b_name or "Kantha" in raj_b_name) and not rajju_opposite_dir:
        active_blockers.append(f"Severe Rajju Dosha ({raj_b_name})")
    if vedha_present:
        active_blockers.append("Vedha Dosha (वेध दोष)")

    structural_red_flags = []
    if vadha_tara_present:
        structural_red_flags.append(f"Vadha/Naidhana Tara (7th star warning: Bride→Groom={r1}, Groom→Bride={r2})")
    if multi_layer_stack:
        structural_red_flags.append(f"Stacked Multi-Layer Separation Axis ({'; '.join(stacked_2_12_layers + stacked_6_8_layers)})")
    structural_red_flags.extend(bride_integrity["red_flags"])
    structural_red_flags.extend(groom_integrity["red_flags"])

    if (
        len(active_blockers) >= 2
        or (tot < 18 and len(active_blockers) >= 1)
        or (len(active_blockers) >= 1 and len(structural_red_flags) >= 3)
        or len(structural_red_flags) >= 6
    ):
        verdict_band = "Not Advisable / High Risk (विवाह अनुशंसित नहीं — गंभीर दोष व उच्च जोखिम)"
    elif len(active_blockers) == 1 or len(structural_red_flags) >= 3 or tot < 18:
        verdict_band = "Caution / Conditional — Deep Review Required (उच्च सावधानी आवश्यक — सशर्त मिलान)"
    elif len(structural_red_flags) >= 1:
        verdict_band = "Recommended With Caveats (अनुकूल मिलान — सामान्य सावधानियों सहित)"
    elif effective_score >= 24:
        verdict_band = "Highly Recommended (उत्तम एवं शुभ मिलान)"
    else:
        verdict_band = "Recommended (शुभ / अनुकूल मिलान)"

    verdict_hi = (
        f"अष्टकूट गुण मिलान: {tot}/36 (परिहार सहित प्रभावी अंक: {effective_score}/36) — स्पष्ट शास्त्रीय निर्णय: {verdict_band}। "
        + (f"प्रमुख सक्रिय दोष/बाधाएँ: {'; '.join(active_blockers)}। " if active_blockers else "प्रमुख अष्टकूट/मांगलिक बाधा नहीं है। ")
        + (f"अतिरिक्त D1/D9/तारा चेतावनी संकेत ({len(structural_red_flags)}): {'; '.join(structural_red_flags[:4])}। " if structural_red_flags else "")
        + m_verdict_hi
    )

    # Plain everyday common-man Hindi interpretation (आम बोलचाल की सरल हिंदी में सीधा मतलब)
    common_hi = []
    if verdict_band.startswith("Not Advisable"):
        common_hi.append("सीधा फैसला: यह शादी करने की सलाह नहीं है। ऊपर से गुण भले अच्छे दिखें, लेकिन अंदरूनी कुंडली में बड़े दोष हैं जो शादी के बाद टकराव और तनाव बढ़ा सकते हैं।")
    elif verdict_band.startswith("Caution"):
        common_hi.append("सीधा फैसला: इस रिश्ते में मध्यम से ऊँचा जोखिम है — बिना गहरी समझ और पूरी जाँच के जल्दबाजी में हाँ न करें।")
    elif verdict_band.startswith("Recommended With Caveats"):
        common_hi.append("सीधा फैसला: रिश्ता कुल मिलाकर ठीक है, बस कुछ छोटी व्यावहारिक बातों का ध्यान रखना जरूरी होगा।")
    else:
        common_hi.append("सीधा फैसला: यह मिलान साफ, संतुलित और शादी के लिए शुभ है।")

    if m_mismatch and not m_cancelled:
        side_hi = "लड़की" if b_m else "लड़का"
        other_hi = "लड़का" if b_m else "लड़की"
        common_hi.append(f"मांगलिक टकराव: {side_hi} की कुंडली में तेज़ मांगलिक दोष (भाव {m_bride['from_lagna'] if b_m else m_groom['from_lagna']}) है जबकि {other_hi} मांगलिक नहीं है — इससे शादी के बाद गुस्सा, ससुराल में अनबन या अचानक बड़े झटकों का डर रहता है।")
    if not papasamya_balanced:
        common_hi.append(f"दोषों का असंतुलन (पापसाम्य): लड़की की कुंडली पर कठोर ग्रहों का भार ({papa_bride['total_papa_points']}) लड़के ({papa_groom['total_papa_points']}) से ज्यादा है — दोनों की कुंडली एक-दूसरे का दबाव नहीं संभाल पा रही।")
    if nadi_present and not nadi_cancelled:
        common_hi.append("नाड़ी दोष: दोनों की नाड़ी एक जैसी है — शादी से पहले सेहत व संतान से जुड़ी मेडिकल जाँच जरूर कराएँ।")
    if vadha_tara_present:
        common_hi.append("तारा दोष (वध तारा): दोनों के जन्म नक्षत्रों में रुकावट वाला मेल बन रहा है, जिससे रिश्ता या सुख बार-बार अटक सकता है।")
    if multi_layer_stack:
        common_hi.append("बार-बार दूरी वाला योग (2–12 / 6–8): दोनों की कुंडली में कई स्तर पर खींचतान का योग है — एक मेहनत करे और दूसरे को उसका असर न दिखे, या पैसों व भावनाओं को लेकर दूरी महसूस हो।")
    elif bhakoot_present and not bh_cancelled:
        common_hi.append("भकूट दोष: सोच, खर्च और पारिवारिक फैसलों में बार-बार मतभेद होने की आशंका है।")
    if bride_integrity["red_flag_count"] >= 2 or groom_integrity["red_flag_count"] >= 2:
        common_hi.append("अंदरूनी शादी कुंडली (नवमांश) कमजोर: दोनों की अपनी-अपनी अंदरूनी शादी कुंडली में भी तनाव व दूरी के साफ संकेत हैं, इसलिए मुश्किल समय में रिश्ता संभालना कठिन हो सकता है।")

    return {
        "scores": s,
        "total": tot,
        "effective_total_after_parihara": effective_score,
        "out_of": 36,
        "percent": round(tot / 36 * 100),
        "band": "good (24+)" if tot >= 24 else "acceptable (18-23.5)" if tot >= 18 else "weak (<18)",
        "detail": {
            "bride_moon": f"{SIGNS[gs]} / {NAK[gn]} (Pada {gp})",
            "groom_moon": f"{SIGNS[bs]} / {NAK[bn]} (Pada {bp})",
            "vashya": [gv, bv],
            "tara_remainders": [r1, r2],
            "yoni": [YONI[gn], YONI[bn]],
            "moon_lords": [gl, bl],
            "gana": [GANA[gn], GANA[bn]],
            "moon_sign_relation": [d1, d2],
            "nadi": [nadi_a, nadi_b],
        },
        "mangal": {"bride": m_bride, "groom": m_groom},
        "papasamya": papasamya_report,
        "couple_doshas_and_parihara": {
            "tara_dosha": tara_dosha,
            "nadi_dosha": nadi_dosha,
            "bhakoot_dosha": bhakoot_dosha,
            "gana_dosha": gana_dosha,
            "couple_mangal_dosha": couple_mangal_dosha,
            "rajju_dosha": rajju_dosha,
            "vedha_dosha": vedha_dosha,
            "mahendra_koota": {"favorable": mahendra_ok, "nakshatra_count": nak_dist_b_to_g},
            "stree_deergha": {"favorable": stree_deergha_ok, "nakshatra_count": nak_dist_b_to_g},
        },
        "synastry_d1_d9": synastry,
        "overall_marriage_verdict": {
            "rating": verdict_band,
            "raw_score": tot,
            "effective_score_after_parihara": effective_score,
            "active_uncancelled_doshas": active_blockers,
            "structural_red_flags": structural_red_flags,
            "verdict_hi": verdict_hi,
            "aam_bhasha_saransh_hi": common_hi,
        },
        "lord_links": {
            "bride_7th_lord": l7_a,
            "groom_7th_lord": l7_b,
            "bride_lagna_lord": l1_a,
            "groom_lagna_lord": l1_b,
        },
        "caveats": [
            "Zero-sugarcoating strict Parashari mode: Severe H7/H8 Lagna Manglik requires heavy Lagna Saturn/Rahu counter-balance AND balanced Papasamya",
            "Gana for Deva bride / Rakshasa groom is scored 0 or 1 depending on source; this engine uses 1",
            "Moon-based scores change if a birth time error moves the Moon sign or nakshatra",
            "Raw Ashtakoota score (total) is preserved strictly alongside effective_total_after_parihara and D1/D9 structural red flags",
        ],
    }


def dasha_at(p, at):
    c = chart(p)
    for m in c["dasha"]:
        if m["start"] <= at < m["end"]:
            for a in m["antardashas"]:
                if a["start"] <= at < a["end"]:
                    pratyantar = None
                    for pr in a.get("pratyantardashas", []):
                        if pr["start"] <= at < pr["end"]:
                            pratyantar = pr
                            break
                    return {
                        "maha": m["lord"],
                        "maha_period": [m["start"], m["end"]],
                        "antar": a["lord"],
                        "antar_period": [a["start"], a["end"]],
                        "pratyantar": pratyantar["lord"] if pratyantar else None,
                        "pratyantar_period": [pratyantar["start"], pratyantar["end"]] if pratyantar else None,
                    }
    return None


# Classical Phaladeepika Ch. 26 Gochara Favorable Houses & Vedha (Obstruction) Pairs from Natal Moon
GOCHARA_VEDHA_RULES = {
    "Jupiter": {2: 12, 5: 4, 7: 3, 9: 10, 11: 8},
    "Saturn": {3: 12, 6: 9, 11: 5},
    "Rahu": {3: 12, 6: 9, 11: 5},
    "Ketu": {3: 12, 6: 9, 11: 5},
}


def transit(p, start, years=3):
    _, _, P, _, asc, _, _ = raw_chart(p)
    la = sign(asc)
    ms = sign(P["Moon"])
    sav = compute_ashtakavarga(P, asc)
    out = {}

    def moorthi_nirnaya(ingress_moon_house, planet_name=""):
        if ingress_moon_house in (1, 6, 11):
            if planet_name == "Saturn":
                return "Swarna Moorthi (स्वर्ण पाद — शनि में संघर्ष व परिश्रम प्रधान)"
            return "Swarna Moorthi (स्वर्ण पाद — शुभ/उच्च फल)"
        if ingress_moon_house in (2, 5, 9):
            return "Rajata Moorthi (रजत पाद — अत्यंत शुभ व लाभकारी)"
        if ingress_moon_house in (3, 7, 10):
            return "Tamra Moorthi (ताम्र पाद — मध्यम/संतुलित प्रगति)"
        return "Loha Moorthi (लोह पाद — कड़ा परिश्रम व सावधानी)"

    for nm, body in [("Jupiter", 5), ("Saturn", 6), ("Rahu", 10), ("Ketu", -1)]:
        d = start
        jd = swe.julday(d.year, d.month, d.day, 0)
        lon0 = (swe.calc_ut(jd, 10, FL)[0][0] + 180) % 360 if body == -1 else swe.calc_ut(jd, body, FL)[0][0]
        moon_lon0 = swe.calc_ut(jd, 1, FL)[0][0]
        prev = sign(lon0)
        hm0 = (prev - ms) % 12 + 1
        hl0 = (prev - la) % 12 + 1
        m_ing_h0 = (sign(moon_lon0) - ms) % 12 + 1
        vedha_map = GOCHARA_VEDHA_RULES.get(nm, {})
        ev = [{
            "date": d.date().isoformat(),
            "sign": SIGNS[prev],
            "sign_hi": SIGNS_HI[prev],
            "house_from_moon": hm0,
            "house_from_lagna": hl0,
            "favorable_gochara_from_moon": hm0 in vedha_map,
            "vedha_obstruction_house_from_moon": vedha_map.get(hm0),
            "sav_bindus_in_sign": sav["sarvashtakavarga_signs"][SIGNS[prev]],
            "bav_bindus_in_sign": sav["bhinna_ashtakavarga_signs"].get(nm, {}).get(SIGNS[prev]),
            "moorthi_paya": moorthi_nirnaya(hm0, nm),
            "ingress_moon_chara_moorthi": moorthi_nirnaya(m_ing_h0, nm),
        }]
        end = start + timedelta(days=365.25 * years)
        while d < end:
            d += timedelta(days=1)
            jd = swe.julday(d.year, d.month, d.day, 0)
            lon_cur = (swe.calc_ut(jd, 10, FL)[0][0] + 180) % 360 if body == -1 else swe.calc_ut(jd, body, FL)[0][0]
            s = sign(lon_cur)
            if s != prev:
                prev = s
                hm = (s - ms) % 12 + 1
                hl = (s - la) % 12 + 1
                moon_ing_lon = swe.calc_ut(jd, 1, FL)[0][0]
                m_ing_h = (sign(moon_ing_lon) - ms) % 12 + 1
                ev.append({
                    "date": d.date().isoformat(),
                    "sign": SIGNS[s],
                    "sign_hi": SIGNS_HI[s],
                    "house_from_moon": hm,
                    "house_from_lagna": hl,
                    "favorable_gochara_from_moon": hm in vedha_map,
                    "vedha_obstruction_house_from_moon": vedha_map.get(hm),
                    "sav_bindus_in_sign": sav["sarvashtakavarga_signs"][SIGNS[s]],
                    "bav_bindus_in_sign": sav["bhinna_ashtakavarga_signs"].get(nm, {}).get(SIGNS[s]),
                    "moorthi_paya": moorthi_nirnaya(hm, nm),
                    "ingress_moon_chara_moorthi": moorthi_nirnaya(m_ing_h, nm),
                })
        out[nm] = ev

    sade = [e for e in out["Saturn"] if e["house_from_moon"] in (12, 1, 2)]
    dhaiya_ashtama = [
        {**e, "phase": "Kantaka Shani / Dhaiya (4th from Moon — कंटक शनि ढैय्या)" if e["house_from_moon"] == 4 else "Ashtama Shani (8th from Moon — अष्टम शनि ढैय्या)"}
        for e in out["Saturn"] if e["house_from_moon"] in (4, 8)
    ]

    # Double Transit (Jupiter + Saturn) on current start date
    j_cur_s = SIGNS.index(out["Jupiter"][0]["sign"])
    s_cur_s = SIGNS.index(out["Saturn"][0]["sign"])
    j_reach = {j_cur_s, (j_cur_s + 4) % 12, (j_cur_s + 6) % 12, (j_cur_s + 8) % 12}
    s_reach = {s_cur_s, (s_cur_s + 2) % 12, (s_cur_s + 6) % 12, (s_cur_s + 9) % 12}
    double_transit_signs = sorted(list(j_reach & s_reach))
    double_transit_houses = [
        {"house_from_lagna": (s_idx - la) % 12 + 1, "sign": SIGNS[s_idx], "sign_hi": SIGNS_HI[s_idx]}
        for s_idx in double_transit_signs
    ]

    return {
        "ingresses": out,
        "saturn_sade_sati_entries": sade,
        "saturn_dhaiya_and_ashtama_entries": dhaiya_ashtama,
        "current_double_transit_activated_houses": double_transit_houses,
        "note": "Exact 1-day resolution. Includes Gochara Vedha houses, SAV/BAV transit cushion, Bhava Paya, and Ingress-Moon Chara Moorthi Nirnaya.",
    }


def sky(date, time, lat, lon, tz, sidereal):
    dt = datetime.strptime(date + " " + time, "%Y-%m-%d %H:%M")
    jd = jd_of(dt, tz)
    out = {}
    names = [
        ("Sun", 0), ("Moon", 1), ("Mercury", 2), ("Venus", 3), ("Mars", 4),
        ("Jupiter", 5), ("Saturn", 6), ("Uranus", 7), ("Neptune", 8),
    ]
    fl = swe.FLG_MOSEPH | swe.FLG_SPEED | (swe.FLG_SIDEREAL if sidereal else 0)
    for n, i in names:
        r = swe.calc_ut(jd, i, fl)[0]
        eq = swe.calc_ut(jd, i, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
        az = swe.azalt(jd, swe.EQU2HOR, (lon, lat, 0), 0, 10, (eq[0], eq[1], eq[2]))
        ph = swe.pheno_ut(jd, i, swe.FLG_MOSEPH)
        out[n] = {
            "lon": round(r[0], 3),
            "lat": round(r[1], 3),
            "dist_au": round(r[2], 4),
            "ra_h": round(eq[0] / 15, 3),
            "dec": round(eq[1], 3),
            "alt": round(az[1], 2),
            "az": round(az[0], 2),
            "mag": None if n == "Sun" else round(ph[4], 2),
            "elong_deg": round(ph[2], 1),
            "retrograde": r[3] < 0,
        }
    return {"time_local": dt.isoformat(), "zodiac": "sidereal-Lahiri" if sidereal else "tropical", "bodies": out}


def load(path):
    with open(path) as f:
        return json.load(f)


def load_or_inline(a):
    if getattr(a, "input", None):
        return load(a.input)
    if getattr(a, "dob", None):
        return {
            "name": getattr(a, "name", ""),
            "dob": a.dob,
            "tob": getattr(a, "tob", "12:00"),
            "lat": getattr(a, "lat", 28.6139),
            "lon": getattr(a, "lon", 77.2090),
            "tz": getattr(a, "tz", 5.5),
            "place": getattr(a, "place", "India"),
            "birth_time_accuracy": "exact",
        }
    raise ValueError("Provide either --input person.json or --dob YYYY-MM-DD [--tob HH:MM --lat L --lon L]")


def cli_main():
    ap = argparse.ArgumentParser(description="Astro DevAish Classical Vedic Jyotish & Ganita Engine")
    sp = ap.add_subparsers(dest="cmd", required=True)
    for c in ("chart", "dasha", "transit"):
        x = sp.add_parser(c)
        x.add_argument("--input", required=False, help="Path to person.json")
        x.add_argument("--name", default="")
        x.add_argument("--dob", required=False, help="YYYY-MM-DD (alternative to --input)")
        x.add_argument("--tob", default="12:00", help="HH:MM")
        x.add_argument("--lat", type=float, default=28.6139)
        x.add_argument("--lon", type=float, default=77.2090)
        x.add_argument("--tz", type=float, default=5.5)
        x.add_argument("--place", default="India")
        if c == "dasha":
            x.add_argument("--at", default=datetime.now().date().isoformat())
        if c == "transit":
            x.add_argument("--from", dest="frm", default=datetime.now().date().isoformat())
            x.add_argument("--years", type=float, default=3)
    m = sp.add_parser("match")
    m.add_argument("--a", required=True)
    m.add_argument("--b", required=True)
    s = sp.add_parser("sky")
    s.add_argument("--date", required=True)
    s.add_argument("--time", default="21:00")
    s.add_argument("--lat", type=float, required=True)
    s.add_argument("--lon", type=float, required=True)
    s.add_argument("--tz", type=float, default=5.5)
    s.add_argument("--sidereal", action="store_true")
    a = ap.parse_args()
    if a.cmd == "chart":
        r = chart(load_or_inline(a))
    elif a.cmd == "dasha":
        r = dasha_at(load_or_inline(a), a.at)
    elif a.cmd == "transit":
        r = transit(load_or_inline(a), datetime.strptime(a.frm, "%Y-%m-%d"), a.years)
    elif a.cmd == "match":
        r = match(load(a.a), load(a.b))
    else:
        r = sky(a.date, a.time, a.lat, a.lon, a.tz, a.sidereal)
    print(json.dumps(r, indent=2, default=str, ensure_ascii=False))


"""
exec(compile(_JYO_SRC, "jyotish.py", "exec"), jyotish.__dict__)
sys.modules["jyotish"] = jyotish

panchang = types.ModuleType("panchang")
_PAN_SRC = """
#!/usr/bin/env python3
\"\"\"Authentic Classical Indian Vedic Daily Panchang & Muhurta Engine — Astro DevAish Edition.

Grounded in Surya Siddhanta, Muhurta Chintamani, Brihat Samhita & Drik Siddhanta (Lahiri Chitrapaksha).
Uses Swiss Ephemeris (pyswisseph) with automatic fallback to jyotish.py's pure-Python ephemeris.

Usage:
  python3 panchang.py --date 2026-12-15 --lat 26.8467 --lon 80.9462 --tz 5.5 --place "Lucknow"
  python3 panchang.py --date 2026-12-15 --lat 29.9695 --lon 76.8783 --place "Kurukshetra" --janma-rashi Cancer --janma-nakshatra Ashlesha
\"\"\"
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
    \"\"\"Compute true Vedic upper-limb Sunrise and Sunset with atmospheric refraction (1013.25 mbar, 15°C).\"\"\"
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
    \"\"\"Find exact Julian Day of New Moon (Moon - Sun = 0 deg) near jd_approx using secant/Newton refinement.\"\"\"
    jd = jd_approx
    for _ in range(10):
        s, m = _sun_moon_lon(jd)
        diff = ((m - s + 180.0) % 360.0) - 180.0  # signed degrees away from 0
        if abs(diff) < 1e-4:
            break
        jd -= diff / 12.19075
    return jd


def _compute_lunar_masa(sr_jd, tithi_idx):
    \"\"\"Compute exact Surya Siddhanta / Drik Panchang Amanta, Purnimanta, Adhika & Kshaya Lunar Month.\"\"\"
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
    \"\"\"Determine classical Bhadra Loka (Swarga / Patala / Prithvi) from Moon's sidereal sign.\"\"\"
    if moon_sign_idx in (3, 4, 10, 11):  # Cancer, Leo, Aquarius, Pisces
        return ("Prithvi Loka (पृथ्वी / मृत्युलोक)", False, "पृथ्वी लोक की भद्रा अशुभ है — सभी शुभ/नए कार्य टालें।")
    if moon_sign_idx in (0, 1, 2, 7):    # Aries, Taurus, Gemini, Scorpio
        return ("Swarga Loka (स्वर्गलोक)", True, "स्वर्गलोक की भद्रा पृथ्वी पर अहानिकर/शुभ मानी जाती है।")
    return ("Patala Loka (पाताललोक)", True, "पाताललोक की भद्रा पृथ्वी पर अहानिकर व धनदायक मानी जाती है।")


def _find_boundary_jd(start_jd, value_fn, step_deg, max_days=1.5):
    \"\"\"Binary search for the exact JD when a monotonically increasing angular quantity crosses the next multiple of step_deg.\"\"\"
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
    \"\"\"k_idx in 0..59 (half-tithi index).\"\"\"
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
    \"\"\"Compute a complete traditional Vedic Daily Panchang & Muhurta schedule for the given date and place.\"\"\"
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


"""
exec(compile(_PAN_SRC, "panchang.py", "exec"), panchang.__dict__)
sys.modules["panchang"] = panchang

career = types.ModuleType("career")
_CAR_SRC = """
#!/usr/bin/env python3
\"\"\"AstroDevAish Career — Genuine Shastric Career & 12-Role Fit Engine.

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
\"\"\"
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
    \"\"\"True if planet in planet_house (1..12) casts classical Parashari Graha Drishti on target_house (1..12).\"\"\"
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
    \"\"\"Combine BPHS 7-varga Shadbala ratio, Ishta/Kashta dominance, dignity, and combustion into a 0.35..1.55 multiplier.\"\"\"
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
    \"\"\"Compute complete D10 Dasamsha chart (Lagna, planets, houses, dignities, 6H vs 7H).\"\"\"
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
    \"\"\"Scan active & upcoming Vimshottari Antardashas over the next `years` years for career triggers & caution periods.\"\"\"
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
    \"\"\"
    Compute the complete AstroDevAish Shastric Career & 12-Role Fit Profile:
      D1 + D10 Dasamsha + BPHS Ch.10 (10L D9 Dispositor) + Jaimini (AmK, Karakamsha, A10) +
      7-Varga BPHS Shadbala + 337 SAV/BAV + Active & 5-Year Dasha + Job vs Business + Burnout Traps.
    \"\"\"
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


"""
exec(compile(_CAR_SRC, "career.py", "exec"), career.__dict__)
sys.modules["career"] = career

def run_master(person, at_date=None, transit_years=4, gender="male", mobile=None):
    if at_date is None:
        at_date = datetime.now().date().isoformat()
    if "gender" not in person and gender:
        person["gender"] = gender
    effective_gender = person.get("gender", gender or "male")
    effective_mobile = mobile or person.get("mobile")
    chart_data = jyotish.chart(person)
    dasha_now = jyotish.dasha_at(person, at_date)
    transit_data = jyotish.transit(person, datetime.strptime(at_date, "%Y-%m-%d"), transit_years)
    local_sr = chart_data.get("panchanga", {}).get("local_sunrise", "06:00")

    num_data = numerology.run(
        name=person.get("name", ""),
        dob=person["dob"],
        tob=person.get("tob"),
        sunrise=local_sr,
        gender=effective_gender,
        chart_data=chart_data,
        mobile=effective_mobile,
    )

    moon_info = chart_data.get("planets", {}).get("Moon", {})
    daily_panchang = panchang.compute_panchang(
        at_date,
        lat=person.get("lat", 28.6139),
        lon=person.get("lon", 77.2090),
        tz=person.get("tz", 5.5),
        place=person.get("place", "India"),
        janma_rashi=moon_info.get("sign"),
        janma_nakshatra=moon_info.get("nakshatra"),
    )

    career_profile = career.compute_career_profile(person, at_date=at_date, include_numerology=True)

    return {
        "brand": "Astro DevAish",
        "ephemeris_mode": "swisseph-moshier" if jyotish.HAS_SWISSEPH else "pure-python-jpl-meeus-lahiri",
        "person": person,
        "target_date": at_date,
        "vedic_jyotish_chart": chart_data,
        "active_vimshottari_dasha": dasha_now,
        "gochara_transits": transit_data,
        "vedic_anka_jyotish": num_data,
        "daily_panchang": daily_panchang,
        "shastric_career_profile": career_profile,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Astro DevAish All-in-One Gemini Gem Engine v3.2")
    ap.add_argument("--input", default=None, help="Path to person.json")
    ap.add_argument("--panchang", action="store_true", help="Compute standalone Daily Panchang")
    ap.add_argument("--career", action="store_true", help="Compute standalone Shastric Career & 12-Role Fit Profile")
    ap.add_argument("--match", action="store_true", help="Run full Couple Matching & Dosha Parihara Engine")
    ap.add_argument("--bride", default=None, help="Path to bride person.json (for --match)")
    ap.add_argument("--groom", default=None, help="Path to groom person.json (for --match)")
    ap.add_argument("--name", default="", help="Full Name")
    ap.add_argument("--dob", default=None, help="Date of Birth YYYY-MM-DD")
    ap.add_argument("--tob", default="12:00", help="Time of Birth HH:MM")
    ap.add_argument("--lat", type=float, default=28.6139, help="Latitude")
    ap.add_argument("--lon", type=float, default=77.2090, help="Longitude")
    ap.add_argument("--tz", type=float, default=5.5, help="UTC offset hours (default 5.5 IST)")
    ap.add_argument("--place", default="India", help="Birth place")
    ap.add_argument("--gender", default="male", help="male or female")
    ap.add_argument("--mobile", default=None, help="Optional 10-digit mobile number")
    ap.add_argument("--janma-rashi", default=None, help="Birth Moon Sign for --panchang")
    ap.add_argument("--janma-nakshatra", default=None, help="Birth Nakshatra for --panchang")
    ap.add_argument("--at", default=datetime.now().date().isoformat(), help="Target date YYYY-MM-DD")
    ap.add_argument("--years", type=float, default=4.0, help="Transit forecast years")
    a = ap.parse_args()
    if a.match:
        if not a.bride or not a.groom:
            ap.error("--match requires both --bride and --groom JSON paths")
        with open(a.bride) as fb, open(a.groom) as fg:
            bp, gp = json.load(fb), json.load(fg)
        print(json.dumps({
            "brand": "Astro DevAish",
            "mode": "couple_matching_dosha_parihara",
            "bride": bp,
            "groom": gp,
            "matching_report": jyotish.match(bp, gp),
            "bride_natal_doshas": jyotish.chart(bp)["natal_doshas"],
            "groom_natal_doshas": jyotish.chart(gp)["natal_doshas"],
        }, indent=2, default=str, ensure_ascii=False))
    elif a.panchang:
        print(json.dumps(panchang.compute_panchang(
            a.at, lat=a.lat, lon=a.lon, tz=a.tz, place=a.place,
            janma_rashi=a.janma_rashi, janma_nakshatra=a.janma_nakshatra,
        ), indent=2, default=str, ensure_ascii=False))
    elif a.career:
        if a.input:
            with open(a.input) as f:
                person = json.load(f)
        elif a.dob:
            person = {
                "name": a.name, "dob": a.dob, "tob": a.tob,
                "lat": a.lat, "lon": a.lon, "tz": a.tz,
                "place": a.place, "gender": a.gender,
                "birth_time_accuracy": "exact"
            }
        else:
            ap.error("--career requires --input person.json or --dob YYYY-MM-DD")
        print(json.dumps(career.compute_career_profile(person, at_date=a.at, include_numerology=True), indent=2, default=str, ensure_ascii=False))
    else:
        if a.input:
            with open(a.input) as f:
                person = json.load(f)
        elif a.dob:
            person = {
                "name": a.name, "dob": a.dob, "tob": a.tob,
                "lat": a.lat, "lon": a.lon, "tz": a.tz,
                "place": a.place, "gender": a.gender, "mobile": a.mobile,
                "birth_time_accuracy": "exact"
            }
        else:
            ap.error("--dob YYYY-MM-DD or --input is required unless --panchang, --career, or --match is set")
        print(json.dumps(run_master(person, at_date=a.at, transit_years=a.years, gender=a.gender, mobile=a.mobile), indent=2, default=str, ensure_ascii=False))
