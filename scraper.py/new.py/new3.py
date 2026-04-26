import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time

import json
import pandas as pd

BASE_URL = "https://www.tradeindia.com/seller/agriculture/rice/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
}

def scrape_page(url):
    response = requests.get(url, headers=headers)
    print(f"Status: {response.status_code} | URL: {url}")
    soup = BeautifulSoup(response.text, "html.parser")
    return soup

def extract_spec_value(specs_div, label):
    """Extract value for a given spec label like Style, Color, etc."""
    for p in specs_div.find_all("p", class_="d-flex"):
        title_span = p.find("span", class_=lambda c: c and "spec-title" in c)
        value_span = p.find("span", class_=lambda c: c and "spec-value" in c)
        if title_span and value_span:
            if label.lower() in title_span.get_text(strip=True).lower():
                return value_span.get_text(strip=True)
    return ""

def parse_listings(soup):
    products = []

    # Each product card
    cards = soup.find_all("div", class_="product-details")
    print(f"  Found {len(cards)} product cards")

    for card in cards:
        try:
            # ── Product Name ─────────────────────────────────────
            name_tag = card.find("h2", class_=lambda c: c and "h2-title" in c)
            name = name_tag.get_text(strip=True) if name_tag else ""

            # ── Price ─────────────────────────────────────────────
            price_tag = card.find("div", class_=lambda c: c and "align-items-center" in c)
            price = price_tag.get_text(strip=True) if price_tag else ""
            # Clean price text
            price = price.replace("Get Best Quote", "").strip()

            # ── Company Info (right-cnt) ──────────────────────────
            right_cnt = card.find("div", class_="right-cnt")
            company, location, business_type, established = "", "", "", ""
            if right_cnt:
                company_tag = right_cnt.find("h2", class_=lambda c: c and "cafqiL" in c) \
                              or right_cnt.find("h2")
                company = company_tag.get_text(strip=True) if company_tag else ""

                # All text lines inside right-cnt
                texts = [t.strip() for t in right_cnt.stripped_strings]
                for t in texts:
                    if t.startswith("Business Type"):
                        business_type = t.replace("Business Type:", "").replace("Business Type", "").strip(" |")
                    elif t.startswith("Established In"):
                        established = t.replace("Established In:", "").replace("Established In", "").strip()

                # Location is usually just a plain text line (city name)
                loc_tag = right_cnt.find("p")
                if loc_tag:
                    location = loc_tag.get_text(strip=True)

            # ── Product Specifications ────────────────────────────
            specs_div = card.find("div", class_="product-specifications")
            
            moq              = extract_spec_value(specs_div, "MOQ")              if specs_div else ""
            color            = extract_spec_value(specs_div, "Color")            if specs_div else ""
            prod_type        = extract_spec_value(specs_div, "Type")             if specs_div else ""
            cultivation_type = extract_spec_value(specs_div, "Cultivation Type") if specs_div else ""
            style            = extract_spec_value(specs_div, "Style")            if specs_div else ""
            variety          = extract_spec_value(specs_div, "Variety")          if specs_div else ""
            dried            = extract_spec_value(specs_div, "Dried")            if specs_div else ""

            products.append({
                "Product Name"    : name,
                "Price"           : price,
                "Company"         : company,
                "Location"        : location,
                "Business Type"   : business_type,
                "Established In"  : established,
                "MOQ"             : moq,
                "Color"           : color,
                "Type"            : prod_type,
                "Cultivation Type": cultivation_type,
                "Style"           : style,
                "Variety"         : variety,
                "Dried"           : dried,
            })

        except Exception as e:
            print(f"  Error parsing card: {e}")
            continue

    return products

# ── Main Scraper (multi-page) ─────────────────────────────────────────────────
all_products = []
total_pages  = 5   # Change this to scrape more pages

for page in range(1, total_pages + 1):
    url = BASE_URL if page == 1 else f"{BASE_URL}?page={page}"
    print(f"\nScraping Page {page}...")
    soup = scrape_page(url)
    page_data = parse_listings(soup)
    all_products.extend(page_data)
    time.sleep(2)   # polite delay between requests

print(f"\nTotal products scraped: {len(all_products)}")

# ── JSON ──────────────────────────────────────────────────────────────────────
with open("tradeindia_rice.json", "w", encoding="utf-8") as f:
    json.dump(all_products, f, indent=4, ensure_ascii=False)
print("JSON saved → tradeindia_rice.json")

# ── DataFrame ─────────────────────────────────────────────────────────────────
df = pd.DataFrame(all_products)
print(df)
