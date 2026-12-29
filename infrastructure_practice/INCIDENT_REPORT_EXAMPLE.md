# Sample incident report — controlled HTTP service lab

> Scope: This is a controlled test in an isolated assistant-side Linux container using Python's temporary HTTP server on localhost. It is not the user's Travel Planner, not their Ubuntu VM, and not a production incident.

## Incident details

- Incident ID: LAB-HTTP-001
- Date: 2026-12-29
- Environment: Isolated Linux container, localhost only
- Service under test: Python http.server on 127.0.0.1:8766
- Monitoring tool: infrastructure_practice/monitor.py
- Detection time in monitor log: 2026-12-29 05:25:46 UTC
- Recovery confirmed in monitor log: 2026-12-29 05:25:49 UTC
- Total outage duration: Not measured precisely; do not infer from the check timestamps.
- Severity: Low — intentionally controlled local exercise

## 1. Impact

The local HTTP endpoint became unavailable while the temporary test server process was stopped. Only the disposable localhost test endpoint was affected. No external users or production systems were involved.

## 2. Detection

The monitoring script recorded:

- Healthy check at 2026-12-29 05:25:42 UTC: HTTP 200 from http://127.0.0.1:8766/
- Failure check at 2026-12-29 05:25:46 UTC: ALERT — connection refused
- Recovery check at 2026-12-29 05:25:49 UTC: HTTP 200 from http://127.0.0.1:8766/

## 3. Root cause

The operator intentionally stopped the temporary Python HTTP server process to test service monitoring. This was an expected test action, not an unexpected application failure.

## 4. Resolution

The temporary HTTP server was started again. The monitoring script then received HTTP 200, confirming that the endpoint was reachable.

## 5. Prevention / follow-up

- Keep a service-health check running for the application being monitored.
- Use a dedicated health endpoint where possible.
- Configure real alert delivery and escalation before using the monitor operationally.
- Repeat this controlled exercise on the user's Ubuntu VM with the Django Travel Planner before describing that specific project activity as completed.
- Do not use Django's development server as a production deployment server.

## 6. Evidence limitations

The monitor's syntax check and HTTP healthy/down/recovered behaviour were tested in an isolated Linux container. CPU, memory and disk metrics were collected during the checks. The user's Django application has not been started in a Linux VM as part of this test, and the user's VM setup remains pending.
