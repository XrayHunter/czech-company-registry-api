/**
 * Look up a Czech company by ICO (Node.js example).
 *
 * Usage:
 *   npm install axios
 *   node company_lookup.js
 *
 * Get your API key at: https://rapidapi.com/XrayHunter-F8lHMI9me/api/czech-company-registry-api
 */

const axios = require('axios');

const API_KEY = 'YOUR_API_KEY';
const BASE_URL = 'https://czech-company-registry-api.p.rapidapi.com';
const HEADERS = {
    'X-RapidAPI-Key': API_KEY,
    'X-RapidAPI-Host': 'czech-company-registry-api.p.rapidapi.com',
};

async function main() {
    // 1. Look up company
    const { data: company } = await axios.get(`${BASE_URL}/company/26168685`, { headers: HEADERS });

    console.log(`${company.name} (${company.legal_form.name})`);
    console.log(`ICO: ${company.ico} | DIC: ${company.dic}`);
    console.log(`Address: ${company.address.full_text}`);
    console.log(`Active: ${company.is_active} | VAT: ${company.is_vat_payer}`);
    console.log(`Board: ${company.board_members.length} members`);
    company.board_members.forEach(m => {
        console.log(`  - ${m.name} (${m.function || m.role})`);
    });

    if (company.share_capital) {
        console.log(`Capital: ${company.share_capital.amount.toLocaleString()} ${company.share_capital.currency}`);
    }

    // 2. Check VAT
    console.log('\n--- VAT Check ---');
    const { data: vat } = await axios.get(`${BASE_URL}/company/26168685/vat`, { headers: HEADERS });
    console.log(`Unreliable payer: ${vat.unreliable_payer}`);
    console.log(`Bank accounts: ${vat.bank_accounts.length}`);
    console.log(`VIES valid: ${vat.vies_valid}`);

    // 3. Insolvency
    console.log('\n--- Insolvency ---');
    const { data: ins } = await axios.get(`${BASE_URL}/company/26168685/insolvency`, { headers: HEADERS });
    console.log(`Has insolvency: ${ins.has_insolvency}`);

    // Verdict
    const safe = company.is_active && !company.insolvency.has_insolvency && !vat.unreliable_payer;
    console.log(`\nVerdict: ${safe ? 'SAFE' : 'RISK DETECTED'}`);
}

main().catch(console.error);
