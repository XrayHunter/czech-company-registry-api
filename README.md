# Czech Company Registry API

Unified access to **2.8 million+ Czech companies** from official government registries. Send a company ICO (registration number) and get back a complete profile — business name, address, board members, share capital, trade licenses, VAT status, unreliable payer check with published bank accounts, insolvency proceedings, and industry codes.

**[Subscribe on RapidAPI](https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api)** | **[API Documentation](https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api)**

---

## Data Sources

All data is fetched in real-time from official Czech government registries:

| Source | Data |
|--------|------|
| **ARES** | Central business registry — name, address, legal form, DIC, NACE codes |
| **Commercial Register** | Board members, supervisory board, shares, capital, court file |
| **Trade Register** | Trade licenses, business premises, responsible persons |
| **VAT Register (MFCR)** | VAT payer status, unreliable payer check, published bank accounts |
| **EU VIES** | Cross-border EU VAT validation |
| **Insolvency Register** | Bankruptcy proceedings, court files |

## Features

- **All registries in one call** — no need to query ARES, justice.cz, and MFCR separately
- **Board members** — names, roles, functions, dates of appointment, nationality
- **VAT unreliable payer check** — critical for Czech B2B invoicing (mandatory by law)
- **Published bank accounts** — verify payment details before sending money
- **Insolvency screening** — check if a business partner is in bankruptcy
- **EU VIES validation** — verify VAT numbers across the EU
- **Trade licenses** — active, suspended, closed with business premises
- **Share capital & shares** — amount, type, form, count, nominal value
- **ICO auto-padding** — accepts "177041" and pads to "00177041"
- **Fast** — parallel queries to 4 registries, response in under 2 seconds

## Quick Start

### 1. Get your API key

Sign up at [RapidAPI](https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api) and subscribe (free tier: 100 requests/month).

### 2. Make your first request

**Python:**
```python
import requests

headers = {
    "X-RapidAPI-Key": "YOUR_API_KEY",
    "X-RapidAPI-Host": "czech-company-registry-api.p.rapidapi.com"
}

# Look up Seznam.cz by ICO
response = requests.get(
    "https://czech-company-registry-api.p.rapidapi.com/company/26168685",
    headers=headers
)

company = response.json()
print(f"{company['name']} ({company['legal_form']['name']})")
print(f"Address: {company['address']['full_text']}")
print(f"VAT payer: {company['is_vat_payer']}")
print(f"Board: {len(company['board_members'])} members")
print(f"Insolvency: {company['insolvency']['has_insolvency']}")
```

**JavaScript:**
```javascript
const response = await fetch(
  'https://czech-company-registry-api.p.rapidapi.com/company/26168685',
  {
    headers: {
      'X-RapidAPI-Key': 'YOUR_API_KEY',
      'X-RapidAPI-Host': 'czech-company-registry-api.p.rapidapi.com'
    }
  }
);
const company = await response.json();
console.log(`${company.name} (${company.legal_form.name})`);
console.log(`VAT: ${company.is_vat_payer} | Board: ${company.board_members.length}`);
```

**cURL:**
```bash
curl "https://czech-company-registry-api.p.rapidapi.com/company/26168685" \
  -H "X-RapidAPI-Key: YOUR_API_KEY" \
  -H "X-RapidAPI-Host: czech-company-registry-api.p.rapidapi.com"
```

---

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/company/{ico}` | Unified company profile (4 registries in parallel) |
| GET | `/company/search?name=` | Search companies by name |
| GET | `/company/{ico}/people` | Board members, supervisory board, shareholders |
| GET | `/company/{ico}/trades` | Trade licenses with premises |
| GET | `/company/{ico}/vat` | VAT status, unreliable payer, bank accounts, VIES |
| GET | `/company/{ico}/insolvency` | Insolvency proceedings |
| GET | `/health` | Health check |

---

## What's in a Company Profile?

A single `GET /company/{ico}` call returns:

```
Company:       Seznam.cz, a.s.
ICO:           26168685
DIC:           CZ26168685
Legal form:    Akciova spolecnost (121)
Address:       Radlicka 3294/10, Smichov, 15000 Praha 5
Established:   2000-04-05
Active:        true
VAT payer:     true
Court file:    B 6493/MSPH

Board members: 4
  - Ing. Pavel Zima (predseda spravni rady, since 2025-12-22)
  - Mgr. Matej Husek (clen spravni rady)
  - Ing. Ondrej Krisica (clen spravni rady)
  - Pavel Kolar (clen spravni rady)

Share capital:  2,604,000 CZK (100% paid up)
Shares:         2,343 registered shares at 1,000 CZK each

Trade licenses: 2 active, 11 closed (13 total)
NACE codes:     10 industry codes (primary: 63910)
Insolvency:     none
```

---

## Use Cases

| Use case | Endpoints |
|----------|-----------|
| **KYC/AML compliance** | `/company/{ico}` + `/company/{ico}/vat` + `/company/{ico}/insolvency` |
| **Invoice validation** | `/company/{ico}` (auto-fill) + `/company/{ico}/vat` (verify bank account) |
| **CRM enrichment** | `/company/{ico}` (name, address, board, industry) |
| **Due diligence** | `/company/{ico}/people` + `/company/{ico}/trades` + `/company/{ico}/insolvency` |
| **Credit scoring** | `/company/{ico}` (age, capital, trades) + `/company/{ico}/insolvency` |
| **E-commerce B2B** | `/company/search` (lookup) + `/company/{ico}/vat` (verify) |

---

## Examples

Check out the [`examples/`](./examples) directory for complete, runnable scripts:

| File | Description |
|------|-------------|
| [`company_lookup.py`](./examples/company_lookup.py) | Look up company by ICO — full profile |
| [`verify_partner.py`](./examples/verify_partner.py) | KYC check: company + VAT + insolvency |
| [`board_members.py`](./examples/board_members.py) | Get current and historical board members |
| [`vat_check.py`](./examples/vat_check.py) | VAT payer check with bank accounts |
| [`search_companies.py`](./examples/search_companies.py) | Search by name with filters |
| [`company_lookup.js`](./examples/company_lookup.js) | JavaScript/Node.js example |

---

## Legal Form Codes

| Code | Czech | English |
|------|-------|---------|
| 101 | Fyzicka osoba podnikajici | Sole trader |
| 112 | Spolecnost s rucenim omezenym | LLC (s.r.o.) |
| 121 | Akciova spolecnost | Joint-stock company (a.s.) |
| 205 | Druzstvo | Cooperative |
| 301 | Statni podnik | State enterprise |
| 706 | Spolek | Association |

---

## VAT Unreliable Payer — Why It Matters

Czech law (Section 109a of the VAT Act) requires businesses to verify their partners' VAT reliability before paying invoices. If you pay to an unverified bank account of an "unreliable payer" (nespolehlivy platce), **you become jointly liable for their unpaid VAT**.

The `/company/{ico}/vat` endpoint lets you verify everything in one call:
- Is the company a VAT payer?
- Is it flagged as unreliable?
- What are the published (approved) bank accounts?

---

## Pricing

| Plan | Price | Requests/month |
|------|-------|----------------|
| Free | $0 | 100 |
| Basic | $19.99 | 5,000 |
| Pro | $49.99 | 25,000 |
| Ultra | $99.99 | 100,000 |

**[Subscribe on RapidAPI](https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api)**

---

## Notes

- **ICO** = Czech company registration number (8 digits, zero-padded). API accepts 1-8 digits.
- **DIC** = Czech tax ID. Always "CZ" + ICO for companies.
- Data is sourced from ARES (500 req/min limit), MFCR VAT service, and EU VIES.
- Company profiles cached 6 hours. VAT cached 24 hours. Insolvency cached 1 hour.
- ARES search limited to 1,000 total results — use specific queries.

---

## Related

- **[Sreality.cz Czech Reality API](https://rapidapi.com/XrayHunter-F8lHMI9me/api/sreality-cz-czech-reality-api1)** — Czech real estate data | **[GitHub](https://github.com/XrayHunter/sreality-cz-czech-reality-api)**
- **[Sauto.cz Czech Cars API](https://rapidapi.com/XrayHunter-F8lHMI9me/api/sauto-cz-czech-cars-api)** — Czech vehicle listings | **[GitHub](https://github.com/XrayHunter/sauto-cz-czech-cars-api)**

## License

MIT
