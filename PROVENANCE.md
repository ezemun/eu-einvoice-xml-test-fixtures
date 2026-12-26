# Official Test Fixture Provenance & Licence Audit (G-18)

Every fixture in this repository is strictly separated by origin and licence so downstream CI pipelines and legal reviewers can trace provenance down to the exact upstream release/commit SHA and file SHA-256 digest.

---

## 1. Directory Licence Boundaries

| Directory | Origin | Licence (SPDX) | Upstream Pinned Reference |
| :--- | :--- | :---: | :--- |
| `fixtures/valid/`, `fixtures/invalid/` | Synthetic studio fixtures authored by Toby Jasper Consultancy Limited | `MIT` (root `LICENSE`) | Studio-authored (`README.md`) |
| `fixtures/official/kosit-xrechnung-3.0/` | **KoSIT** (*Koordinierungsstelle für IT-Standards*) — official German XRechnung 3.0 standard business cases (UBL 2.1 + UN/CEFACT CII) | **`Apache-2.0`** (`LICENSE-APACHE-2.0.txt`) | `https://github.com/itplr-kosit/xrechnung-testsuite` · tag **`v2026-08-31`** · commit `44c3905c69ca236aa3b94c04be1b7e9bd066ba03` |
| `fixtures/official/cen-en16931/` | **European Commission / CEN** (`ConnectingEurope/eInvoicing-EN16931`) — official EN 16931 & Peppol BIS 3.0 reference examples (UBL 2.1 + UN/CEFACT CII) | **`EUPL-1.2`** (`LICENSE-EUPL-1.2.txt`) | `https://github.com/ConnectingEurope/eInvoicing-EN16931` · branch `master` · commit `07682d7185214989c903923664ae5cf233b4cf31` |

All files under `fixtures/official/` are **verbatim, unmodified** copies of the upstream official test XML files, accompanied by their verbatim upstream licence text.

---

## 2. Excluded Official Sources (Licence Audit — Checked 26 Dec 2026)

To avoid redistributing third-party files without a clear open-source grant, the following sources were audited and **intentionally excluded**:

1. **`OpenPEPPOL/peppol-bis-invoice-3`** (`https://github.com/OpenPEPPOL/peppol-bis-invoice-3`)
   - **Licence Check Result:** **EXCLUDED** — GitHub `/license` returns HTTP 404 (no `LICENSE` file in repository root) and neither `README.adoc` nor `guide/shared/` grants an open-source redistribution licence for `rules/examples/*.xml`.
   - **Alternative Used:** Official Peppol BIS Billing 3.0 UBL examples (`BIS3_Invoice_positive.xml`, `BIS3_Invoice_negativ.xml`) are sourced instead from the **EUPL-1.2**-licensed European Commission repository `ConnectingEurope/eInvoicing-EN16931`.
2. **FNFE-MPE / FeRD Factur-X & ZUGFeRD Specification Packages**
   - **Licence Check Result:** **EXCLUDED** — Official FNFE-MPE / FeRD specification downloads are distributed under public standardization terms without an explicit OSI-approved redistribution licence for vendoring sample archives into third-party Git repositories.
   - **Alternative Used:** Official EN 16931 UN/CEFACT CII reference invoices (`*_uncefact.xml`, `CII_business_example_*.xml`, `CII_example1.xml`) are sourced from **KoSIT (`Apache-2.0`)** and **CEN / European Commission (`EUPL-1.2`)**.

---

## 3. Machine-Readable Checksum Manifest

Exact file paths, upstream relative source paths, byte sizes, and SHA-256 digests for all 16 official XML fixtures are recorded in [`fixtures/official/manifest.json`](fixtures/official/manifest.json) and verified automatically by [`scripts/verify_fixtures.py`](scripts/verify_fixtures.py).
