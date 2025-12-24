# Threats & Abuse Scenarios

## Refund/Dispute Abuse
- Potential abuse: repeated disputes after receiving outputs.
- Mitigation: immutable receipts, traceable ledger entries, audit logs, and dispute status tracking.

## Replay Attacks
- Potential abuse: replaying receipts or pack purchases.
- Mitigation: trace_id uniqueness and ledger trace binding.

## Negative Balance Attempts
- Potential abuse: try to run tiles with insufficient funds.
- Mitigation: balance check before debit with HTTP 402 responses.

## Data Privacy Leakage
- Potential abuse: storing raw sensitive text.
- Mitigation: redacted input storage by default and hashes for audit.
