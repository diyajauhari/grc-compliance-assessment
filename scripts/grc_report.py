#!/usr/bin/env python3
"""
GRC Assessment Report Generator
--------------------------------
Reads the ISO/IEC 27001:2022 Annex A assessment and the risk register,
then produces:
  reports/dashboard.html               - executive dashboard (self-contained)
  reports/statement_of_applicability.csv
  reports/gap_remediation_plan.md

Standard library only. Run:  python scripts/grc_report.py
"""
import csv
import html
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "reports"
ORG = "Kestrel Pay Pvt. Ltd. (fictional)"

STATUS_WEIGHT = {"Implemented": 1.0, "Partial": 0.5, "Not Implemented": 0.0}
THEMES = ["Organizational", "People", "Physical", "Technological"]
CSF_FUNCS = ["Govern", "Identify", "Protect", "Detect", "Respond", "Recover"]


def load(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rating(score):
    if score >= 20:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def compliance(rows):
    app = [r for r in rows if r["applicable"] == "Yes"]
    if not app:
        return 0.0
    return round(100 * sum(STATUS_WEIGHT[r["status"]] for r in app) / len(app), 1)


def enrich_risks(risks):
    for r in risks:
        r["inherent"] = int(r["likelihood_1_5"]) * int(r["impact_1_5"])
        r["residual"] = int(r["residual_likelihood"]) * int(r["residual_impact"])
        r["inherent_rating"] = rating(r["inherent"])
        r["residual_rating"] = rating(r["residual"])
    return sorted(risks, key=lambda r: -r["inherent"])


# ---------- outputs ----------

def write_soa(controls):
    path = OUT / "statement_of_applicability.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Control", "Title", "Applicable", "Justification", "Implementation status"])
        for c in controls:
            just = (c["evidence_or_gap"] if c["applicable"] == "No"
                    else "Required to treat identified risks and meet DPDP Act / RBI obligations")
            w.writerow([c["control_id"], c["control_name"], c["applicable"], just, c["status"]])
    return path


def write_plan(controls, risks):
    gaps = [c for c in controls if c["status"] in ("Not Implemented", "Partial")]
    risk_by_ctrl = defaultdict(list)
    for r in risks:
        for cid in r["linked_controls"].split(";"):
            risk_by_ctrl[cid.strip()].append(r)

    def priority(c):
        linked = risk_by_ctrl.get(c["control_id"], [])
        top = max((r["inherent"] for r in linked), default=0)
        return (-top, c["status"] != "Not Implemented", c["control_id"])

    gaps.sort(key=priority)
    lines = [f"# Gap Remediation Plan - {ORG}", "",
             f"_Generated {date.today().isoformat()} by `scripts/grc_report.py`_", "",
             "Gaps are ranked by the highest inherent risk they help treat, then by status.", "",
             "| # | Control | Status | Owner | Gap | Linked risks |",
             "|---|---|---|---|---|---|"]
    for i, c in enumerate(gaps, 1):
        linked = ", ".join(f"{r['risk_id']} ({r['inherent_rating']})"
                           for r in risk_by_ctrl.get(c["control_id"], [])) or "-"
        lines.append(f"| {i} | {c['control_id']} {c['control_name']} | {c['status']} | "
                     f"{c['owner']} | {c['evidence_or_gap']} | {linked} |")
    path = OUT / "gap_remediation_plan.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def heatmap(risks, key_l, key_i, title):
    grid = defaultdict(list)
    for r in risks:
        grid[(int(r[key_l]), int(r[key_i]))].append(r["risk_id"])
    cells = []
    for lk in range(5, 0, -1):
        cells.append(f'<div class="hm-axis">{lk}</div>')
        for im in range(1, 6):
            s = lk * im
            ids = grid.get((lk, im), [])
            cells.append(f'<div class="hm-cell {rating(s).lower()}" title="L{lk} x I{im} = {s}">'
                         f'{"<br>".join(ids)}</div>')
    cells.append('<div></div>' + "".join(f'<div class="hm-axis">{i}</div>' for i in range(1, 6)))
    return (f'<div class="card"><h3>{title}</h3><div class="hm">{"".join(cells)}</div>'
            '<p class="axis-note">Likelihood (rows) &times; Impact (columns)</p></div>')


def bar(label, pct, sub=""):
    return (f'<div class="bar-row"><span class="bar-label">{label}</span>'
            f'<div class="bar"><div class="fill" style="width:{pct}%"></div></div>'
            f'<span class="bar-val">{pct:.0f}%</span><span class="bar-sub">{sub}</span></div>')


def write_dashboard(controls, risks):
    e = html.escape
    overall = compliance(controls)
    status = Counter(c["status"] for c in controls)
    applicable = sum(1 for c in controls if c["applicable"] == "Yes")
    crit_high = sum(1 for r in risks if r["inherent_rating"] in ("Critical", "High"))
    res_crit_high = sum(1 for r in risks if r["residual_rating"] in ("Critical", "High"))
    dpdp = [c for c in controls if c["dpdp_reference"]]
    dpdp_score = compliance(dpdp)

    theme_bars = "".join(
        bar(t, compliance([c for c in controls if c["theme"] == t]),
            f'{sum(1 for c in controls if c["theme"] == t)} controls') for t in THEMES)
    csf_bars = "".join(
        bar(f, compliance([c for c in controls if c["nist_csf_2_function"] == f]),
            f'{sum(1 for c in controls if c["nist_csf_2_function"] == f)} controls') for f in CSF_FUNCS)

    risk_rows = "".join(
        f'<tr><td>{e(r["risk_id"])}</td><td>{e(r["risk_title"])}</td><td>{e(r["category"])}</td>'
        f'<td><span class="pill {r["inherent_rating"].lower()}">{r["inherent"]} {r["inherent_rating"]}</span></td>'
        f'<td>{e(r["treatment"])}</td>'
        f'<td><span class="pill {r["residual_rating"].lower()}">{r["residual"]} {r["residual_rating"]}</span></td>'
        f'<td>{e(r["owner"])}</td><td>{e(r["target_date"])}</td></tr>' for r in risks)

    dpdp_rows = "".join(
        f'<tr><td>{e(c["control_id"])}</td><td>{e(c["control_name"])}</td>'
        f'<td>{e(c["dpdp_reference"])}</td>'
        f'<td><span class="st {c["status"].replace(" ", "-").lower()}">{e(c["status"])}</span></td>'
        f'<td>{e(c["evidence_or_gap"])}</td></tr>' for c in dpdp)

    ctrl_rows = "".join(
        f'<tr data-status="{e(c["status"])}"><td>{e(c["control_id"])}</td><td>{e(c["control_name"])}</td>'
        f'<td>{e(c["theme"])}</td><td>{e(c["nist_csf_2_function"])}</td>'
        f'<td><span class="st {c["status"].replace(" ", "-").lower()}">{e(c["status"])}</span></td>'
        f'<td>{e(str(c["maturity_0_5"]))}</td><td>{e(c["owner"])}</td><td>{e(c["evidence_or_gap"])}</td></tr>'
        for c in controls)

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GRC Dashboard - {e(ORG)}</title>
<style>
:root{{--bg:#0f1420;--card:#171e2e;--line:#26304a;--ink:#e6eaf2;--mute:#8d98b3;--acc:#4f8cff;
--crit:#c0392b;--high:#e67e22;--med:#f1c40f;--low:#27ae60}}
*{{box-sizing:border-box}}body{{margin:0;font:14px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink)}}
header{{padding:28px 36px;border-bottom:1px solid var(--line)}}
header h1{{margin:0;font-size:22px}}header p{{margin:4px 0 0;color:var(--mute)}}
main{{padding:24px 36px;max-width:1400px;margin:auto}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;margin-bottom:20px}}
.kpi,.card{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px}}
.kpi .v{{font-size:30px;font-weight:700}}.kpi .l{{color:var(--mute);font-size:12px;text-transform:uppercase;letter-spacing:.06em}}
.grid2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:16px;margin-bottom:20px}}
h2{{font-size:16px;margin:28px 0 12px}}h3{{margin:0 0 12px;font-size:14px}}
.bar-row{{display:grid;grid-template-columns:120px 1fr 48px 90px;align-items:center;gap:10px;margin:8px 0}}
.bar{{height:10px;background:#0b0f19;border-radius:6px;overflow:hidden}}.fill{{height:100%;background:var(--acc)}}
.bar-val{{font-weight:600;text-align:right}}.bar-sub{{color:var(--mute);font-size:12px}}
.hm{{display:grid;grid-template-columns:24px repeat(5,1fr);gap:4px}}
.hm-cell{{min-height:52px;border-radius:6px;font-size:11px;font-weight:600;display:flex;align-items:center;justify-content:center;text-align:center;color:#111}}
.hm-axis{{color:var(--mute);font-size:12px;display:flex;align-items:center;justify-content:center}}
.hm-cell.critical{{background:var(--crit);color:#fff}}.hm-cell.high{{background:var(--high)}}.hm-cell.medium{{background:var(--med)}}.hm-cell.low{{background:var(--low)}}
.axis-note{{color:var(--mute);font-size:12px;margin:8px 0 0}}
table{{width:100%;border-collapse:collapse;font-size:13px}}th,td{{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
th{{color:var(--mute);font-weight:600;font-size:12px;text-transform:uppercase;position:sticky;top:0;background:var(--card)}}
.pill{{padding:2px 8px;border-radius:10px;font-size:12px;font-weight:600;white-space:nowrap;color:#111}}
.pill.critical{{background:var(--crit);color:#fff}}.pill.high{{background:var(--high)}}.pill.medium{{background:var(--med)}}.pill.low{{background:var(--low)}}
.st{{font-size:12px;font-weight:600;white-space:nowrap}}.st.implemented{{color:var(--low)}}.st.partial{{color:var(--med)}}
.st.not-implemented{{color:#ff6b6b}}.st.not-applicable{{color:var(--mute)}}
.scroll{{max-height:520px;overflow:auto}}
.filters button{{background:#0b0f19;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:6px 12px;margin:0 6px 12px 0;cursor:pointer}}
.filters button.on{{border-color:var(--acc);color:var(--acc)}}
footer{{color:var(--mute);font-size:12px;padding:24px 36px}}
</style></head><body>
<header><h1>Information Security &amp; Privacy Compliance Dashboard</h1>
<p>{e(ORG)} &middot; ISO/IEC 27001:2022 Annex A &middot; NIST CSF 2.0 &middot; India DPDP Act 2023 &amp; DPDP Rules 2025 &middot; Generated {date.today().isoformat()}</p></header>
<main>
<div class="kpis">
 <div class="kpi"><div class="l">Overall compliance</div><div class="v">{overall:.0f}%</div></div>
 <div class="kpi"><div class="l">DPDP-linked controls</div><div class="v">{dpdp_score:.0f}%</div></div>
 <div class="kpi"><div class="l">Applicable controls</div><div class="v">{applicable}/93</div></div>
 <div class="kpi"><div class="l">Implemented / Partial / Missing</div><div class="v">{status['Implemented']} / {status['Partial']} / {status['Not Implemented']}</div></div>
 <div class="kpi"><div class="l">Critical+High risks (inherent &rarr; residual)</div><div class="v">{crit_high} &rarr; {res_crit_high}</div></div>
</div>
<div class="grid2">
 <div class="card"><h3>Compliance by ISO 27001:2022 theme</h3>{theme_bars}</div>
 <div class="card"><h3>Compliance by NIST CSF 2.0 function</h3>{csf_bars}</div>
</div>
<div class="grid2">
 {heatmap(risks, "likelihood_1_5", "impact_1_5", "Inherent risk heat map")}
 {heatmap(risks, "residual_likelihood", "residual_impact", "Residual risk heat map (after treatment)")}
</div>
<h2>Risk register</h2>
<div class="card scroll"><table><thead><tr><th>ID</th><th>Risk</th><th>Category</th><th>Inherent</th><th>Treatment</th><th>Residual</th><th>Owner</th><th>Target</th></tr></thead><tbody>{risk_rows}</tbody></table></div>
<h2>DPDP Act 2023 / Rules 2025 readiness</h2>
<div class="card scroll"><table><thead><tr><th>Control</th><th>Title</th><th>DPDP reference</th><th>Status</th><th>Evidence / gap</th></tr></thead><tbody>{dpdp_rows}</tbody></table></div>
<h2>Annex A control assessment (93 controls)</h2>
<div class="card"><div class="filters">
<button class="on" data-f="All">All</button><button data-f="Not Implemented">Not implemented</button>
<button data-f="Partial">Partial</button><button data-f="Implemented">Implemented</button><button data-f="Not Applicable">Not applicable</button></div>
<div class="scroll"><table id="ctrl"><thead><tr><th>ID</th><th>Control</th><th>Theme</th><th>CSF</th><th>Status</th><th>Maturity</th><th>Owner</th><th>Evidence / gap</th></tr></thead><tbody>{ctrl_rows}</tbody></table></div></div>
</main>
<footer>Scoring: Implemented = 1, Partial = 0.5, Not implemented = 0, over applicable controls. Risk = Likelihood x Impact (1-5): 1-4 Low, 5-9 Medium, 10-19 High, 20-25 Critical. Fictional organisation for portfolio purposes.</footer>
<script>
document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{{
 document.querySelectorAll('.filters button').forEach(x=>x.classList.remove('on'));b.classList.add('on');
 const f=b.dataset.f;document.querySelectorAll('#ctrl tbody tr').forEach(r=>{{
  r.style.display=(f==='All'||r.dataset.status===f)?'':'none';}});}});
</script></body></html>"""
    path = OUT / "dashboard.html"
    path.write_text(page, encoding="utf-8")
    return path, overall, dpdp_score, crit_high, res_crit_high


def main():
    OUT.mkdir(exist_ok=True)
    controls = load("iso27001_annexA_assessment.csv")
    risks = enrich_risks(load("risk_register.csv"))
    assert len(controls) == 93, "Annex A (2022) must contain 93 controls"
    soa = write_soa(controls)
    plan = write_plan(controls, risks)
    dash, overall, dpdp, ch, rch = write_dashboard(controls, risks)
    print(f"Overall Annex A compliance : {overall}%")
    print(f"DPDP-linked compliance     : {dpdp}%")
    print(f"Critical/High risks        : {ch} inherent -> {rch} residual")
    for p in (dash, soa, plan):
        print(f"Wrote {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
