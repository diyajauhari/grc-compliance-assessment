# ISO 27001 & DPDP Compliance Assessment — Fintech Case Study

An end-to-end **Governance, Risk & Compliance (GRC)** assessment of a fictional Indian fintech startup, **Kestrel Pay Pvt. Ltd.**, covering all **93 ISO/IEC 27001:2022 Annex A controls**, a **risk register** with treatment plans, a mapping to India's **Digital Personal Data Protection (DPDP) Act 2023 and DPDP Rules 2025**, and core security policies. A small Python tool turns the assessment data into an executive dashboard, a Statement of Applicability and a prioritised remediation plan.

![Dashboard](docs/dashboard.png)

## Key findings

| Metric | Result |
|---|---|
| Overall Annex A compliance | **58%** (33 implemented, 37 partial, 19 missing, 4 not applicable) |
| DPDP-linked controls | **40%** — biggest legal exposure |
| Critical/High risks | **12 → 1** after the proposed treatment plan |
| Weakest NIST CSF 2.0 function | **Respond (17%)** — no incident response plan or 72-hour breach notification workflow |

**Top 3 recommendations to management**
1. Approve an Incident Response Plan with a DPDP breach-notification playbook (Board report within 72 hours).
2. Centralise logging in a SIEM and retain logs for at least one year, as DPDP Rule 6 requires.
3. Remove standing cloud admin access and start quarterly access reviews.

## Scenario

Kestrel Pay is a 120-person Bengaluru-based payments startup that stores customer KYC data (Aadhaar, PAN, bank details) on AWS. It wants ISO 27001 certification within 12 months and must comply with the DPDP Act. This project plays the role of the GRC analyst who performs the readiness assessment. *The company, people and findings are fictional.*

## What's inside

```
├── data/
│   ├── iso27001_annexA_assessment.csv   # 93 controls: status, maturity, owner, evidence/gap,
│   │                                    #   NIST CSF 2.0 function, DPDP reference
│   └── risk_register.csv                # 16 risks: likelihood x impact, treatment, residual risk
├── policies/
│   ├── information-security-policy.md
│   ├── access-control-policy.md
│   └── incident-response-plan.md        # includes DPDP 72-hour breach playbook
├── docs/
│   ├── methodology.md                   # scoring, risk method, frameworks used
│   └── dpdp-control-mapping.md          # DPDP obligations -> ISO controls
├── scripts/grc_report.py                # generates everything in reports/
└── reports/
    ├── dashboard.html                   # open in a browser
    ├── statement_of_applicability.csv
    └── gap_remediation_plan.md
```

## Run it

Requires Python 3.9+ and nothing else.

```bash
python scripts/grc_report.py
# then open reports/dashboard.html
```

Edit either CSV in `data/` (for example, mark a control as `Implemented`) and re-run to see the scores, heat maps and remediation plan update.

## Frameworks and methods used

- **ISO/IEC 27001:2022** — Annex A controls (4 themes, 93 controls), Statement of Applicability
- **ISO/IEC 27005** style risk assessment — 5×5 likelihood × impact, inherent vs residual risk
- **NIST Cybersecurity Framework 2.0** — each control mapped to Govern / Identify / Protect / Detect / Respond / Recover
- **DPDP Act 2023 & DPDP Rules 2025** — security safeguards (S.8(5), Rule 6), breach intimation (S.8(6), Rule 7), retention and erasure (S.8(7), Rule 8), processor contracts (S.8(2))

## Skills demonstrated

Gap assessment · risk assessment and treatment · control mapping across frameworks · policy writing · privacy law (DPDP) · audit evidence thinking · executive reporting · Python automation

## Disclaimer

Educational portfolio project. Kestrel Pay is fictional. The DPDP references are a study aid, not legal advice.
