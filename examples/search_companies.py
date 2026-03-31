"""
Search Czech companies by name with optional legal form filter.

Usage:
    pip install requests
    python search_companies.py

Get your API key at: https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api
"""

import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "https://czech-company-registry-api.p.rapidapi.com"
HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "czech-company-registry-api.p.rapidapi.com",
}


def search(name: str, legal_form: str = None, per_page: int = 10):
    params = {"name": name, "per_page": per_page}
    if legal_form:
        params["legal_form"] = legal_form

    resp = requests.get(f"{BASE_URL}/company/search", headers=HEADERS, params=params)
    return resp.json()


def main():
    # Search all companies named "Skoda"
    print("=== Search: Skoda (all types) ===")
    data = search("Skoda", per_page=5)
    print(f"Total: {data['total_count']}\n")
    for r in data["results"]:
        vat = "VAT" if r["is_vat_payer"] else ""
        print(f"  {r['ico']} | {r['name']}")
        print(f"    {r['legal_form']['name']} | Active: {r['is_active']} {vat}")
        if r.get("address"):
            print(f"    {r['address']['full_text']}")
        print()

    # Search only joint-stock companies (a.s.)
    print("\n=== Search: Skoda (only a.s., code 121) ===")
    data = search("Skoda", legal_form="121", per_page=5)
    print(f"Total a.s.: {data['total_count']}\n")
    for r in data["results"]:
        print(f"  {r['ico']} | {r['name']}")


if __name__ == "__main__":
    main()
