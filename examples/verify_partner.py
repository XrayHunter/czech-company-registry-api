"""
KYC/AML verification: check company profile + VAT status + insolvency.
Use before doing business with a Czech company.

Usage:
    pip install requests
    python verify_partner.py

Get your API key at: https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api
"""

import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "https://czech-company-registry-api.p.rapidapi.com"
HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "czech-company-registry-api.p.rapidapi.com",
}


def verify_company(ico: str):
    """Run a full KYC check on a Czech company."""
    print(f"\n{'='*60}")
    print(f"  KYC VERIFICATION: ICO {ico}")
    print(f"{'='*60}")

    # 1. Company profile
    company = requests.get(f"{BASE_URL}/company/{ico}", headers=HEADERS).json()
    print(f"\n  Company:     {company['name']}")
    print(f"  Legal form:  {company['legal_form']['name']}")
    print(f"  Active:      {company['is_active']}")
    print(f"  Established: {company['date_established']}")

    risks = []
    if not company["is_active"]:
        risks.append("COMPANY IS DISSOLVED")
    if company["insolvency"]["has_insolvency"]:
        risks.append("INSOLVENCY PROCEEDINGS DETECTED")

    # 2. VAT check
    vat = requests.get(f"{BASE_URL}/company/{ico}/vat", headers=HEADERS).json()
    print(f"\n  VAT payer:       {vat['is_vat_payer']}")
    print(f"  Unreliable:      {vat['unreliable_payer']}")
    print(f"  Bank accounts:   {len(vat['bank_accounts'])}")
    print(f"  VIES valid:      {vat['vies_valid']}")

    if vat.get("unreliable_payer"):
        risks.append("UNRELIABLE VAT PAYER — joint VAT liability risk!")

    if vat["bank_accounts"]:
        print(f"\n  Published bank accounts:")
        for acc in vat["bank_accounts"]:
            if acc.get("iban"):
                print(f"    IBAN: {acc['iban']}")
            else:
                print(f"    {acc['account_number']}/{acc['bank_code']}")

    # 3. Insolvency check
    insolvency = requests.get(f"{BASE_URL}/company/{ico}/insolvency", headers=HEADERS).json()
    print(f"\n  Insolvency:      {insolvency['has_insolvency']}")
    if insolvency["proceedings"]:
        for p in insolvency["proceedings"]:
            print(f"    - {p['type']} | {p['court']} | {p['court_file']}")
            risks.append(f"INSOLVENCY: {p['type']}")

    # 4. Verdict
    print(f"\n  {'='*50}")
    if risks:
        print(f"  RESULT: RISK DETECTED")
        for r in risks:
            print(f"    WARNING: {r}")
    else:
        print(f"  RESULT: SAFE — no risks detected")
    print(f"  {'='*50}")


def main():
    verify_company("26168685")  # Seznam.cz
    verify_company("27082440")  # Alza.cz


if __name__ == "__main__":
    main()
