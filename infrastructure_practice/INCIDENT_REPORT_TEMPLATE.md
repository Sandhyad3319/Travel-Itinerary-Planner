# Incident report — controlled Travel Planner lab

> STATUS: NOT YET EXECUTED. This is a worksheet and safe lab scenario, not a claim that an outage has already been reproduced. Fill in facts only after running the exercise.

## Exercise scenario
The local Django development server is intentionally stopped while the monitoring script is running. The monitor should report that the configured HTTP endpoint is unreachable. The server is then started again and the monitor should report recovery.

## Incident details
- Incident ID: LAB-001
- Environment: Personal Ubuntu VM / local development only
- Service: Django Travel Planner development server
- Date:
- Start time (actual):
- Detection time (actual):
- Recovery time (actual):
- Total observed impact duration:
- Severity: Low — controlled learning exercise

## 1. Impact
Describe what a user would observe while the local development server is stopped. State clearly that this was a local test and not a production incident.

## 2. Detection
- Monitoring command used:
- Exact alert log line:
- How the issue was confirmed (for example, curl result):

## 3. Root cause
Expected cause: the Django development-server process was intentionally stopped by the operator. Confirm this from your actual test; do not describe it as an unexpected crash.

## 4. Resolution
Record the exact command used to restart the Django development server and the first successful health check/log entry.

## 5. Prevention / follow-up
- Keep a service-health check running in the test environment.
- Configure an appropriate process manager for a real deployment; do not use Django's development server in production.
- Add an alert destination and escalation procedure before calling a monitoring tool production-ready.
- Document restart and log-inspection steps.

## 6. Evidence
Attach terminal screenshots or exact log excerpts. Redact secrets, tokens, email addresses and private IP details if sharing publicly.

## 7. Lessons learned
What did the monitor detect? What could it not detect? What would you improve (for example, a dedicated health endpoint, alerting on repeated failures, or application-log monitoring)?

## Sign-off
- Exercise run by:
- Evidence reviewed:
- Report completed on:
