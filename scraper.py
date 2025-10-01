# scraper.py
"""
Pulse Coding Assignment: Scrape SaaS reviews from G2, Capterra, and TrustRadius.
Usage Example:
python scraper.py --company zoom --start 2023-01-01 --end 2025-12-31 --source g2 --output zoom_reviews.json
"""

import argparse
import json
from datetime import datetime
from dateutil import parser as dateparser
import requests
from bs4 import BeautifulSoup
import sys

# -------------------------
# Helper Functions
# -------------------------
def parse_date_safe(s):
    try:
        return dateparser.parse(s)
    except Exception:
        return None

def within_range(d, start, end):
    return start <= d <= end

# -------------------------
# G2 Scraper
# -------------------------
def scrape_g2(company_slug_or_url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    if company_slug_or_url.startswith("http"):
        url = company_slug_or_url
    else:
        url = f"https://www.g2.com/products/{company_slug_or_url}/reviews"

    try:
        resp = requests.get(url, headers=headers, timeout=12)
    except requests.RequestException as e:
        print("Network error:", e, file=sys.stderr)
        return []

    if resp.status_code != 200:
        print(f"Unexpected status {resp.status_code} for {url}", file=sys.stderr)
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    reviews = []
    for rb in soup.select(".review")[:50]:  # limit for demo
        title = rb.select_one(".review-title")
        body = rb.select_one(".review-body")
        time_el = rb.select_one("time")
        date_val = None
        if time_el and time_el.get("datetime"):
            date_val = parse_date_safe(time_el.get("datetime"))
        elif time_el:
            date_val = parse_date_safe(time_el.get_text(strip=True))

        reviews.append({
            "title": title.get_text(strip=True) if title else "",
            "review": body.get_text(strip=True) if body else rb.get_text(" ", strip=True),
            "date_raw": time_el.get("datetime") if time_el and time_el.get("datetime") else (time_el.get_text(strip=True) if time_el else None),
            "date_parsed": date_val.isoformat() if date_val else None,
            "source": "g2",
        })
    return reviews

# -------------------------
# Capterra Scraper
# -------------------------
def scrape_capterra(company_slug_or_url):
    if company_slug_or_url.startswith("http"):
        url = company_slug_or_url
    else:
        url = f"https://www.capterra.com/p/{company_slug_or_url}/reviews"

    try:
        resp = requests.get(url, timeout=12)
    except requests.RequestException as e:
        print("Network error:", e, file=sys.stderr)
        return []

    if resp.status_code != 200:
        print(f"Unexpected status {resp.status_code} for {url}", file=sys.stderr)
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    reviews = []
    for rb in soup.select(".review-entry")[:50]:
        title = rb.select_one(".review-title")
        body = rb.select_one(".review-text")
        date_el = rb.select_one(".review-date")
        date_val = parse_date_safe(date_el.get_text(strip=True)) if date_el else None

        reviews.append({
            "title": title.get_text(strip=True) if title else "",
            "review": body.get_text(strip=True) if body else "",
            "date_raw": date_el.get_text(strip=True) if date_el else None,
            "date_parsed": date_val.isoformat() if date_val else None,
            "source": "capterra",
        })
    return reviews

# -------------------------
# TrustRadius Scraper (Bonus)
# -------------------------
def scrape_trustradius(company_slug_or_url):
    if company_slug_or_url.startswith("http"):
        url = company_slug_or_url
    else:
        url = f"https://www.trustradius.com/products/{company_slug_or_url}/reviews"

    try:
        resp = requests.get(url, timeout=12)
    except requests.RequestException as e:
        print("Network error:", e, file=sys.stderr)
        return []

    if resp.status_code != 200:
        print(f"Unexpected status {resp.status_code} for {url}", file=sys.stderr)
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    reviews = []
    for rb in soup.select(".review")[:50]:
        title = rb.select_one(".review-title")
        body = rb.select_one(".review-body")
        date_el = rb.select_one(".review-date")
        date_val = parse_date_safe(date_el.get_text(strip=True)) if date_el else None

        reviews.append({
            "title": title.get_text(strip=True) if title else "",
            "review": body.get_text(strip=True) if body else "",
            "date_raw": date_el.get_text(strip=True) if date_el else None,
            "date_parsed": date_val.isoformat() if date_val else None,
            "source": "trustradius",
        })
    return reviews

# -------------------------
# CLI & Main Function
# -------------------------
def main():
    p = argparse.ArgumentParser(description="Scrape SaaS reviews from G2, Capterra, or TrustRadius.")
    p.add_argument("--company", required=True, help="Company slug or URL (e.g., 'zoom')")
    p.add_argument("--start", required=True, help="Start date (YYYY-MM-DD)")
    p.add_argument("--end", required=True, help="End date (YYYY-MM-DD)")
    p.add_argument("--source", required=True, choices=["g2", "capterra", "trustradius"])
    p.add_argument("--output", default="reviews.json", help="Output JSON file")
    args = p.parse_args()

    start = parse_date_safe(args.start)
    end = parse_date_safe(args.end)
    if not start or not end:
        print("Invalid start/end date. Use YYYY-MM-DD or similar.", file=sys.stderr)
        sys.exit(1)
    if start > end:
        print("Start date must be <= end date.", file=sys.stderr)
        sys.exit(1)

    if args.source == "g2":
        raw_reviews = scrape_g2(args.company)
    elif args.source == "capterra":
        raw_reviews = scrape_capterra(args.company)
    elif args.source == "trustradius":
        raw_reviews = scrape_trustradius(args.company)
    else:
        raw_reviews = []

    # Filter by date
    filtered = []
    for r in raw_reviews:
        if r.get("date_parsed"):
            d = dateparser.parse(r["date_parsed"])
            if within_range(d, start, end):
                filtered.append({
                    "title": r.get("title"),
                    "review": r.get("review"),
                    "date": d.strftime("%Y-%m-%d"),
                    "source": r.get("source")
                })

    # Save JSON
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(filtered, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(filtered)} reviews to {args.output}")

if __name__ == "__main__":
    main()
