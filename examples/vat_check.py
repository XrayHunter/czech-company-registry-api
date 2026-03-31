"""
Check VAT payer status, unreliable payer flag, and published bank accounts.
Critical for Czech B2B invoicing — see Section 109a of the VAT Act.

Usage:
    pip install requests
    python vat_check.py

Get your API key at: https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api
"""

import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "https://czech-company-registry-api.p.rapidapi.com"
HEADERS = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "czech-company-registry-api.p.rapidapi.com",
}


def check_vat(ico: str):
    resp = requests.get(f"{BASE_URL}/company/{ico}/vat", headers=HEADERS)
    vat = resp.json()

    print(f"\nVAT Check for ICO {ico}:")
    print(f"  VAT payer:       {vat['is_vat_payer']}")
    print(f"  DIC:             {vat['dic']}")
    print(f"  Unreliable:      {vat['unreliable_payer']}")
    print(f"  Tax office:      {vat['tax_office_code']}")
    print(f"  VIES valid:      {vat['vies_valid']}")
    print(f"  VIES name:       {vat['vies_name']}")

    if vat["bank_accounts"]:
        print(f"\n  Published bank accounts ({len(vat['bank_accounts'])}):")
        for acc in vat["bank_accounts"]:
            if acc.get("iban"):
                print(f"    IBAN: {acc['iban']}")
            elif acc.get("account_number"):
                print(f"    {acc['account_number']}/{acc['bank_code']}")

    # Safety check
    if vat.get("unreliable_payer"):
        print("\n  *** WARNING: This company is flagged as an UNRELIABLE VAT PAYER! ***")
        print("  *** You may be jointly liable for their unpaid VAT (§109a). ***")
    elif vat["is_vat_payer"] and vat["unreliable_payer"] is False:
        print("\n  OK: Reliable VAT payer, safe to pay to published accounts.")


def main():
    check_vat("26168685")  # Seznam.cz
    check_vat("27082440")  # Alza.cz


if __name__ == "__main__":
    main()
