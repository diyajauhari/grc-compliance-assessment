# Incident Response Plan

| | |
|---|---|
| **Document ID** | ISMS-PLN-001 |
| **Version** | 1.0 |
| **Owner** | CISO |
| **ISO 27001:2022 reference** | Annex A 5.24 – 5.28, 6.8 |
| **Legal reference** | DPDP Act S.8(6) and DPDP Rules Rule 7; CERT-In Directions (April 2022) |

## 1. Severity levels
| Severity | Example | Response start |
|---|---|---|
| SEV-1 Critical | Confirmed personal data breach, ransomware, payment fraud | Within 15 minutes |
| SEV-2 High | Compromised account with access to Restricted data | Within 1 hour |
| SEV-3 Medium | Malware on one laptop, contained | Within 4 hours |
| SEV-4 Low | Phishing email reported, not clicked | Next working day |

## 2. Incident Response Team
Incident Commander (CISO) · Technical Lead (SecOps) · Data Protection Officer · Legal · Communications · Executive sponsor (CEO for SEV-1)

## 3. Lifecycle
1. **Detect & report** — anyone reports to security@kestrelpay.example or #security-incident.
2. **Triage** — classify severity; decide if personal data is involved.
3. **Contain** — isolate systems, disable accounts, rotate keys.
4. **Preserve evidence** — snapshot systems, export logs, record chain of custody (A.5.28).
5. **Eradicate & recover** — remove root cause, restore from clean backups, monitor.
6. **Notify** — follow the regulatory playbook below.
7. **Learn** — post-incident review within 10 working days; update risks and controls (A.5.27).

## 4. Regulatory notification playbook
| Clock (from awareness) | Action | Owner |
|---|---|---|
| Immediately | Open incident record; note time of awareness | Incident Commander |
| **Within 6 hours** | Report to CERT-In if the incident is a reportable type under the CERT-In Directions | CISO |
| **Without delay** | Initial intimation of the personal data breach to the **Data Protection Board** and to **each affected Data Principal** (nature, likely consequences, mitigation, contact person) | DPO |
| **Within 72 hours** | Detailed report to the Board: facts, circumstances and reasons, mitigation, findings on the person responsible, remedial steps, and the notifications sent to individuals (or a written extension request) | DPO + Legal |
| As required | Notify RBI and partner banks per contracts and RBI directions | Legal |

## 5. Testing
- Tabletop exercise twice a year, including one DPDP breach scenario.
- Contact list checked quarterly.

## Appendix — Incident record template
`Incident ID | Detected (date/time) | Reported by | Severity | Personal data involved? (Y/N, categories, count) | Systems | Actions taken | Notifications sent (who/when) | Root cause | Lessons learned | Closed (date)`
