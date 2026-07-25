#!/usr/bin/env python3
"""Generate deterministic synthetic operations data, outputs, and SVG evidence."""
from __future__ import annotations
import csv, random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT, IMG = ROOT / "data", ROOT / "analysis" / "outputs", ROOT / "docs" / "images"
R = random.Random(20260725)

def write_csv(name, fields, rows):
    with (DATA / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

def svg(name, title, subtitle, labels, values, color="#2563eb"):
    width, height, left, base = 1040, 510, 90, 410
    maxv = max(values) or 1
    bars = []
    gap = 26; bw = (width-left-70-gap*(len(values)-1))/len(values)
    for i, (label, value) in enumerate(zip(labels, values)):
        x = left+i*(bw+gap); bh = value/maxv*270; y = base-bh
        bars.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="7" fill="{color}"/><text x="{x+bw/2:.1f}" y="{y-12:.1f}" text-anchor="middle" class="value">{value:.0f}</text><text x="{x+bw/2:.1f}" y="{base+28:.1f}" text-anchor="middle" class="label">{label}</text>')
    text = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><style>.title{{font:700 27px Arial;fill:#102a43}}.sub{{font:16px Arial;fill:#52606d}}.label{{font:14px Arial;fill:#52606d}}.value{{font:700 16px Arial;fill:#102a43}}.axis{{stroke:#cbd5e1;stroke-width:2}}</style><rect width="100%" height="100%" fill="#f8fafc"/><text x="{left}" y="54" class="title">{title}</text><text x="{left}" y="82" class="sub">{subtitle}</text><line x1="{left}" y1="{base}" x2="970" y2="{base}" class="axis"/>''' + ''.join(bars) + '</svg>'
    (IMG / name).write_text(text)

def main():
    for p in (DATA, OUT, IMG): p.mkdir(parents=True, exist_ok=True)
    start = date(2026, 4, 1)
    metrics = []
    domains = ["Revenue Operations", "Cloud Operations", "Finance", "Go-to-Market", "Customer Success", "People Operations"]
    metric_names = ["GPU-hour utilization", "Time to launch", "Usage billing exceptions", "Manual reporting hours", "Executive dashboard adoption", "Request backlog aging"]
    for i in range(36):
        domain = domains[i % len(domains)]; metric = metric_names[i % len(metric_names)]
        metrics.append({"metric_id":f"MET-{i+1:03}","metric_name":f"{metric} — {domain}","domain":domain,"trusted_source": "warehouse." + ["billing_usage_daily","instance_lifecycle","tooling_requests","reporting_runs"][i%4],"owner_role":["Ops Analytics","Data Platform","Finance Systems"][i%3],"definition_status":"Approved" if i < 27 else "Draft", "freshness_target_hours":24 if i%3 else 4})
    write_csv("metric_definitions.csv", list(metrics[0]), metrics)
    runs=[]
    for i in range(720):
        d=start+timedelta(days=i//8); domain=domains[i%6]; manual = 1 if (i%5==0 or i%13==0) else 0
        freshness = round(max(.5, R.gauss(12+manual*18+(i%6)*2,5)),1)
        error = 1 if R.random() < (.10 if manual else .025) else 0
        runs.append({"report_run_id":f"RUN-{i+1:04}","run_date":d.isoformat(),"domain":domain,"delivery_mode":"Spreadsheet" if manual else "Self-serve dashboard","manual_flag":manual,"preparation_hours":round(max(.2,R.gauss(3.8 if manual else .75,.55)),2),"freshness_hours":freshness,"error_flag":error,"active_viewers":max(1,int(R.gauss(5 if manual else 28,6)))})
    write_csv("reporting_runs.csv", list(runs[0]), runs)
    tasks=[]
    workflows=["Weekly capacity pack","Billing exception reconciliation","Executive KPI review","Customer escalation rollup","Forecast input consolidation"]
    for i in range(900):
        workflow=workflows[i%5]; auto=1 if i%4 else 0; mins=max(3,int(R.gauss(11 if auto else 38,9)))
        tasks.append({"task_id":f"TASK-{i+1:04}","task_date":(start+timedelta(days=i//10)).isoformat(),"workflow":workflow,"step_type":["extract","reconcile","format","review"][i%4],"automation_status":"Automated" if auto else "Manual","duration_minutes":mins,"rework_flag":1 if R.random() < (.035 if auto else .13) else 0,"error_risk":"High" if not auto and i%3==0 else "Medium" if not auto else "Low"})
    write_csv("workflow_tasks.csv", list(tasks[0]), tasks)
    requests=[]
    request_types=["Metric definition","Dashboard drill-down","Spreadsheet automation","Data quality fix","Agent opportunity"]
    for i in range(240):
        opened=start+timedelta(days=i//2); typ=request_types[i%5]; impact=[5,4,5,4,3][i%5]; effort=[3,2,3,4,2][i%5]
        age=max(1,int(R.gauss(12+(i%5)*6,7))); resolved=i%6 != 0
        requests.append({"request_id":f"REQ-{i+1:03}","opened_date":opened.isoformat(),"request_type":typ,"requesting_team":domains[i%6],"impact_score":impact,"effort_score":effort,"manual_hours_week":round(max(.5,R.gauss(5+(i%5)*3,2)),1),"status":"Resolved" if resolved else "Backlog","age_days":age,"recommended_delivery":["No-code / scripting","Analytics engineering","AI-assisted prototype","Data platform","No-code / scripting"][i%5]})
    write_csv("tooling_requests.csv", list(requests[0]), requests)
    usage=[]
    for i in range(720):
        d=start+timedelta(days=i//12); dashboard=["Executive operating review","Billing health","Capacity drill-down","Tooling intake"][i%4]
        usage.append({"usage_id":f"USE-{i+1:04}","view_date":d.isoformat(),"dashboard":dashboard,"viewer_team":domains[i%6],"viewer_id":f"user-{i%96:03}","drill_down_used":1 if R.random()<.46 else 0,"exported":1 if R.random()<.13 else 0,"feedback_score":round(min(5,max(1,R.gauss(4.2,.55))),1)})
    write_csv("dashboard_usage.csv", list(usage[0]), usage)
    bymode=defaultdict(lambda:[0,0,0])
    for x in runs: b=bymode[x['delivery_mode']]; b[0]+=float(x['preparation_hours']); b[1]+=float(x['freshness_hours']); b[2]+=int(x['error_flag'])
    backlog=defaultdict(lambda:[0,0])
    for x in requests:
        if x['status']=='Backlog': backlog[x['request_type']][0]+=1; backlog[x['request_type']][1]+=int(x['age_days'])
    total_manual=sum(x['duration_minutes'] for x in tasks if x['automation_status']=='Manual')
    total_auto=sum(x['duration_minutes'] for x in tasks if x['automation_status']=='Automated')
    findings = [
      ["Manual reporting share", f"{sum(x['manual_flag'] for x in runs)/len(runs):.1%}", "Prioritize spreadsheet-to-dashboard migrations"],
      ["Preparation hours per run", f"{bymode['Spreadsheet'][0]/sum(1 for x in runs if x['delivery_mode']=='Spreadsheet'):.1f} vs {bymode['Self-serve dashboard'][0]/sum(1 for x in runs if x['delivery_mode']=='Self-serve dashboard'):.1f}", "Use saved semantic metrics and scheduled refresh"],
      ["Open request backlog", str(sum(v[0] for v in backlog.values())), "Publish ranked intake and weekly triage"],
      ["Automated task time", f"{total_auto/(total_auto+total_manual):.1%}", "Start with high-risk reconciliation steps"],
    ]
    with (OUT/"kpi_summary.csv").open("w",newline="") as f: w=csv.writer(f); w.writerow(["metric","observed_value","action"]); w.writerows(findings)
    (OUT/"prioritized_request_queue.csv").write_text("request_type,backlog_count,average_age_days,delivery_path\n"+"\n".join(f"{k},{v[0]},{v[1]/v[0]:.1f},{['No-code / scripting','Analytics engineering','AI-assisted prototype','Data platform','No-code / scripting'][request_types.index(k)]}" for k,v in sorted(backlog.items(), key=lambda x:(-x[1][0],-x[1][1]))))
    (OUT/"analysis_summary.md").write_text("# Generated analysis summary\n\nSynthetic scenario outputs only. The project uses deterministic simulated operating telemetry, not Lambda internal data.\n\n"+"\n".join(f"- **{a}:** {b}. Action: {c}." for a,b,c in findings)+"\n")
    svg("reporting-effort.svg", "Reporting effort by delivery mode", "Synthetic operating scenario; lower preparation time supports migration prioritization", ["Spreadsheet","Self-serve"], [bymode['Spreadsheet'][0]/sum(1 for x in runs if x['delivery_mode']=='Spreadsheet'),bymode['Self-serve dashboard'][0]/sum(1 for x in runs if x['delivery_mode']=='Self-serve dashboard')], "#dc2626")
    svg("backlog-aging.svg", "Open request backlog and age", "Synthetic queue snapshot; count shows visible demand awaiting triage", list(backlog), [v[0] for v in backlog.values()], "#7c3aed")
    svg("automation-time.svg", "Workflow time by automation status", "Synthetic task log; automated steps take materially less elapsed effort", ["Manual","Automated"], [total_manual,total_auto], "#059669")
if __name__ == "__main__": main()
