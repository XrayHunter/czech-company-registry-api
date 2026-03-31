"""
Get board members — current and historical — from the Commercial Register.

Usage:
    pip install requests
    python board_members.py

Get your API key at: https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api
"""

import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "https://czech-company-registry-api.p.rapidapi.com"
HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "czech-company-registry-api.p.rapidapi.com",
}


def main():
    ico = "27082440"  # Alza.cz

    # Current members
    resp = requests.get(f"{BASE_URL}/company/{ico}/people", headers=HEADERS)
    current = resp.json()

    print(f"Alza.cz — Current board ({len(current)} members):\n")
    for p in current:
        name = f"{p.get('title_before', '') or ''} {p['first_name']} {p['last_name']} {p.get('title_after', '') or ''}".strip()
        print(f"  {name}")
        print(f"    Organ:       {p['organ_name']}")
        print(f"    Function:    {p['function']}")
        print(f"    Since:       {p['membership_since']}")
        print(f"    Born:        {p['date_of_birth']}")
        print(f"    Nationality: {p['nationality']}")
        print()

    # Full history
    resp = requests.get(
        f"{BASE_URL}/company/{ico}/people",
        headers=HEADERS,
        params={"current_only": "false"},
    )
    all_people = resp.json()
    historical = [p for p in all_people if not p["is_current"]]

    print(f"\nHistorical members: {len(historical)}")
    for p in historical[:5]:
        name = f"{p['first_name']} {p['last_name']}"
        print(f"  {name} | {p['function'] or p['role']} | {p['membership_since']} - {p['membership_until']}")


if __name__ == "__main__":
    main()
