"""Verify official fixture SHA-256 integrity, licence files, and XML well-formedness (G-18)."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
OFFICIAL = ROOT / "fixtures" / "official"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-validator", action="store_true", help="Also run einvoice-eu validator if available")
    args = parser.parse_args()

    manifest = json.loads((OFFICIAL / "manifest.json").read_text(encoding="utf-8"))

    # 1. Verify verbatim upstream licence files are present and non-empty
    for lic in (
        OFFICIAL / "kosit-xrechnung-3.0" / "LICENSE-APACHE-2.0.txt",
        OFFICIAL / "cen-en16931" / "LICENSE-EUPL-1.2.txt",
    ):
        assert lic.is_file() and lic.stat().st_size > 1000, f"Missing or truncated licence file: {lic}"

    # 2. Verify SHA-256 digests and XML well-formedness of every official fixture
    official_count = 0
    for suite_key in ("kosit", "cen"):
        for entry in manifest[suite_key]["files"]:
            fp = ROOT / entry["path"]
            raw = fp.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            assert digest == entry["sha256"], f"SHA-256 mismatch on {entry['path']}"
            ET.fromstring(raw)
            official_count += 1

    # 3. Verify synthetic fixtures parse cleanly and Irish reverse-charge uses EAS 9935 (IE:VAT)
    ie_rev = (ROOT / "fixtures" / "valid" / "eu-reverse-charge-0pct-peppol-ubl.xml").read_text(encoding="utf-8")
    assert 'schemeID="9935">IE3668997OH<' in ie_rev, "Irish supplier EndpointID must use EAS 9935"
    for p in sorted((ROOT / "fixtures").rglob("*.xml")):
        ET.fromstring(p.read_bytes())

    print(f"OK: verified {official_count} official fixtures (SHA-256 + XML + licences) and all synthetic fixtures.")

    if args.run_validator:
        api_dir = pathlib.Path(r"C:\Antigravity\einvoice-eu\api")
        sys.path.insert(0, str(api_dir))
        from app.services.einvoice_engine import validate_einvoice_xml  # type: ignore

        kosit_fatal = 0
        for entry in manifest["kosit"]["files"]:
            fp = ROOT / entry["path"]
            res = validate_einvoice_xml(fp.read_bytes(), profile="auto")
            fatals = [r.rule_id for r in res.results if r.status == "FAIL" and r.severity == "FATAL"]
            if fatals:
                kosit_fatal += 1
                print(f"FATAL in KoSIT {entry['path']}: {fatals}")
        assert kosit_fatal == 0, f"Unexpected FATAL errors in {kosit_fatal} KoSIT official fixtures"
        print("OK: 10/10 official KoSIT XRechnung 3.0 fixtures passed with 0 FATAL errors.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
