# DPDP Act 2023 / DPDP Rules 2025 → ISO 27001:2022 mapping

The DPDP Rules were notified on 13–14 November 2025. Most Data Fiduciary obligations apply after an 18-month transition, so organisations are using this window to close gaps.

| DPDP obligation | Provision | What it requires (summary) | ISO 27001:2022 controls | Kestrel Pay status |
|---|---|---|---|---|
| Reasonable security safeguards | S.8(5), Rule 6 | Encryption / masking / tokenisation, access control, logging and monitoring, backups, technical and organisational measures | A.8.24, A.8.11, A.5.15, A.8.2, A.8.15, A.8.16, A.8.13, A.6.3 | Partial — no masking, no SIEM |
| Log retention | Rule 6, Rule 8 | Keep logs and related personal data for at least one year to investigate breaches | A.8.15 | Gap — app logs kept 30 days |
| Breach intimation | S.8(6), Rule 7 | Inform affected individuals and the Data Protection Board without delay; detailed report to the Board within 72 hours | A.5.24, A.5.25, A.5.26 | Gap — no IR plan |
| Processor contracts | S.8(2), Rule 6 | Processors only under a valid contract with security obligations | A.5.19, A.5.20 | Partial — 4 of 11 DPAs |
| Retention and erasure | S.8(7), Rule 8 | Erase data once the purpose is served, unless law requires retention | A.5.33, A.8.10 | Gap — no deletion process |
| Lawful purpose | S.4 | Process personal data only for a lawful purpose with consent or legitimate use | A.5.10, A.5.34 | Partial — no consent records |
| Accountability | S.8(1) | Data Fiduciary remains responsible, including for processors | A.5.31, A.5.2 | Partial — DPO not formally assigned |

## Priority actions
1. Breach-notification playbook with a 72-hour clock (see `policies/incident-response-plan.md`).
2. 1-year log retention in a central SIEM.
3. Data Processing Agreements for every vendor handling customer data.
4. Retention schedule and automated erasure for closed accounts.
5. Mask Aadhaar and PAN in internal tools.

_Study aid only, not legal advice. Check the official text of the Act and Rules on meity.gov.in._
