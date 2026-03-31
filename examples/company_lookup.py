"""
Look up a Czech company by ICO — get full profile with board, capital, trades.

Usage:
    pip install requests
    python company_lookup.py

Get your API key at: https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api
"""

import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "https://czech-company-registry-api.p.rapidapi.com"
HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "czech-company-registry-api.p.rapidapi.com",
}


def lookup(ico: str) -> dict:
    resp = requests.get(f"{BASE_URL}/company/{ico}", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()


def main():
    companies = [
        ("26168685", "Seznam.cz"),
        ("27082440", "Alza.cz"),
        ("00177041", "Skoda Auto"),
    ]

    for ico, label in companies:
        d = lookup(ico)
        print(f"\n{'='*60}")
        print(f"  {d['name']} (ICO: {d['ico']})")
        print(f"{'='*60}")
        print(f"  Legal form:    {d['legal_form']['name']}")
        print(f"  Address:       {d['address']['full_text']}")
        print(f"  DIC:           {d['dic']}")
        print(f"  Established:   {d['date_established']}")
        print(f"  Active:        {d['is_active']}")
        print(f"  VAT payer:     {d['is_vat_payer']}")
        print(f"  Court file:    {d['court_file']}")

        if d.get("share_capital"):
            sc = d["share_capital"]
            print(f"  Capital:       {sc['amount']:,.0f} {sc['currency']} ({sc['paid_up']}% paid)")

        print(f"  Board:         {len(d['board_members'])} members")
        for m in d["board_members"][:3]:
            print(f"    - {m['name']} ({m.get('function', m.get('role', ''))})")

        tl = d.get("trade_licenses")
        if tl:
            print(f"  Trades:        {tl['active']} active / {tl['total']} total")

        print(f"  Insolvency:    {d['insolvency']['has_insolvency']}")
        print(f"  NACE codes:    {len(d['nace_codes'])}")


if __name__ == "__main__":
    main()
