# Gap Remediation Plan - Kestrel Pay Pvt. Ltd. (fictional)

_Generated 2026-12-05 by `scripts/grc_report.py`_

Gaps are ranked by the highest inherent risk they help treat, then by status.

| # | Control | Status | Owner | Gap | Linked risks |
|---|---|---|---|---|---|
| 1 | A.5.24 Information security incident management planning and preparation | Not Implemented | CISO | No documented IR plan; no breach notification workflow | R02 (Critical) |
| 2 | A.5.15 Access control | Partial | IT Ops | Access policy exists but no quarterly access reviews | R01 (Critical) |
| 3 | A.5.18 Access rights | Partial | IT Ops | Leaver access removed in avg 6 days (target < 24h) | R01 (Critical), R14 (Medium) |
| 4 | A.5.26 Response to information security incidents | Partial | SecOps | No runbooks; response depends on individual knowledge | R02 (Critical) |
| 5 | A.6.8 Information security event reporting | Partial | CISO | No single channel for staff to report events | R02 (Critical) |
| 6 | A.8.2 Privileged access rights | Partial | CTO | 7 engineers hold AWS admin; no PAM or JIT access | R01 (Critical) |
| 7 | A.8.16 Monitoring activities | Not Implemented | SecOps | No SIEM or centralised alerting | R03 (High) |
| 8 | A.6.3 Information security awareness, education and training | Partial | HR | Onboarding training only; no annual refresher or phishing drills | R05 (High) |
| 9 | A.8.15 Logging | Partial | SecOps | CloudTrail on; app logs kept 30 days only (DPDP needs 1 year) | R03 (High) |
| 10 | A.8.5 Secure authentication | Partial | IT Ops | MFA on email/SSO; not on AWS root and DB consoles | R05 (High) |
| 11 | A.5.19 Information security in supplier relationships | Not Implemented | Procurement | No vendor risk assessment before onboarding | R04 (High) |
| 12 | A.5.22 Monitoring, review and change management of supplier services | Not Implemented | Procurement | No periodic supplier review | R04 (High) |
| 13 | A.8.29 Security testing in development and acceptance | Not Implemented | CTO | No SAST/DAST; last pen test 2023 | R09 (High) |
| 14 | A.5.20 Addressing information security within supplier agreements | Partial | Legal | Only 4 of 11 processors have DPA / security clauses | R04 (High) |
| 15 | A.8.8 Management of technical vulnerabilities | Partial | SecOps | Quarterly scans; no SLA for patching criticals | R09 (High) |
| 16 | A.5.21 Managing information security in the ICT supply chain | Not Implemented | CTO | No SBOM or third-party library review | R15 (High) |
| 17 | A.8.10 Information deletion | Not Implemented | CTO | No deletion process for closed accounts | R07 (High) |
| 18 | A.8.11 Data masking | Not Implemented | CTO | Full Aadhaar/PAN visible to support staff | R06 (High) |
| 19 | A.8.33 Test information | Not Implemented | CTO | Production customer data copied to staging | R10 (High) |
| 20 | A.5.33 Protection of records | Partial | Legal | No retention schedule; customer data kept indefinitely | R07 (High) |
| 21 | A.8.1 User end point devices | Partial | IT Ops | MDM on 60% of laptops | R08 (High), R12 (Medium) |
| 22 | A.8.18 Use of privileged utility programs | Partial | IT Ops | Local admin rights on many laptops | R08 (High) |
| 23 | A.8.25 Secure development life cycle | Partial | CTO | Code review mandatory; no security gates in CI | R15 (High) |
| 24 | A.5.29 Information security during disruption | Partial | COO | BCP drafted in 2024, never tested | R11 (High) |
| 25 | A.5.30 ICT readiness for business continuity | Partial | CTO | Multi-AZ deployment; RTO/RPO not defined | R11 (High) |
| 26 | A.6.5 Responsibilities after termination or change of employment | Partial | HR | Exit checklist lacks IT sign-off | R14 (Medium) |
| 27 | A.7.10 Storage media | Partial | IT Ops | USB storage not blocked | R12 (Medium) |
| 28 | A.7.9 Security of assets off-premises | Partial | IT Ops | Laptops leave office without full-disk encryption check | R12 (Medium) |
| 29 | A.7.14 Secure disposal or re-use of equipment | Not Implemented | IT Ops | Old laptops sold without certified wiping | R13 (Medium) |
| 30 | A.5.12 Classification of information | Not Implemented | CISO | No data classification scheme; KYC data not labelled as sensitive | - |
| 31 | A.5.13 Labelling of information | Not Implemented | CISO | Depends on 5.12 | - |
| 32 | A.5.27 Learning from information security incidents | Not Implemented | SecOps | No post-incident reviews recorded | - |
| 33 | A.5.28 Collection of evidence | Not Implemented | SecOps | No chain-of-custody procedure | - |
| 34 | A.5.35 Independent review of information security | Not Implemented | CEO | No independent / internal audit performed | - |
| 35 | A.5.7 Threat intelligence | Not Implemented | SecOps | No threat intel feed consumed; ad-hoc advisories only | - |
| 36 | A.7.7 Clear desk and clear screen | Not Implemented | Admin | No clear desk / screen lock policy enforced | - |
| 37 | A.8.12 Data leakage prevention | Not Implemented | SecOps | No DLP controls on email or endpoints | - |
| 38 | A.8.23 Web filtering | Not Implemented | IT Ops | No web filtering | - |
| 39 | A.5.1 Policies for information security | Partial | CISO | ISMS policy drafted, not yet board-approved; no annual review cycle | - |
| 40 | A.5.14 Information transfer | Partial | IT Ops | Customer data shared with partners via email attachments | - |
| 41 | A.5.2 Information security roles and responsibilities | Partial | CISO | RACI exists for IT only; DPO role not formally assigned | - |
| 42 | A.5.23 Information security for use of cloud services | Partial | CTO | AWS used with CIS benchmarks partly applied; no cloud exit plan | - |
| 43 | A.5.25 Assessment and decision on information security events | Partial | SecOps | Alerts triaged informally by on-call engineer | - |
| 44 | A.5.31 Legal, statutory, regulatory and contractual requirements | Partial | Legal | Legal register covers RBI and IT Act; DPDP obligations not mapped | - |
| 45 | A.5.34 Privacy and protection of PII | Partial | DPO | Privacy notice published; no consent records or erasure workflow | - |
| 46 | A.5.36 Compliance with policies, rules and standards for information security | Partial | CISO | No compliance monitoring calendar | - |
| 47 | A.5.37 Documented operating procedures | Partial | IT Ops | Runbooks exist for deployments only | - |
| 48 | A.5.9 Inventory of information and other associated assets | Partial | IT Ops | Cloud assets tagged; laptops and SaaS apps not inventoried | - |
| 49 | A.6.7 Remote working | Partial | IT Ops | Remote work allowed; no policy on home networks or personal devices | - |
| 50 | A.7.4 Physical security monitoring | Partial | Admin | CCTV at entrance; footage retained only 7 days | - |
| 51 | A.8.19 Installation of software on operational systems | Partial | IT Ops | No application allow-list | - |
| 52 | A.8.24 Use of cryptography | Partial | CTO | TLS 1.2+ and RDS encryption; PII fields not tokenised | - |
| 53 | A.8.26 Application security requirements | Partial | CTO | Security requirements not captured in user stories | - |
| 54 | A.8.28 Secure coding | Partial | CTO | No secure coding standard or training | - |
| 55 | A.8.30 Outsourced development | Partial | CTO | Contractor code reviewed, no security clauses | - |
| 56 | A.8.9 Configuration management | Partial | CTO | Terraform for infra; drift not monitored | - |
