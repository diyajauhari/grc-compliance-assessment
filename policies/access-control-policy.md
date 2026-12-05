# Access Control Policy

| | |
|---|---|
| **Document ID** | ISMS-POL-002 |
| **Version** | 1.0 |
| **Owner** | Head of IT Operations |
| **ISO 27001:2022 reference** | Annex A 5.15, 5.16, 5.17, 5.18, 8.2, 8.3, 8.5 |
| **DPDP reference** | S.8(5), Rule 6 |

## 1. Principles
- **Least privilege:** users get only the access their role needs.
- **Need to know:** access to Restricted data (KYC, bank details) needs business justification.
- **Segregation of duties:** no single person can both initiate and approve a payout or a production change.

## 2. Identity and authentication
- Every user has a unique ID through company SSO; shared accounts are not allowed.
- **Multi-factor authentication is mandatory** for SSO, email, cloud consoles, databases and VPN.
- Passwords: at least 12 characters, checked against breached-password lists, never reused or shared.

## 3. Access lifecycle
| Event | Requirement | Owner |
|---|---|---|
| Joiner | Role-based access requested by manager, approved by system owner | Manager / IT |
| Mover | Old access removed within 2 working days of role change | IT |
| Leaver | **All access removed on the last working day**, triggered by HR | HR / IT |
| Review | Quarterly access review for all systems with Restricted data | System owners |

## 4. Privileged access
- No standing administrator access to production; use time-bound (just-in-time) elevation with approval.
- All privileged sessions are logged and logs kept for at least one year.
- Privileged access lists are reviewed monthly.

## 5. Monitoring
Access to Restricted data is logged. Unmasked views of Aadhaar or PAN are logged and reviewed weekly.

## 6. Compliance
Exceptions need CISO approval and an expiry date. Violations follow the disciplinary process.
