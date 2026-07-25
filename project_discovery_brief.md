# Project discovery brief

## JD pain point and stakeholder workflow

The role connects leadership reporting needs with tools teams can actually use. Stakeholders include executives needing trusted rollups and drill-downs, operators preparing recurring reports, data/platform partners maintaining sources, and business requesters waiting for workflow fixes. The decision is which metric contracts, self-service views, and automation requests to sequence first.

## Artifact decision

Selected: a Tier 2 data-backed analytics workbench. Rejected alternatives: a dashboard-only mockup would illustrate reporting but not metric-source definition, reproducibility, or automation prioritization; a written roadmap alone would not provide inspectable operating evidence; a full production app would be disproportionate for an early-career analyst role. The workbench is stronger because it combines source data, SQL checks, executable analysis, executive findings, and a prioritization model.

## Data-generating process and assumptions

Five synthetic source-style tables are generated deterministically: metric definitions, reporting runs, workflow tasks, tooling requests, and dashboard usage. Values simulate recurring internal work patterns (manual burden, stale data, error risk, use, and backlog). Internal telemetry is proprietary and unsuitable to claim or reproduce, so synthetic data is used honestly. The scenario assumes a mixed population of dashboards and spreadsheets and treats operational outliers as signals.
