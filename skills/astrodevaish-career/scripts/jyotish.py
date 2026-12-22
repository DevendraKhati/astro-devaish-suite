#!/usr/bin/env python3
"""Authentic Classical Vedic Jyotish (Parashari + Jaimini + KP + Ganita Skandha) Engine — Astro DevAish Edition.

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
"""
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
        """Zero-dependency pure-Python NASA JPL / Meeus Sidereal (Lahiri) Ephemeris fallback for Gemini Gems & offline sandboxes."""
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
    """Compute BPHS Ch. 3 5-fold compound relationship (Naisargika + Tatkalika Maitri)."""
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
    """Evaluate planetary dignity in sign s (with optional degree deg for exact Exaltation/Moolatrikona and P for Panchadha Maitri)."""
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
    """Compute KP (Krishnamurti Paddhati) Vimshottari Sub-Lord for ecliptic longitude l."""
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
    """Check if longitude l falls in one of the 24 auspicious Pushkara Navamsas."""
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
    """Classify planetary motion state (Gati — Surya Siddhanta & BPHS)."""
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
    """Check Surya Siddhanta Ch. 9 exact combustion (Asta / Moudhya) orbs."""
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
    """Detect Planetary War (Graha Yuddha — Surya Siddhanta) among Mars, Mercury, Jupiter, Venus, Saturn (< 1 deg)."""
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
    """Compute true local Vedic sunrise time (upper limb with atmospheric refraction) for birth date."""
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
    """Compute true local Vedic sunset time (upper limb with atmospheric refraction) for birth date."""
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
    """Compute authentic 5-limb Janma Panchanga including Sunrise Vedic Vara (Savana Dina)."""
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
    """Compute Sripati (Porphyry) Bhava Chalit cusps and check if any planet shifts house."""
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
    """Compute authentic BPHS Ch. 27 Shadbala (Virupas & Rupas), Ishta/Kashta Phala, and BPHS Ch. 45 Avasthas (Baladi, Jagradadi, Lajjitadi)."""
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
    """Compute functional benefics/malefics/yogakaraka, Kendradhipati Dosha, Badhaka & Maraka for Lagna la (BPHS Ch. 34)."""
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
    """Compute Jaimini Sutras 7 Chara Karakas (AK..DK), Karakamsha, Swamsha, and Arudha Padas (with 1/7/4/10 exception & dual lordship)."""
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
    """Compute exact Parashari Bhinna Ashtakavarga (BAV) and Sarvashtakavarga (SAV = 337 Bindus)."""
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
    """Add exact integer calendar years to a datetime without leap-year date drift."""
    try:
        return dt_obj.replace(year=dt_obj.year + int_years)
    except ValueError:
        return dt_obj.replace(year=dt_obj.year + int_years, day=28)


def dasha_tree(moon, birth):
    """Compute Vimshottari Mahadasha -> Antardasha -> Pratyantardasha tree with exact calendar-year anniversaries."""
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
    """Compute classical 36-year Yogini Dasha (BPHS Ch. 46) as a secondary conditional Dasha check."""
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
    """Evaluate classical Parashari Rajayogas, Dhana Yogas, Pancha Mahapurusha, Lunar/Solar Yogas & Neecha Bhanga."""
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
    """Strict Parashari Mangal Dosha (BPHS Ch. 80 & Phaladeepika):
    - 7th (Saptama) & 8th (Ashtama) house Mars from Lagna are severe Lagna Manglik placements.
      Benefic aspect or dignity mitigates harshness (mitigations), NEVER cancelling present_from_lagna to False.
    - 1st, 2nd, 4th, 12th house Mars from Lagna are moderate-to-strong Lagna Manglik placements.
    - If Mars is NOT in {1, 2, 4, 7, 8, 12} from Lagna (e.g., 9th house Mars with Jupiter), classify clearly as
      Non-Manglik from Lagna (अमांगलिक) or Mild Chandra-Manglik (Moon-chart only).
    """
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
    """Compute Shastric Trikona-based Gemstone Prescription (1L, 9L, 5L) & Forbidden Stones with full logic."""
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
    """Synthesize evidence-backed Career, Runa/Debt, Marriage (Known-vs-Stranger, D9+DK+UL), Ratna-Vigyan & Life-Trouble diagnostics."""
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
    """
    Exact 360-degree sidereal Kaal Sarp / Kaal Amrit Yoga & Bhanga (cancellation) engine.
    - Checks exact longitudes of all 7 Grahas (Sun..Saturn) against the Rahu-Ketu axis.
    - Distinguishes:
      * Purna Kaal Sarp (all 7 in Ketu->Rahu arc, moving toward Rahu's mouth)
      * Purna Kaal Amrit (all 7 in Rahu->Ketu arc, moving toward Ketu's tail)
      * Anshik (Partial) Kaal Sarp / Kaal Amrit (6 of 7 hemmed, 1 planet outside -> Bhanga)
      * Absent (5-2 or 4-3 split)
    - Identifies classical Bhanga / mitigation factors (breaking planet, Lagna outside, Guru in Kendra, Vargottama/Exalted).
    """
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
    """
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
    """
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
    """
    Classical Papasamya (पापसाम्य — Sun, Mars, Saturn, Rahu in H1,2,4,7,8,12 from Lagna=1, Moon=0.5, Venus=0.25).
    Ketu is excluded from standard Kerala/Parashari Papasamya count and reported separately for transparency.
    """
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
    """
    Brutally honest D1 + D9 individual marital integrity audit (zero sugarcoating).
    Checks 7th lord, Venus/Jupiter Karakas, D9 7th lord & D9 8th/12th stress, Vish/Amavasya Moon, and nodal-Moon axis.
    """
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
    """
    Strict, Zero-Sugarcoating Vedic Marriage Matching Engine (v3.1):
    Ashtakoota + Classical Papasamya + Strict Ashtama/Saptama Manglik + Vadha Tara +
    Multi-Layer 2-12/6-8 Detection + Deep D1/D9 Marriage-Integrity Audit.
    a = bride, b = groom (Gana table is keyed (bride, groom)).
    """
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


if __name__ == "__main__":
    cli_main()
