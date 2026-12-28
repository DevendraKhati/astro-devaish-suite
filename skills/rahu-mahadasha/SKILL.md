---
name: rahu-mahadasha
description: "AstroDevAish Rahu Mahadasha (Shastric 18-Year Rahu Mahadasha & 9-Antardasha Engine) — Genuine classical Vedic Rahu Mahadasha diagnostic grounded in Brihat Parashara Hora Shastra (BPHS Ch. 34, 47 & 55 — Rahu Dasha Phala Adhyaya), Phaladeepika (Ch. 19–20), Uttara Kalamrita (Ch. 6 Shadow Planet Agency), Saravali, and Swiss Ephemeris (Lahiri Chitrapaksha). Computes the exact 18-year Rahu Mahadasha lifecycle (Active/Upcoming/Completed & 3-Phase Progression), all 9 Antardashas (Rahu through Mars Dasha-Chhidra) with 6/8 Shadashtaka & 2/12 Dwirdwadasha angular audits, BPHS Ch. 47 Shadow-Planet Agency (Conjoined planets, Parashari aspects, Sign Dispositor Rashipati, Nakshatra Dispositor, D9/D10 dignity), BPHS Ch. 34 Yogakaraka Rahu check, a transparent 100-point 6-pillar favorability score, zero-sugarcoating Life-Domain Impact Matrix (Career, Speculation Trap, Mind/Illusion, Relationships, Health, Foreign), Rahu Return (~18.6y) & Nodal Reversal (~9.3y) triggers, strict Gomed (Hessonite) Safety Verdict, authentic BPHS Sattvika Upayas, and simple common-man Hindi guidance."
---

# AstroDevAish Rahu Mahadasha (`rahu-mahadasha`) — Shastric 18-Year Rahu Mahadasha & 9-Antardasha Skill

This skill delivers an **authentic, transparent, zero-sugarcoating Vedic Rahu Mahadasha** diagnostic grounded in **Brihat Parashara Hora Shastra (BPHS Ch. 34, 47 & 55)**, **Phaladeepika (Ch. 19–20)**, **Uttara Kalamrita (Ch. 6)**, and **Swiss Ephemeris (Lahiri Chitrapaksha)** precision.

Unlike fear-mongering Rahu myths or blind Gomed gemstone prescriptions, **`rahu-mahadasha`** audits **how Rahu actually delivers results** in the native's chart: **Conjunctions (Yuti) $\rightarrow$ Aspects (Drishti) $\rightarrow$ Sign Dispositor (Rashipati) $\rightarrow$ Nakshatra Lord $\rightarrow$ House & D9/D10 Dignity $\rightarrow$ All 9 Antardashas**.

---

## 1. Core Output & Integrity Rules (`Astro DevAish` Standard)

1. **Simple Common-Man Hindi First (आम बोलचाल की आसान हिंदी):** Always explain Rahu's placement, 9 Antardashas, risks, and remedies in **simple, everyday Hindi (देवनागरी)** that anyone can immediately understand without astrology jargon. Switch to Hinglish or English only if explicitly requested.
2. **Uncompromising Truth — Zero Sugarcoating & Zero Fear-Mongering:** Never sugarcoat severe afflictions (Chandra/Surya Grahan, Shrapit, Angarak, Guru-Chandal, weak/combust dispositor, 8H/12H volatility, or Rahu–Ketu / Rahu–Mars Dasha-Chhidra), and never scare the user with baseless curses. **NEVER** print meta-labels like `(No-Sugarcoating)` or `(बिना शुगरकोटिंग)` in titles, headers, or prose.
3. **Strict Gomed (Hessonite) Safety Rule:** Always inspect `gomed_gemstone_safety` from the engine. Never blindly recommend Gomed during Rahu Mahadasha — in most charts Gomed amplifies illusion, anxiety, and volatility.
4. **Compute With `scripts/rahu_mahadasha.py` — Never From Memory:** Always execute `scripts/rahu_mahadasha.py` (or `rahu-mahadasha` / `astro-devaish --rahu-mahadasha`) and read its exact JSON output before writing any analysis or PDF.
5. **PDF Branding & Devanagari Fonts (When PDF Is Requested):** Brand as **`Astro DevAish Rahu Mahadasha`**, embed `/home/antigravity/channels4_profile.jpg` and `/home/antigravity/.local/share/fonts/NotoSansDevanagari_0.woff2` as base64 data URIs before compiling with `google-chrome --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer --print-to-pdf=...`, and visually inspect rendered PNGs via `pdftoppm`.

---

## 2. Running the Engine (`rahu-mahadasha` / `scripts/rahu_mahadasha.py`)

```bash
# Option A: Direct CLI (installed globally or from scripts/)
python3 scripts/rahu_mahadasha.py \
  --name "Devendra" \
  --dob 1995-12-15 \
  --tob 14:55 \
  --lat 26.8467 \
  --lon 80.9462 \
  --place "Lucknow" \
  --at 2026-12-28 > rahu.json

# Option B: Via unified master CLI
python3 scripts/astro_devaish.py --rahu-mahadasha --input person.json --at 2026-12-28 > rahu.json

# Option C: Zero-dependency standalone Gemini Gem engine
python3 scripts/astro_devaish_gem.py --rahu-mahadasha --name "Devendra" --dob 1995-12-15 --tob 14:55 --lat 26.8467 --lon 80.9462 --place "Lucknow"
```

---

## 3. The 6 Weighted Shastric Pillars (100-Point Auditable Score)

1. **House Placement & BPHS Ch. 34 Yogakaraka Check (`25 pts`):** Upachaya strongholds (`3, 6, 10, 11`), BPHS Ch. 34.16-17 Kendra-Trikona Yogakaraka Rahu check, vs Dusthana (`8, 12`) or afflicted Maraka (`2, 7`).
2. **Sign Dispositor / Rashipati Strength (`25 pts`):** House, dignity, D9 dignity, combustion, and 7-Varga BPHS Shadbala ratio of Rahu's sign lord.
3. **Conjunctions & Parashari Aspects (`20 pts`):** Orb-aware Yuti audit (Guru-Chandal, Surya/Chandra Grahan, Shrapit, Angarak, Rahu-Venus, Rahu-Mercury) + Jupiter's stabilizing Drishti vs Saturn/Mars malefic Drishti.
4. **Classical Sign Dignity, D9 Navamsha & D10 Dasamsha (`15 pts`):** Taurus/Gemini/Aquarius/Virgo strength vs Scorpio/Sagittarius debilitation, Vargottama, Pushkara Navamsa, Rashi Sandhi, and Gandanta flags.
5. **Nakshatra Dispositor & 337 SAV Support (`10 pts`):** Star-lord placement/Shadbala + Ashtakavarga SAV bindus in Rahu's house.
6. **Mental Stability & Natal Dosha Modifier (`5 pts`):** Kaal Sarp/Amrit involvement, Moon–Rahu angular stress (`1/6/8/12`), and Gandanta check.

---

## 4. Mandatory Sections in Every Rahu Mahadasha Consultation / Report

1. **सीधा निष्कर्ष (Simple Common-Man Hindi Summary — `aam_bhasha_saransh_hi`):** Exact 18-year window, current phase, 100-point score & verdict, best & caution Antardashas, and Gomed safety verdict in plain everyday Hindi.
2. **Rahu Mahadasha Lifecycle & 3-Phase Map:** Exact start/end dates, elapsed/remaining years, current active Antardasha & Pratyantardasha, and whether the native is in **Phase 1 (0–6y)**, **Phase 2 (6–12y)**, or **Phase 3 (12–18y)**.
3. **BPHS Ch. 47 Shadow-Planet Agency Audit:** Who Rahu is actually acting for — Conjoined planets (with orb), Aspecting planets, Sign Dispositor (Rashipati) strength, Nakshatra lord, and BPHS Ch. 34 Yogakaraka check.
4. **Complete 9-Antardasha (Bhukti) Roadmap Table:** All 9 Bhuktis (`Rahu, Jupiter, Saturn, Mercury, Ketu, Venus, Sun, Moon, Mars`) with exact dates, score, `6/8 Shadashtaka` & `2/12 Dwirdwadasha` warnings, **Rahu–Ketu** pivot, and **Rahu–Mars Dasha-Chhidra** exit warning.
5. **Life-Domain Impact Matrix (Zero Sugarcoating):** Career & Ambition, Wealth & Speculation Trap (F&O/crypto/shortcut warning), Mind & Illusion, Relationships, Health & Hidden Risks, and Foreign/Relocation trigger.
6. **Rahu Return (~18.6y), Nodal Reversal (~9.3y) & Active Gochara:** Flag any active nodal return/reversal or transit trigger.
7. **Gomed Safety Verdict, Authentic BPHS Sattvika Upayas & Behavioral Guardrails:** Clear Gomed Yes/No verdict, Maa Durga / Shiva Upasana, Vedic Mantra, practical Seva/Dana, and 4 non-negotiable behavioral rules (no shortcuts, 48-hour cooling-off rule, sleep hygiene, radical transparency).
