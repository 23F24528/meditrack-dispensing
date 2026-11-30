# MediTrack Oman — Pharmacy Dispensing & Prescription Billing

## Project Overview

MediTrack Oman is an outpatient pharmacy dispensing and prescription billing
system designed for private clinics and community pharmacies in Oman.

The project focuses on accurate prescription billing, stock validation,
insurance co-pay calculation, VAT handling, and supply-limit enforcement.

## Business Requirements

### BR-01 — Prescription Billing and Stock Validation

The dispensing module shall:

- Calculate patient payable totals to three decimal places.
- Validate available batch stock.
- Enforce the maximum 30-day supply limit.
- Apply insurance co-pay rates:
  - GOLD = 20%
  - SILVER = 50%
  - SELF_PAY = 100%
- Apply 5% VAT to taxable OTC items only.
- Reject invalid prescriptions.

### BR-02 — Peak-Hour Performance

The prescription submission and dispensing label confirmation workflow
shall complete within 2.5 seconds under 250 concurrent pharmacist sessions,
with an error rate below 0.5%.

## Testing

Seven basis-path tests were implemented using Python unittest.

| Path | Scenario |
|------|----------|
| P1 | Empty prescription |
| P2 | Out of stock |
| P3 | Supply limit exceeded |
| P4 | GOLD prescription |
| P5 | SILVER taxable OTC |
| P6 | SELF_PAY prescription |
| P7 | GOLD mixed Rx + OTC |

## Quality Assurance

The implementation uses:

- Basis Path Testing
- Boundary Value Analysis
- Equivalence Partitioning
- Automated Unit Testing
- GitHub code review
- Requirement traceability
- Defect tracking

## Initial Version

Version: v1.0

The initial implementation represents the baseline reviewed against BR-01.
