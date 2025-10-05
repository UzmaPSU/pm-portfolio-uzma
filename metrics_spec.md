# Metrics Dashboard Spec
## KPIs
- Activation, retention, DAU/WAU, NPS, task success
## Events
- event_name, user_id, properties
## Sample SQL
```sql
-- Activation (first 7 days)
SELECT COUNT(DISTINCT user_id)
FROM events
WHERE event_name='completed_core_action'
  AND event_time <= signup_time + INTERVAL '7 DAY';
```
