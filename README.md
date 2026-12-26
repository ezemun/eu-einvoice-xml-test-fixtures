# EU E-Invoice XML Test Fixtures (EN 16931 / XRechnung 3.0 / Peppol BIS 3.0)

Official reference test invoices (verified open licences) alongside clearly labelled synthetic studio XML fixtures for developers, ERP integrators, and accounting teams testing **EN 16931**, **German XRechnung 3.0**, **UN/CEFACT CII**, and **Peppol BIS Billing 3.0** pipelines.

> **Test any XML or ZUGFeRD/Factur-X PDF online (zero storage, EU-hosted):**
> [CheckEInvoice.com — Free EN 16931, XRechnung & Peppol Validator](https://checkeinvoice.com/validator)

---

## 1. Official Reference Fixtures (Verified Open Licences)

All official reference XML files are verbatim upstream copies pinned by tag/commit SHA and SHA-256 checksum. See [`PROVENANCE.md`](PROVENANCE.md) for the full licence audit (including why OpenPeppol and FNFE-MPE packages were excluded) and [`VALIDATION_RESULTS.md`](VALIDATION_RESULTS.md) for the CheckEInvoice baseline run.

| Directory | Official Source | Pinned Version | Licence | Coverage |
| :--- | :--- | :--- | :---: | :--- |
| [`fixtures/official/kosit-xrechnung-3.0/`](fixtures/official/kosit-xrechnung-3.0/) | KoSIT (`itplr-kosit/xrechnung-testsuite`) | `v2026-08-31` (`44c3905`) | **Apache-2.0** | 10 standard business cases (`01.01a`–`01.05a`, UBL 2.1 + UN/CEFACT CII) |
| [`fixtures/official/cen-en16931/`](fixtures/official/cen-en16931/) | European Commission / CEN (`ConnectingEurope/eInvoicing-EN16931`) | `master` (`07682d7`) | **EUPL-1.2** | 6 official examples (Peppol BIS 3.0 UBL positive/negative, EN 16931 UBL guide, CII business examples) |

---

## 2. Synthetic Studio Fixtures (MIT License)

The fixtures below are **100% synthetic studio-authored examples** using fictional companies, dummy VAT IDs, and test IBANs (not official standards body files):

| File | Profile & Syntax | Expected Verdict | Rules Exercised |
| :--- | :--- | :---: | :--- |
| [`fixtures/valid/peppol-bis-3.0-belgium-ubl.xml`](fixtures/valid/peppol-bis-3.0-belgium-ubl.xml) | Peppol BIS Billing 3.0 (UBL 2.1, BE) | **PASS** | EAS `0208` (KBO), 21% VAT, Mod-97 SEPA IBAN |
| [`fixtures/valid/xrechnung-3.0-germany-ubl.xml`](fixtures/valid/xrechnung-3.0-germany-ubl.xml) | XRechnung 3.0 (UBL 2.1, DE) | **PASS** | `BR-DE-01` Leitweg-ID (`BT-10`), 19% VAT, DE IBAN |
| [`fixtures/valid/eu-reverse-charge-0pct-peppol-ubl.xml`](fixtures/valid/eu-reverse-charge-0pct-peppol-ubl.xml) | Peppol BIS Billing 3.0 (UBL 2.1, IE→DE) | **PASS** | EAS `9935` (IE VAT) → `9930` (DE VAT), Category `AE` (0% EU Reverse Charge) |
| [`fixtures/invalid/fail-xrechnung-br-co-15-br-de-01-iban.xml`](fixtures/invalid/fail-xrechnung-br-co-15-br-de-01-iban.xml) | XRechnung 3.0 (UBL 2.1, DE) | **FAIL** | [`BR-CO-15`](https://checkeinvoice.com/rules/BR-CO-15), [`BR-S-08`](https://checkeinvoice.com/rules/BR-S-08), [`BR-DE-01`](https://checkeinvoice.com/rules/BR-DE-01), plus CheckEInvoice custom Mod-97 SEPA IBAN check (`BR-IBAN-01`, non-CEN rule ID) |
| [`fixtures/invalid/fail-peppol-missing-endpoint-r001.xml`](fixtures/invalid/fail-peppol-missing-endpoint-r001.xml) | Peppol BIS Billing 3.0 (UBL 2.1) | **FAIL** | [`PEPPOL-EN16931-R001`](https://checkeinvoice.com/rules/PEPPOL-EN16931-R001), [`BR-CO-10`](https://checkeinvoice.com/rules/BR-CO-10) |

---

## 3. Verification Script

Verify XML well-formedness, licence files, and SHA-256 checksums of all official fixtures:

```bash
python scripts/verify_fixtures.py
```

---

## 4. Licences

- **Synthetic fixtures & scripts (`fixtures/valid/`, `fixtures/invalid/`, `scripts/`):** MIT License ([`LICENSE`](LICENSE)) — maintained by [Toby Jasper](https://checkeinvoice.com).
- **Official KoSIT fixtures (`fixtures/official/kosit-xrechnung-3.0/`):** Apache License 2.0 ([`LICENSE-APACHE-2.0.txt`](fixtures/official/kosit-xrechnung-3.0/LICENSE-APACHE-2.0.txt)).
- **Official CEN / European Commission fixtures (`fixtures/official/cen-en16931/`):** European Union Public Licence v1.2 ([`LICENSE-EUPL-1.2.txt`](fixtures/official/cen-en16931/LICENSE-EUPL-1.2.txt)).
