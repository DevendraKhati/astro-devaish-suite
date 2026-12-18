---
name: astro-devaish-suite
description: Combined Master Vedic Jyotish (Parashari, Jaimini, KP, Ashtakavarga, Full Natal Dosha Suite, Kaal Sarp/Amrit, Couple Matching & Parihara, Daily Panchang & Muhurta) + Authentic Indian Vedic Anka-Jyotish (Numerology, Schwa-Aware Katapayadi, Svara Shastra & Mobile Number Audit) skill with Astro DevAish branding. Integrates D1-D60 Shodashavarga, Sripati Bhava Chalit, authentic 7-Varga BPHS Shadbala, Ishta/Kashta Phala, Avasthas, strict Parashari Mangal Dosha, Kaal Sarp/Amrit + Bhanga, Pitra/Gandmool/Kemadruma/Guru-Chandal/Grahan/Shrapit/Vish-Punarphoo/Angarak/Shakata Doshas, 36-Guna Ashtakoota + Nadi/Bhakoot/Gana/Mangal Parihara + Rajju/Vedha/D9 Synastry, Daily Panchang (Sunrise/Sunset, Tithi/Nakshatra/Yoga/Karana end times, Rahu Kaal, Choghadiya, Bhadra Vaas, Tara/Chandra Bala), Shastric Trikona Ratna-Vigyan Matrix, 337 SAV/BAV, Century-Free Vedic Surya Grid, 37 Vedic Yogas, 81 Driver-Conductor combinations, calendar-exact 45-Year Vedic Dasha, Honorific-aware Name Audit, and Mobile Number Audit. Generates Astro DevAish Hindi (Devanagari) PDF reports in 8-Page (Default), 12-Page (Extended), and Full (16-20 Pages Master) modes.
---

# Astro DevAish Master Suite (`astro-devaish-suite`) — Unified Classical Vedic Jyotish, Daily Panchang, Couple Matching & Vedic Anka-Jyotish

This master skill integrates **`vedic-jyotish`** (Parashari, Jaimini, KP, Ashtakavarga, authentic 7-Varga Shadbala, Avasthas, D1–D60, **Full Natal Dosha Suite**, **Kaal Sarp/Amrit**, **Couple Matching & Parihara Engine**, **Daily Panchang & Muhurta**, and **Shastric Ratna-Vigyan Matrix**) and **`vedic-numerology`** (All 12 Vedic Anka-Jyotish Pillars + **Mobile Number Audit**, Honorific-Aware Name Audit, Schwa-Aware Katapayadi & Calendar-Exact 45-Year Dasha) into a single, cross-verified synthesis engine.

---

## 1. `Astro DevAish` Brand & Output Standard

Unless the user explicitly requests a different format or language:
1. **Brand Identity:** Always brand reports as **`Astro DevAish`** and embed the circular logo (`/home/antigravity/channels4_profile.jpg`) as a base64 data URI in the header banner and page footers (fall back cleanly to a styled SVG emblem if the image file is absent).
2. **Default Language (Simple Common-Man Hindi):** ALWAYS write reports and chat interpretations in **simple, everyday Hindi (देवनागरी — आम बोलचाल की आसान हिंदी)** that a common person with zero astrology knowledge can immediately understand. Whenever a Sanskrit/classical term (like *Papasamya, Ashtama Manglik, Bhakoot, Vish Yoga, Navamsha*) is mentioned, immediately explain in plain daily-life Hindi what it actually means for marriage, money, peace of mind, health, or family. Switch to Hinglish or English only when explicitly requested.
3. **Default Length & 3 Report Modes:**
   - **8-Page A4 Portrait PDF Report (`पृष्ठ X / 8`)** — Standard Default when page count is not specified.
   - **12-Page A4 Portrait PDF Report (`पृष्ठ X / 12`)** — Extended Deep-Dive Mode.
   - **Full Report (`16–20 Pages` Master Edition — `पृष्ठ X / N`)** — Complete Shastric + Anka-Jyotish Master Edition.
4. **Mandatory Devanagari Font Embedding:** Always embed `/home/antigravity/.local/share/fonts/NotoSansDevanagari_0.woff2` (or system `Noto Sans Devanagari`) inside the HTML before compiling via headless Chrome (`google-chrome --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer --print-to-pdf=...`) so Hindi text never renders as tofu boxes (`[][]`). Visually verify rendered pages with `pdftoppm -png -r 110` + `view_file`.
5. **Uncompromising Truth — Zero Sugarcoating (No Meta-Labels):** ALWAYS deliver the direct, unfiltered, scripturally accurate truth — **never sugarcoat** serious natal afflictions, failed Papasamya (`Bride > Groom`), unresolved Ashtama/Saptama (7th/8th house) Manglik mismatches, Vadha/Naidhana Tara, stacked multi-layer `2–12`/`6–8` axes, D9 7th-lord/8th/12th-house marital afflictions, or risky upcoming Dasha windows. State clearly when a match is **Not Advisable / High Risk** rather than hiding behind lenient cancellations or high raw Guna totals. Remain respectful, factual, and evidence-backed, and **NEVER** print meta-labels like `(बिना शुगरकोटिंग)` or `(No-Sugarcoating)` in titles, headers, footers, or body text.

---

## 2. Unified Computation Pipeline (`astro-devaish`, `vedic-jyotish`, `vedic-numerology`, `panchang`)

All commands are available on `PATH` and bundled in `scripts/` (plus zero-dependency standalone `scripts/astro_devaish_gem.py`):

```bash
# Option A: Single Unified Master Command (Chart + All Natal Doshas + Kaal Sarp + Dasha + 4-Yr Transits + 12-Pillar Numerology + Mobile Audit + Personalized Daily Panchang)
astro-devaish \
  --name "Mayank Singh Khati" \
  --dob 2000-07-05 \
  --tob 21:20 \
  --lat 26.8467 \
  --lon 80.9462 \
  --place "Lucknow, Uttar Pradesh" \
  --gender male [--mobile "9876543210"] > master.json

# Option B: Standalone Daily Panchang & Muhurta (with optional Tara Bala & Chandra Bala)
astro-devaish --panchang --at 2026-12-18 --lat 26.8467 --lon 80.9462 --place "Lucknow" \
  --janma-rashi Leo --janma-nakshatra "Purva Phalguni" > panchang.json

# Option C: Full Couple Matching Dosha & Parihara Engine (36-Guna + Nadi/Bhakoot/Gana/Mangal Cancellations + Rajju/Vedha + D9 Synastry)
astro-devaish --match --bride bride.json --groom groom.json > match.json

# Option D: Step-by-Step Global CLI Commands
vedic-jyotish chart --name "Mayank Singh Khati" --dob 2000-07-05 --tob 21:20 --lat 26.8467 --lon 80.9462 > chart.json
vedic-jyotish match --a bride.json --b groom.json > match.json
vedic-numerology --name "Mayank Singh Khati" --dob 2000-07-05 --tob 21:20 --sunrise 05:17 --gender male --chart-json chart.json > numerology.json
panchang --date 2026-12-18 --lat 26.8467 --lon 80.9462 --place "Lucknow" > panchang.json
```

---

## 3. Master Synthesis Rules (Where Jyotish, Doshas, Panchang & Anka-Jyotish Meet)

### A. Graha-Anka Birth Chart Cross-Verification (`graha_anka_chart_synergy`)
Never interpret a Mulank or Bhagyank number in isolation when a birth chart is available:
- **Mulank (Driver) & Bhagyank (Conductor) Rulers Verified in D1/D9/SAV:**
  - Look up `graha_anka_chart_synergy.mulank_chart_synergy` and `bhagyank_chart_synergy`.
  - Check the ruling planet's **D1 House, Sign, Dignity (Exalted/Moolatrikona/Own/Vargottama/Debilitated), Panchadha Maitri, D9 Navamsa Dignity, Shadbala Ratio, and House SAV Bindus**.

### B. Unified 3-Layer Timing Convergence
Cross-verify every major life prediction (Marriage, Career Leap, Financial/Property Milestone, Caution Window) across three independent clocks:
1. **Parashari Dasha Clock:** Active **Vimshottari Mahadasha $\rightarrow$ Antardasha $\rightarrow$ Pratyantardasha** (exact calendar-year stepping, cross-checked with **36-Year Yogini Dasha**).
2. **Gochara (Transit) Clock:** **Double Transit of Jupiter + Saturn**, **Gochara Vedha** obstruction check, **Sade Sati / Kantaka Dhaiya ($4\text{th}$) / Ashtama Shani ($8\text{th}$ from Moon)** modulated by **Ingress-Moon Chara Moorthi Nirnaya** (*Swarna, Rajata, Tamra, Loha*) and **BAV/SAV Bindus**.
3. **Vedic Anka-Jyotish Clock:** Active **45-Year Vedic Mahadasha & Antardasha** (exact birthday-to-birthday stepping) + **Weekday-Linked Vedic Annual Dasha (*Varsha Dasha*)** + **Personal Year & Personal Months**.
- When all 3 clocks activate the same planetary ruler or house theme simultaneously, flag it as a **High-Convergence Milestone Window (त्रि-स्तरीय काल-संगम)**.

### C. Strict Classical Guardrails (Zero Contradictions)
1. **True Vedic Upper-Limb Sunrise/Sunset & Savana Vara/Mulank (*Surya Siddhanta*):** Both `jyotish.py`, `panchang.py`, and `numerology.py` use upper-limb Sunrise/Sunset with atmospheric refraction (`1013.25 mbar, 15°C`). Pre-sunrise births (`00:00` to `sunrise`) carry both Savana and Civil Vara/Mulank (plus parallel Savana 45-yr Dasha).
2. **Complete Natal Dosha & Bhanga Suite (`mangal_dosha`, `kaal_sarp_dosha`, `natal_doshas`):**
   - **Strict Parashari Mangal Dosha:** 7th & 8th Lagna Mars are always `present: True` (never falsely cancelled to Non-Manglik individually); Moon-chart-only Mars is clearly distinguished as Mild Chandra-Manglik.
   - **Kaal Sarp / Kaal Amrit (`kaal_sarp_dosha`):** Exact 360° check distinguishing **Purna vs Anshik (6/7)**, **Udita (Ketu→Rahu) vs Anudita (Rahu→Ketu)**, all 12 classical types, and Bhanga mitigations (breaking planet, Guru-Kendra, Vargottama).
   - **Full Natal Doshas (`natal_doshas`):** Always inspect **Pitra, Gandmool (with Pada 1–4 table), Kemadruma + Bhanga, Guru Chandal, Surya/Chandra Grahan, Shrapit, Vish Yoga vs Punarphoo Aspect, Angarak, and Shakata + Bhanga** — report active vs cancelled transparently without fear-mongering.
3. **Couple Matching Dosha & Parihara Engine (`match` / `--match`):**
   - Preserve exact raw 36-Guna Ashtakoota score (`total`) alongside `effective_total_after_parihara` using the authentic 5×5 Vashya matrix and Muhurta Chintamani Gana asymmetry.
   - Always evaluate **Nadi Parihara**, **Bhakoot Parihara** (with Nadi+Shadashtaka guard), **Gana Parihara**, **Couple Mangal Cross-Cancellation** (Sam-Manglik + Saturn/Rahu/Ketu/Sun in `1/4/7/8/12` counter-balance), **Rajju, Vedha, Mahendra, Stree Deergha**, and **D1/D9 Synastry**.
4. **Shastric Ratna-Vigyan Matrix (`ratna_vigyan_gemstone_matrix` — NEVER say "don't wear any gemstone"):**
   - Always explain the full Parashari **Ratna-Vigyan logic**: recommend **Trikona lord gemstones (`1L, 5L, 9L`)** with primary ratna, upratna, metal, finger, wearing day/Hora, mantra, and why each works, AND list **forbidden Dusthana/shadow gemstones (`6L, 8L, 12L, Rahu/Ketu`)** with planet-by-planet Shastric reasons why wearing them aggravates adverse houses — paired alongside **BPHS Ch. 84–97 Sattvika Upayas**.
5. **Vedic Anka-Jyotish Upgrades:**
   - Century-Free **Vedic Surya Grid (`3-1-9 / 6-7-5 / 2-8-4`) + 37 Vedic Yogas** alongside Comparative **Lo Shu Grid** (with authentic 2000+ & Kua-5 rules).
   - **Honorific-Aware Name Audit** (auto-strips `Dr, Kumari, Shri, Chiranjiwi`, etc., comparing First vs Full vs Titled name), **Schwa-Aware Roman Katapayadi**, and built-in **Mobile Number Numerology Audit (`--mobile`)**.
6. **Daily Panchang & Muhurta (`panchang.py` / `--panchang`):**
   - Exact Amavasya-to-Amavasya Amanta/Purnimanta/Adhika Masa, Chaitra Shukla 1 Vikram/Shaka Samvat, Lunar Ritu, Tithi/Nakshatra/Yoga/Karana end times, **Bhadra Vaas** (Swarga/Patala/Prithvi), **Panchaka**, **Sarvartha Siddhi**, Rahu/Yamaganda/Gulika Kaal, Abhijit/Brahma/Vijaya/Godhuli/Durmuhurta, Day/Night Choghadiya, and personalized **Tara Bala & Chandra Bala**.

---

## 4. Three `Astro DevAish` Hindi PDF Report Modes

Select the report mode based on user request (default is **Mode 1: 8-Page Report**):

### Mode 1: 8-Page Report (Standard Default — `पृष्ठ X / 8`)
- **Page 1:** `Astro DevAish` Branded Header Banner + 4 KPI Summary Cards (Lagna/Rashi, Mulank–Bhagyank & 81-Score, Active Vimshottari + 45-Yr Vedic Dasha, SAV/Shadbala Crest) + Core Synthesis Box + **Section 1: Janma Panchanga, Sunrise Vedic Vara & Sunrise Mulank, Gati/Combustion & Rashi Sandhi / Gandanta**.
- **Page 2:** **Section 2: North Indian SVG Charts (D1 Lagna, D9 Navamsa, D10 Dasamsa)** + **Section 3: 9 Grahas + Lagna Master Table** (Rashi, House, Sripati Chalit shift, Degrees, Nakshatra-Pada, KP Sub-Lord, Dignity/Vargottama/Pushkara/Asta tags & Hindi analysis).
- **Page 3:** **Section 4: Strict Parashari Mangal Dosha Verdict** + **Section 5: Classical Rajayogas, Functional Benefics/Malefics, Badhakesh/Maraka, Shadbala/Ishta-Kashta/Avasthas & Jaimini Karakas (AK, AmK, DK, Karakamsha, AL, UL)**.
- **Page 4:** **Section 6: All 16 Divisional Charts (Shodashavarga D1–D60)** + **Section 7: Sarvashtakavarga (SAV = 337 Bindus) Visual Bar Chart & House-by-House Strength Analysis**.
- **Page 5:** **Section 8: Career (Technical vs Managerial), Education, Business vs Job & Wealth/Runa-Debt Audit (D1 + D10 + AmK + 2H/11H vs 6H/12H SAV)** + **Section 9: Marriage, Spouse Profile (7H + D9 + DK + UL) & Personality Blueprint**.
- **Page 6:** **Section 10: Unified Timing I — Vimshottari Mahadasha/Antardasha/Pratyantardasha + Yogini Dasha + 2026–2029 Gochara Transits (Sade Sati/Dhaiya/Ashtama Shani with Moorthi Nirnaya & Double Transit)**.
- **Page 7:** **Section 11: Vedic Anka-Jyotish I — Mulank Sub-Personality, Bhagyank & Age-35 Transition, 81 Driver–Conductor Synergy & Bridge Number, Friendly/Anti Numbers, Graha-Anka Natal Chart Cross-Verification, and 45-Year Vedic Dasha + Weekday Annual Dasha**.
- **Page 8:** **Section 12: Vedic Anka-Jyotish II — Century-Free Vedic Surya Grid (`3-1-9 / 6-7-5 / 2-8-4`) & Active Yogas (from 37 Vedic Yogas), Comparative Lo Shu Grid (`0x–4x+` Repetition Rules), First vs Full Name (10–52 Chaldean) + Katapayadi/Svara Audit** + **Section 13: BPHS Ch. 84–97 Sattvika Upayas & Practical Action Plan** + Self-Reflection Disclaimer.

### Mode 2: 12-Page Report (Extended Deep-Dive — `पृष्ठ X / 12`)
Gives full breathing room to both Classical Jyotish (Pages 1–7) and Vedic Anka-Jyotish + Unified Synthesis (Pages 8–12):
- **Page 1:** `Astro DevAish` Header + Executive Synthesis + Janma Panchanga, Sunrise Savana Vara & Mulank, Gati/Combustion/Graha Yuddha & Sandhi/Gandanta.
- **Page 2:** North Indian SVG Charts (**D1, D9, D10, Bhava Chalit**) + 9 Grahas + Lagna Master Table.
- **Page 3:** **Shadbala (Virupas/Rupas/Ratio), Ishta vs Kashta Phala & 3-Tier Avasthas (Baladi, Jagradadi, Lajjitadi)** + **Functional Nature, Kendradhipati Dosha, Badhakesh & Maraka**.
- **Page 4:** **Shodashavarga (D1–D60) Matrix** + **Bhinna Ashtakavarga (7-Planet BAV) & 337 Sarvashtakavarga (SAV) Visual Analysis**.
- **Page 5:** **Strict Parashari Mangal Dosha + Classical Rajayogas/Parivartana/Vipareeta Yogas + Jaimini System (7 Chara Karakas AK–DK, Karakamsha, AL, UL, A7, A10)**.
- **Page 6:** **Career (Technical vs Managerial), Vocation & Wealth vs Runa/Debt Deep-Dive** (10H, D10, AmK, A10, 2H/11H vs 6H/12H SAV & Lords) + **Marriage, Spouse Nature & Family (7H, D9, DK, UL, D7)**.
- **Page 7:** **Vimshottari Mahadasha, Active Antardasha & Pratyantardasha Timeline + Yogini Dasha + 4-Year Gochara Transits (Moorthi Nirnaya, Sade Sati/Dhaiya/Ashtama Shani & Double Transit)**.
- **Page 8:** **Vedic Anka-Jyotish Core & Graha-Anka Birth Chart Cross-Verification:** Mulank Sub-Personality, Bhagyank 3-Cycle & Age-35 Transition, 81 Driver–Conductor Combination, Bridge Number, Friendly/Neutral/Anti Table, and D1/D9/SAV verification of Mulank & Bhagyank lords.
- **Page 9:** **Century-Free Vedic Surya Grid (`3-1-9 / 6-7-5 / 2-8-4`) with Dasha Overlay + Comprehensive Audit of the 37 Vedic Grid Yogas**.
- **Page 10:** **Comparative Lo Shu Grid (`4-9-2 / 3-5-7 / 8-1-6`), 8 Planes, Kua Number, Digit Repetition Diagnostics (`0x, 1x, 2x, 3x, 4x+`) & 4 Life Pinnacles/Challenges**.
- **Page 11:** **First Name vs Full Name Audit (Chaldean 10–52 Compounds + Pythagorean Core) + Katapayadi Sankhya & Svara/Avakahada Birth-Syllable Synergy + 45-Year Vedic Mahadasha/Antardasha & Weekday-Linked Annual Dasha (Varshaphal)**.
- **Page 12:** **Unified 3-Clock Convergence Calendar (Vimshottari + Gochara + 45-Yr Vedic Dasha/Personal Months) + Authentic BPHS Ch. 84–97 Sattvika Upayas & Behavioral Roadmap**.

### Mode 3: Full Report (16–20 Pages Master Edition — `पृष्ठ X / N`)
Expands Mode 2 into a comprehensive 16–20 page Master Edition:
- **Pages 1–10 (Complete Jyotish Shastra Volume):** Adds dedicated pages for **12-Bhava House-by-House Phalita Analysis**, **Multi-Varga SVG Charts (D1, D2, D3, D4, D7, D9, D10, D12, D30)**, and **Full Lifetime Vimshottari + 5-Year Pratyantardasha & Transit Calendar**.
- **Pages 11–18 (Complete Vedic Anka-Jyotish & Master Synthesis Volume):** Adds the **Full 37 Vedic Grid Yogas Personalized Encyclopedia**, **All 9 Graha-Anka (1–9) Natal Chart & Grid Cross-Verification Matrix**, **Letter-by-Letter Chaldean/Pythagorean/Katapayadi Name Architecture**, **Complete 45-Year Cycle 1 & Cycle 2 Mahadasha + Antardasha Tables**, **12-Month Personal Month & Varshaphal Tactical Planner**, and **BPHS Ch. 84–97 Sattvika Upaya & Life Strategy Blueprint**.

---

## 5. PDF Compilation & Visual Verification Checklist

1. Build self-contained HTML with `@page { size: A4 portrait; margin: 10mm 11mm 12mm 11mm; }` and embedded base64 `@font-face` (`NotoSansDevanagari_0.woff2`) and logo (`channels4_profile.jpg`).
2. Compile to PDF via headless Chrome:
   ```bash
   google-chrome --headless --disable-gpu --no-sandbox --no-pdf-header-footer --print-to-pdf=/path/to/output.pdf file:///path/to/report.html
   ```
3. Render pages to PNG (`pdftoppm -png -r 150 /path/to/output.pdf /tmp/page`) and inspect with `view_file` to guarantee:
   - Exact page count (`8`, `12`, or `16–20` pages) with zero trailing blank or overflow page.
   - Zero tofu boxes (`[][]`) and zero text clipping.
   - Every astrological and numerological number matches `chart.json`, `dasha.json`, `transit.json`, and `numerology.json` 100%.
