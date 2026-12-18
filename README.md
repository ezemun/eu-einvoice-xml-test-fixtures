# EU E-Invoice XML Test Fixtures (EN 16931 / XRechnung 3.0 / Peppol BIS 3.0)

Clean, 100% synthetic XML test fixtures for developers, ERP integrators, and accounting teams building or testing **EN 16931**, **German XRechnung 3.0**, **ZUGFeRD 2.2 / Factur-X**, and **Peppol BIS Billing 3.0** pipelines.

Every fixture uses fictional company names, dummy VAT IDs, and test IBANs — safe to commit in CI/CD test suites.

> **Test any XML or ZUGFeRD/Factur-X PDF online (zero storage, EU-hosted):**
> [CheckEInvoice.com — Free EN 16931, XRechnung & Peppol Validator](https://checkeinvoice.com/validator)

---

## Fixture Matrix

| File | Profile & Syntax | Expected Verdict | Rules Exercised |
| :--- | :--- | :---: | :--- |
| [`fixtures/valid/peppol-bis-3.0-belgium-ubl.xml`](fixtures/valid/peppol-bis-3.0-belgium-ubl.xml) | Peppol BIS Billing 3.0 (UBL 2.1, BE) | **PASS** | EAS `0208` (KBO), 21% VAT, Mod-97 SEPA IBAN |
| [`fixtures/valid/xrechnung-3.0-germany-ubl.xml`](fixtures/valid/xrechnung-3.0-germany-ubl.xml) | XRechnung 3.0 (UBL 2.1, DE) | **PASS** | `BR-DE-01` Leitweg-ID (`BT-10`), 19% VAT, DE IBAN |
| [`fixtures/valid/eu-reverse-charge-0pct-peppol-ubl.xml`](fixtures/valid/eu-reverse-charge-0pct-peppol-ubl.xml) | Peppol BIS Billing 3.0 (UBL 2.1, IE→DE) | **PASS** | Category `AE` (0% EU Reverse Charge), cross-border VAT IDs |
| [`fixtures/invalid/fail-xrechnung-br-co-15-br-de-01-iban.xml`](fixtures/invalid/fail-xrechnung-br-co-15-br-de-01-iban.xml) | XRechnung 3.0 (UBL 2.1, DE) | **FAIL** | [`BR-CO-15`](https://checkeinvoice.com/rules/BR-CO-15), [`BR-S-08`](https://checkeinvoice.com/rules/BR-S-08), [`BR-DE-01`](https://checkeinvoice.com/rules/BR-DE-01), `BR-IBAN-01` |
| [`fixtures/invalid/fail-peppol-missing-endpoint-r001.xml`](fixtures/invalid/fail-peppol-missing-endpoint-r001.xml) | Peppol BIS Billing 3.0 (UBL 2.1) | **FAIL** | [`PEPPOL-EN16931-R001`](https://checkeinvoice.com/rules/PEPPOL-EN16931-R001), [`BR-CO-10`](https://checkeinvoice.com/rules/BR-CO-10) |

---

## Quick Usage

1. **Browser validation (zero setup):** Drag any file from `fixtures/` into [checkeinvoice.com/validator](https://checkeinvoice.com/validator) to inspect the rule-by-rule EN 16931 breakdown and plain-English / German / French fix hints.
2. **CSV / Spreadsheet conversion:** Need to generate compliant UBL 2.1 or CII XML from Excel/CSV? Try [checkeinvoice.com/converter](https://checkeinvoice.com/converter).
3. **2026–2030 EU Mandate Timelines:** Check country-by-country deadlines for [Germany](https://checkeinvoice.com/mandates/germany), [Belgium](https://checkeinvoice.com/mandates/belgium), [France](https://checkeinvoice.com/mandates/france), [Poland](https://checkeinvoice.com/mandates/poland), and [Ireland](https://checkeinvoice.com/mandates/ireland).

---

## Common EN 16931 Rule References

- [`BR-CO-10`](https://checkeinvoice.com/rules/BR-CO-10) — Sum of invoice line net amounts must equal `BT-106` (`LineExtensionAmount`).
- [`BR-CO-15`](https://checkeinvoice.com/rules/BR-CO-15) — Invoice total with VAT (`BT-112`) must equal `BT-109 + BT-110`.
- [`BR-S-08`](https://checkeinvoice.com/rules/BR-S-08) — VAT category taxable amount must equal the sum of matching line net amounts.
- [`BR-DE-01`](https://checkeinvoice.com/rules/BR-DE-01) — German XRechnung requires `BT-10` (`BuyerReference` / Leitweg-ID).
- [`PEPPOL-EN16931-R001`](https://checkeinvoice.com/rules/PEPPOL-EN16931-R001) — Peppol BIS 3.0 requires valid electronic addresses (`EndpointID` + EAS `schemeID`).

---

## License

MIT License — maintained by [Toby Jasper](https://checkeinvoice.com).
