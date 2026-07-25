# Internal Tools & Data Product Operations Workbench

## Motivation

Internal reporting fails quietly when spreadsheet assembly, unclear metric ownership, and invisible tool requests are treated as separate problems. This workbench models one operating system for converting that friction into trusted self-service reporting, lightweight automation, and a visible delivery roadmap.

## What this project is

A Tier 2, data-backed analytics workbench for an AI-cloud operations context. It joins source-style synthetic tables for metric definitions, report runs, workflow steps, tool requests, and dashboard usage. The analysis is deliberately reproducible and designed to support leadership and operating-team decisions.

## Why this problem matters

Leadership needs consistent measures and credible drill-downs; operating teams need fewer repeated spreadsheet tasks; requesters need to see what will be worked on next. A metric contract and a shared prioritization loop make all three needs auditable.

## Data and evidence used

The repository contains deterministic synthetic data generated locally with a fixed seed. It is not Lambda data and makes no claim about Lambda’s internal systems, performance, customers, or results. Synthetic data is appropriate here because internal reporting telemetry, request queues, and billing/workflow records are proprietary. The modeled fields reflect the role’s stated measures of success: manual work, freshness, error risk, adoption, and request-cycle visibility.

## How the project works

1. `scripts/build_workbench.py` creates five source-style CSV tables and analytical outputs.
2. `analysis/sql_checks.sql` defines freshness, backlog-aging, and automation/rework checks.
3. The findings connect observed scenario patterns to a delivery sequence: metric contracts, self-service reporting, lightweight automation, then roadmap governance.

## Rendered evidence

**Reporting effort** — self-service delivery is modeled with materially lower preparation effort, supporting a first-wave migration decision.

![Reporting effort by delivery mode](docs/images/reporting-effort.svg)

**Request backlog** — the queue makes demand and aging visible for weekly intake triage rather than leaving work in ad hoc channels.

![Open request backlog](docs/images/backlog-aging.svg)

**Automation opportunity** — workflow logs show the modeled time burden by automation status; prioritize manual reconciliation and formatting where error risk is highest.

![Workflow time by automation status](docs/images/automation-time.svg)

## What the analysis says

The synthetic scenario deliberately shows that manual spreadsheet reporting carries more preparation burden and more reliability risk than governed self-service delivery. It also makes backlog aging and recurring manual effort explicit inputs to a tooling roadmap. See [executive findings](analysis/executive_findings.md) and generated [summary](analysis/outputs/analysis_summary.md).

## Recommendations

1. Publish metric contracts for executive reporting: owner, trusted source, refresh target, calculation, and drill-down grain.
2. Triage requests weekly with impact, effort, manual-hours, and aging criteria; show the ranked queue and chosen delivery path.
3. Automate high-risk reconciliation and formatting steps before requesting a larger engineering build.
4. Measure active repeat viewers, drill-down use, freshness compliance, reporting errors, request cycle time, and manual hours removed.

## Outputs and views

- [KPI summary](analysis/outputs/kpi_summary.csv)
- [Prioritized request queue](analysis/outputs/prioritized_request_queue.csv)
- [Metric/source dictionary](data_dictionary.md)
- [SQL validation checks](analysis/sql_checks.sql)

## Repository structure

```text
data/                 source-style synthetic tables
analysis/             plan, findings, SQL checks, generated outputs
scripts/              deterministic generator
docs/images/          rendered evidence
```

## How to run or inspect

Requires Python 3.10+ and only the standard library.

```bash
python3 scripts/build_workbench.py
sqlite3 :memory: ".mode csv" ".import data/reporting_runs.csv reporting_runs" ".read analysis/sql_checks.sql"
```

## Caveats and limitations

This is a portfolio scenario using simulated data, not a production application. The values show how a prioritization and metric-governance operating model can be analyzed; they are not benchmarks, forecasts, or evidence about any company.
