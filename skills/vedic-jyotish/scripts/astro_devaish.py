#!/usr/bin/env python3
"""Unified Astro DevAish Master CLI (Vedic Jyotish + Vedic Anka-Jyotish + Graha-Anka Cross-Verification).

Can be run from anywhere as:
  astro-devaish --name "Chandan Singh Bisht" --dob 1995-08-26 --tob 22:35 --lat 29.2183 --lon 79.5130 --place "Haldwani"
or with an existing person.json:
  astro-devaish --input person.json
"""
import argparse
import json
from datetime import datetime
import jyotish
import numerology
import panchang
import career
import rahu_mahadasha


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
    rahu_md_profile = rahu_mahadasha.compute_rahu_mahadasha(person, at_date=at_date, include_numerology=True)

    return {
        "brand": "Astro DevAish",
        "person": person,
        "target_date": at_date,
        "vedic_jyotish_chart": chart_data,
        "active_vimshottari_dasha": dasha_now,
        "gochara_transits": transit_data,
        "vedic_anka_jyotish": num_data,
        "daily_panchang": daily_panchang,
        "shastric_career_profile": career_profile,
        "rahu_mahadasha_profile": rahu_md_profile,
    }


def main():
    ap = argparse.ArgumentParser(description="Astro DevAish Unified Master CLI (Vedic Jyotish + Vedic Numerology + Daily Panchang + Couple Matching + Shastric Career 12-Role Fit + Rahu Mahadasha)")
    ap.add_argument("--input", help="Path to person.json (optional if --dob is passed)")
    ap.add_argument("--panchang", action="store_true", help="Compute standalone Daily Panchang for --at date and --lat/--lon")
    ap.add_argument("--career", action="store_true", help="Compute standalone Shastric Career & 12-Role Fit Profile (D1+D10+AmK+10L-D9+Shadbala+SAV+Dasha)")
    ap.add_argument("--rahu-mahadasha", action="store_true", help="Compute standalone 18-Year Shastric Rahu Mahadasha & 9-Antardasha Profile (BPHS Ch. 34/47/55)")
    ap.add_argument("--match", action="store_true", help="Run full Couple Matching & Dosha Parihara Engine (--bride & --groom JSON paths)")
    ap.add_argument("--bride", help="Path to bride person.json (for --match)")
    ap.add_argument("--groom", help="Path to groom person.json (for --match)")
    ap.add_argument("--name", default="", help="Full Name")
    ap.add_argument("--dob", help="Date of Birth YYYY-MM-DD")
    ap.add_argument("--tob", default="12:00", help="Time of Birth HH:MM")
    ap.add_argument("--lat", type=float, default=28.6139, help="Latitude (default 28.6139 New Delhi)")
    ap.add_argument("--lon", type=float, default=77.2090, help="Longitude (default 77.2090 New Delhi)")
    ap.add_argument("--tz", type=float, default=5.5, help="UTC offset hours (default 5.5 IST)")
    ap.add_argument("--place", default="India", help="Birth place name")
    ap.add_argument("--gender", default="male", help="male or female")
    ap.add_argument("--mobile", default=None, help="Optional 10-digit mobile number for Vedic Mobile Numerology Audit")
    ap.add_argument("--janma-rashi", default=None, help="Optional Birth Moon Sign for --panchang Chandra Bala")
    ap.add_argument("--janma-nakshatra", default=None, help="Optional Birth Nakshatra for --panchang Tara Bala")
    ap.add_argument("--at", default=datetime.now().date().isoformat(), help="Target date YYYY-MM-DD for active Dasha/Transits/Panchang/Career/Rahu")
    ap.add_argument("--years", type=float, default=4.0, help="Transit forecast years")
    ap.add_argument("--out", default=None, help="Optional output JSON file path")
    a = ap.parse_args()

    if a.match:
        if not a.bride or not a.groom:
            ap.error("--match requires both --bride <bride.json> and --groom <groom.json>")
            return
        with open(a.bride) as fb, open(a.groom) as fg:
            bride_p, groom_p = json.load(fb), json.load(fg)
        res = {
            "brand": "Astro DevAish",
            "mode": "couple_matching_dosha_parihara",
            "bride": bride_p,
            "groom": groom_p,
            "matching_report": jyotish.match(bride_p, groom_p),
            "bride_natal_doshas": jyotish.chart(bride_p)["natal_doshas"],
            "groom_natal_doshas": jyotish.chart(groom_p)["natal_doshas"],
        }
    elif a.panchang:
        res = panchang.compute_panchang(
            a.at, lat=a.lat, lon=a.lon, tz=a.tz, place=a.place,
            janma_rashi=a.janma_rashi, janma_nakshatra=a.janma_nakshatra,
        )
    elif a.career:
        if a.input:
            with open(a.input) as f:
                person = json.load(f)
        elif a.dob:
            person = {
                "name": a.name, "dob": a.dob, "tob": a.tob,
                "lat": a.lat, "lon": a.lon, "tz": a.tz,
                "place": a.place, "gender": a.gender,
                "birth_time_accuracy": "exact",
            }
        else:
            ap.error("--career requires --input person.json or --dob YYYY-MM-DD")
            return
        res = career.compute_career_profile(person, at_date=a.at, include_numerology=True)
    elif a.rahu_mahadasha:
        if a.input:
            with open(a.input) as f:
                person = json.load(f)
        elif a.dob:
            person = {
                "name": a.name, "dob": a.dob, "tob": a.tob,
                "lat": a.lat, "lon": a.lon, "tz": a.tz,
                "place": a.place, "gender": a.gender,
                "birth_time_accuracy": "exact",
            }
        else:
            ap.error("--rahu-mahadasha requires --input person.json or --dob YYYY-MM-DD")
            return
        res = rahu_mahadasha.compute_rahu_mahadasha(person, at_date=a.at, include_numerology=True)
    elif a.input:
        with open(a.input) as f:
            person = json.load(f)
        res = run_master(person, at_date=a.at, transit_years=a.years, gender=a.gender, mobile=a.mobile)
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
            "mobile": a.mobile,
            "birth_time_accuracy": "exact",
        }
        res = run_master(person, at_date=a.at, transit_years=a.years, gender=a.gender, mobile=a.mobile)
    else:
        ap.error("Provide --match, --panchang, --career, --rahu-mahadasha, --input person.json, or --dob YYYY-MM-DD")
        return

    formatted = json.dumps(res, indent=2, default=str, ensure_ascii=False)
    if a.out:
        with open(a.out, "w") as f:
            f.write(formatted)
    else:
        print(formatted)


if __name__ == "__main__":
    main()

