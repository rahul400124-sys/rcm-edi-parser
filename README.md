# RCM EDI Parser

Parser for Healthcare Revenue Cycle Management (RCM) - 837 Claims and 835 Remittance files.

## What it does
- Parse 837 Claim file -> Extract Claim ID, Billed, Patient Responsibility
- Parse 835 Remittance file -> Extract Claim ID, Billed, Paid, Patient Responsibility
- Convert Claim to FHIR JSON
- Calculate Collection Rate = Paid / Billed
- Data Quality Checks: Broken lines, Duplicates, Billed=0, Paid > Billed

## Files
- `parse_837.py` - Parse 837
- `parse_835.py` - Parse 835 + DQ checks
- `sample_835.edi` - Sample 835 file
- `claim_fhir.json` - FHIR output
- `Dockerfile` - Run with Python 3.11-slim

## How to run
```bash
python parse_835.py