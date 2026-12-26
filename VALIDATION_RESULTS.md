# CheckEInvoice Validator Baseline Against Official Reference Suites (26 Dec 2026)

Baseline run of `einvoice-eu`'s deterministic 60-rule validator (`validate_einvoice_xml(xml_bytes, profile="auto")`) against all **16 official third-party reference invoices** (10 KoSIT XRechnung 3.0 + 6 CEN/EC EN 16931) and **5 synthetic studio fixtures**.

Reproduce locally:

```powershell
C:\Antigravity\einvoice-eu\api\.venv\Scripts\python.exe scripts/verify_fixtures.py --run-validator
```

---

## Summary

- **Official KoSIT XRechnung 3.0 (`Apache-2.0`, 10 files — 5 UBL + 5 CII):** **10/10 zero FATAL errors** (`8 PASS`, `2 WARN`).
- **Official CEN / European Commission EN 16931 (`EUPL-1.2`, 6 files — 3 UBL + 3 CII):** **5/6 zero FATAL errors** (`5 WARN`, `1 FAIL` — genuine validator parser gap identified below).
- **Synthetic Studio Fixtures (`MIT`, 5 files — 3 valid + 2 invalid):** **5/5 expected verdicts** (`3 PASS`, `2 FAIL`).

---

## Official Fixtures Matrix

| Fixture | Suite / Licence | Syntax | Detected Profile | Verdict | Notes / Validator Gaps Found |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `kosit-xrechnung-3.0/01.01a-INVOICE_ubl.xml` | KoSIT (`Apache-2.0`) | UBL 2.1 | `xrechnung_3_ubl` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.01a-INVOICE_uncefact.xml` | KoSIT (`Apache-2.0`) | CII D16B | `xrechnung_3_cii` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.02a-INVOICE_ubl.xml` | KoSIT (`Apache-2.0`) | UBL 2.1 | `xrechnung_3_ubl` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.02a-INVOICE_uncefact.xml` | KoSIT (`Apache-2.0`) | CII D16B | `xrechnung_3_cii` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.03a-INVOICE_ubl.xml` | KoSIT (`Apache-2.0`) | UBL 2.1 | `xrechnung_3_ubl` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.03a-INVOICE_uncefact.xml` | KoSIT (`Apache-2.0`) | CII D16B | `xrechnung_3_cii` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.04a-INVOICE_ubl.xml` | KoSIT (`Apache-2.0`) | UBL 2.1 | `xrechnung_3_ubl` | **WARN** | `BR-VAT-01` WARN on German Steuernummer `12/345/67890` (`FC` tax registration vs `VA` VAT ID) |
| `kosit-xrechnung-3.0/01.04a-INVOICE_uncefact.xml` | KoSIT (`Apache-2.0`) | CII D16B | `xrechnung_3_cii` | **WARN** | `BR-VAT-01` WARN on German Steuernummer `12/345/67890` (`FC` tax registration vs `VA` VAT ID) |
| `kosit-xrechnung-3.0/01.05a-INVOICE_ubl.xml` | KoSIT (`Apache-2.0`) | UBL 2.1 | `xrechnung_3_ubl` | **PASS** | 0 fatal, 0 warn |
| `kosit-xrechnung-3.0/01.05a-INVOICE_uncefact.xml` | KoSIT (`Apache-2.0`) | CII D16B | `xrechnung_3_cii` | **PASS** | 0 fatal, 0 warn |
| `cen-en16931/ubl/BIS3_Invoice_positive.xml` | CEN/EC (`EUPL-1.2`) | UBL 2.1 | `peppol_bis_3` | **WARN** | Non-IBAN BBAN payment account triggers custom `BR-IBAN-01` WARN (0 fatal) |
| `cen-en16931/ubl/BIS3_Invoice_negativ.xml` | CEN/EC (`EUPL-1.2`) | UBL 2.1 | `peppol_bis_3` | **WARN** | Negative-total invoice; non-IBAN BBAN triggers custom `BR-IBAN-01` WARN (0 fatal) |
| `cen-en16931/ubl/guide-example1.xml` | CEN/EC (`EUPL-1.2`) | UBL 2.1 | `en16931_ubl` | **WARN** | 0 fatal |
| `cen-en16931/cii/CII_business_example_01.xml` | CEN/EC (`EUPL-1.2`) | CII D16B | `facturx_zugferd_en16931` | **FAIL** | **Known validator gap (tracked):** `BR-CO-16` false-positive (`BT-115=801.78` vs `1801.78`) because CII parser does not yet subtract `ram:TotalPrepaidAmount` (`BT-113=1000.00`). |
| `cen-en16931/cii/CII_business_example_02.xml` | CEN/EC (`EUPL-1.2`) | CII D16B | `facturx_zugferd_en16931` | **WARN** | 0 fatal |
| `cen-en16931/cii/CII_example1.xml` | CEN/EC (`EUPL-1.2`) | CII D16B | `facturx_zugferd_en16931` | **WARN** | 0 fatal |

---

## Validator Gaps Uncovered by Official Reference Suite (Tracked for Follow-Up)

1. **CII `TotalPrepaidAmount` (`BT-113`) in `einvoice-eu`:** Causes a false-positive `BR-CO-16` FATAL on `CII_business_example_01.xml` (paid amount `1000.00` not subtracted from `GrandTotalAmount` `1801.78` when verifying `DuePayableAmount` `801.78`).
2. **German Steuernummer (`FC`) vs EU VAT ID (`VA`) in `BR-VAT-01`:** Triggers a non-fatal WARN on KoSIT `01.04a` (`12/345/67890`) which is a valid domestic tax number (`BT-32`), not an EU VAT identifier (`BT-31`).
3. **Custom `BR-IBAN-01` on domestic BBAN accounts:** Non-IBAN domestic accounts (e.g. Swedish BBAN `1234567891234` in `BIS3_Invoice_positive.xml`) trigger a non-fatal IBAN Mod-97 WARN.
