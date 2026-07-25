-- SQLite-compatible quality and operational checks
-- 1. Find report runs beyond the 24-hour freshness target.
SELECT domain, COUNT(*) AS stale_runs FROM reporting_runs WHERE freshness_hours > 24 GROUP BY domain ORDER BY stale_runs DESC;
-- 2. Surface unresolved tooling requests by aging and impact.
SELECT request_type, COUNT(*) AS backlog, ROUND(AVG(age_days),1) AS average_age_days FROM tooling_requests WHERE status = 'Backlog' GROUP BY request_type ORDER BY backlog DESC;
-- 3. Compare rework by automation status.
SELECT automation_status, ROUND(100.0 * SUM(rework_flag) / COUNT(*),1) AS rework_pct FROM workflow_tasks GROUP BY automation_status;
