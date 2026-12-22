---
name: astrodevaish-career
description: "AstroDevAish Career (Shastric Career & 12-Role Fit Engine) — Genuine classical Vedic career aptitude, corporate role-fit, Job vs Business, and 5-year Dasha career timing skill grounded in Brihat Parashara Hora Shastra (BPHS Ch. 10, 21, 24), Brihat Jataka (Ch. 10 Karmajiva), Phaladeepika (Ch. 5), Jaimini Sutras (AmK, Karakamsha, A10 Rajyapada), and Saravali. Combines 6 transparent weighted Shastric layers — D10 Dasamsha (30%), BPHS 10th-Lord Navamsha Dispositor & Karmajiva Triad (20%), Jaimini AmK/Karakamsha/A10 (15%), 7-Varga BPHS Shadbala & Ishta/Kashta (15%), 337 Ashtakavarga SAV/BAV (10%), and Active/5-Year Vimshottari Dasha (10%) — to rank all 12 corporate/career tracks (Engineering, Finance, Content, Customer Success, Design, Quality/Ops/Legal, Partnerships/Sales, Data Science/AI, Brand/Consulting, Product/Leadership, Growth/Marketing, Global/Remote/HR), diagnose Burnout Traps & Roles to Avoid, deliver a D10 H6-vs-H7 Job vs Business verdict, flag D10 cusp birth-time sensitivity, and output simple, zero-sugarcoating common-man Hindi guidance."
---

# AstroDevAish Career (`astrodevaish-career`) — Genuine Shastric Career & 12-Role Fit Skill

This skill delivers an **authentic, transparent, zero-sugarcoating Vedic Career & 12-Role Fit** diagnostic grounded in **Brihat Parashara Hora Shastra (BPHS)**, **Brihat Jataka (Karmajiva)**, **Phaladeepika**, **Jaimini Sutras**, and **Swiss Ephemeris (Lahiri Chitrapaksha)** precision.

Unlike superficial marketing gimmicks that map "1 D1 house = 1 team" (e.g., falsely mapping House 1 to Engineering or House 12 to HR), **`astrodevaish-career`** evaluates **Planets = Craft (What you do)** combined with **D1 & D10 Houses = Arena (Where you excel)** across 6 weighted classical pillars.

---

## 1. Core Output & Integrity Rules (`Astro DevAish` Standard)

1. **Simple Common-Man Hindi First (आम बोलचाल की आसान हिंदी):** Always explain career fits, Job vs Business, burnout traps, and Dasha timing in **simple, everyday Hindi (देवनागरी)** that any job-seeker, student, or family member can immediately understand without astrology jargon. Switch to Hinglish or English only if explicitly requested.
2. **Uncompromising Truth — Zero Sugarcoating (No Meta-Labels):** Always report weak planets (debilitated/combust/low Shadbala), low-SAV burnout arenas, risky partnership houses (H7 in Dusthana), high-stress/layoff Dasha windows (e.g., Rahu–Ketu AD or Dusthana AD), and D10 cusp birth-time sensitivity bluntly and honestly. **NEVER** print meta-labels like `(No-Sugarcoating)` or `(बिना शुगरकोटिंग)` in titles, headers, or prose.
3. **Mandatory Honest Career Disclaimer:** Always make clear that **Vedic Jyotish reveals natural aptitude, role alignment, burnout risks, and timing**—it **never** replaces real skills, effort, education, or resumes in hiring decisions.
4. **Compute With `scripts/career.py` — Never From Memory:** Always execute `scripts/career.py` (or `astrodevaish-career` / `astro-devaish --career`) and read its exact JSON output before writing any analysis or PDF.
5. **PDF Branding & Devanagari Fonts (When PDF Is Requested):** Brand as **`Astro DevAish Career`**, embed `/home/antigravity/channels4_profile.jpg` and `/home/antigravity/.local/share/fonts/NotoSansDevanagari_0.woff2` as base64 data URIs before compiling with `google-chrome --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer --print-to-pdf=...`, and visually inspect rendered PNGs via `pdftoppm`.

---

## 2. Running the Engine (`astrodevaish-career` / `scripts/career.py`)

```bash
# Option A: Direct CLI (installed globally or from scripts/)
python3 scripts/career.py \
  --name "Devendra" \
  --dob 1995-12-15 \
  --tob 14:55 \
  --lat 26.8467 \
  --lon 80.9462 \
  --place "Lucknow" \
  --at 2026-12-22 > career.json

# Option B: Via unified master CLI
python3 scripts/astro_devaish.py --career --input person.json --at 2026-12-22 > career.json

# Option C: Zero-dependency standalone Gemini Gem engine
python3 scripts/astro_devaish_gem.py --career --name "Devendra" --dob 1995-12-15 --tob 14:55 --lat 26.8467 --lon 80.9462 --place "Lucknow"
```

---

## 3. The 6 Weighted Shastric Pillars (100-Point Auditable Score)

Every one of the **12 Career & Corporate Roles** is strictly symmetric (`3 primary planets + 2 secondary planets + 3 primary houses + 2 secondary houses` — zero cardinality bias) and scored out of `100`:

1. **D10 Dasamsha Chart (`30 pts`):** D10 Lagna, D10 10th lord, D10 10th & 1st occupants, D1 10th lord's placement in D10, and D10 dignity (with explicit D10 debilitation penalties).
2. **BPHS Ch. 10 Livelihood Rule & Karmajiva Triad (`20 pts`):** D1 10th lord's **Navamsha (D9) sign dispositor** (*Brihat Jataka Ch. 10 / BPHS*), D1 10th house occupants & Parashari aspects, plus 10th-from-Moon and 10th-from-Sun lords.
3. **Jaimini Career Triad (`15 pts`):** **Amatyakaraka (`AmK`)** craft & house placement, **10th sign from Karakamsha (`D9(AK)`)** & its D9 occupants, and **A10 Rajyapada**.
4. **Authentic 7-Varga BPHS Shadbala & Ishta/Kashta (`15 pts`):** True planetary delivery strength (`shadbala_ratio`, `ishta_dominant`, `dig_bala`, combustion & debilitation penalties).
5. **337 Ashtakavarga SAV/BAV Support (`10 pts`):** Average SAV bindus in the role's arena houses (`>= 30.5` high support; `<= 24.5` friction/burnout drag) + `10H vs 11H vs 12H` effort-to-earnings ROI audit.
6. **Active Vimshottari Mahadasha & Antardasha Alignment (`10 pts`):** Current planetary activation + a **5-year Antardasha career timeline** flagging **Promotion/Expansion**, **Job-Switch**, **Steady Grind**, and **High-Stress / Caution** periods.

---

## 4. The 12 Authentic Career / Corporate Roles Scored

| # | Role | Primary Craft Planets | Primary Arena Houses |
|---|---|---|---|
| 1 | **Engineering & Core Tech** | Mars, Saturn, Rahu | H3, H6, H10 |
| 2 | **Finance, Banking & Wealth** | Jupiter, Mercury, Venus | H2, H5, H11 |
| 3 | **Content, Media & Communication** | Mercury, Moon, Venus | H3, H2, H5 |
| 4 | **Customer Success, Care & Hospitality** | Moon, Venus, Jupiter | H4, H6, H7 |
| 5 | **Design, UI/UX & Creative Arts** | Venus, Moon, Mercury | H5, H3, H1 |
| 6 | **Quality, Operations & Legal/Compliance** | Saturn, Mars, Mercury | H6, H10, H3 |
| 7 | **Partnerships, Sales & Business Dev** | Venus, Mercury, Sun | H7, H3, H11 |
| 8 | **Data Science, AI & Deep Research** | Ketu, Rahu, Mercury | H8, H5, H12 |
| 9 | **Brand Strategy, Consulting & Education** | Jupiter, Sun, Venus | H9, H1, H5 |
| 10 | **Product, Leadership & General Management** | Sun, Mars, Saturn | H10, H1, H11 |
| 11 | **Growth, Digital Marketing & Monetization** | Rahu, Mercury, Venus | H11, H3, H10 |
| 12 | **Global/Remote Ops, HR & Wellness** | Moon, Jupiter, Ketu | H12, H4, H9 |

---

## 5. Mandatory Sections in Every Career Consultation / Report

1. **सीधा निष्कर्ष (Simple Common-Man Hindi Summary — `aam_bhasha_saransh_hi`):** Top 3 Natural Fits, Job vs Business verdict, Burnout Traps to avoid, and Current/Upcoming Dasha timing in plain everyday Hindi + honest aptitude disclaimer.
2. **Top 3 Natural Role Fits & Full 12-Role Ranking Table:** Show exact scores out of `100` and why (D10 + 10L-D9 + AmK + Shadbala + SAV + Dasha).
3. **Burnout Traps & Bottom-3 Roles to Avoid:** State bluntly which roles will drain energy or delay recognition (and which combust/debilitated/low-SAV factors cause it).
4. **Job (नौकरी) vs Business (व्यवसाय) vs Hybrid Verdict:** Classical D10 6th house (Seva) vs 7th house (Vyapar) + D1 6H/7H/11H SAV + 7th-lord partnership risk audit.
5. **5-Year Career Timing Roadmap:** Exact start/end dates of upcoming Antardashas marking best **Job-Switch / Promotion** periods and **Do-Not-Resign-Impulsively Caution** periods.
6. **Birth-Time Sensitivity Check:** If `birth_time_sensitivity_warnings` is non-empty (especially D10 cusp within `±0.35°` ≈ 1.5–2 minutes), explicitly warn the user before they make major career pivots based on D10.
7. **Vedic Numerology Cross-Check (Optional):** Mulank, Bhagyank, Bridge Number, and Age-35 transition alignment.
