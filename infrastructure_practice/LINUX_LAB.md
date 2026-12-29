# Linux server practice — Django Travel Planner

This is a practice runbook, not proof that the application has already run on Linux. The repository is a Django project (manage.py, travel_planner/, Django 4.2.7). The existing README describes Flask, so follow these Django steps.

## 1. Prepare an Ubuntu VM

Use an Ubuntu 22.04/24.04 VM in VirtualBox or another hypervisor. Take a snapshot before changing system configuration. Keep the development server private; do not expose it to the public internet.

    sudo apt update
    sudo apt install -y python3 python3-venv python3-pip git
    git clone https://github.com/Sandhyad3319/Travel-Itinerary-Planner.git
    cd Travel-Itinerary-Planner
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    pip install -r infrastructure_practice/requirements-monitoring.txt

If the app needs environment variables, create a local .env using your own values. Never commit API keys, passwords or .env.

## 2. Check and start Django

    python manage.py check
    python manage.py migrate
    python manage.py runserver 127.0.0.1:8000

Keep the server running in this terminal. Open a second terminal and test it:

    curl -I http://127.0.0.1:8000/

A Django 404 at the root still proves that the web server responded. Use a valid route from the project if one is available.

## 3. Run the monitoring script

From the repository root, in a second terminal:

    source .venv/bin/activate
    python infrastructure_practice/monitor.py --url http://127.0.0.1:8000/ --interval 10

For one check:

    python infrastructure_practice/monitor.py --url http://127.0.0.1:8000/ --once

View logs:

    tail -f logs/monitor.log

Stop the monitor with Ctrl+C. Logs are local and should not be committed.

## 4. Practise Linux operations

| Skill | Command |
|---|---|
| Current directory/files | pwd, ls -la |
| Running processes | ps aux, pgrep -af manage.py |
| Live resource use | top |
| Disk space | df -h |
| Memory | free -h |
| Listening ports | ss -ltnp |
| File permissions | ls -l, chmod 640 filename |
| File metadata | stat filename |
| Recent system logs | journalctl -n 50 --no-pager |
| Follow system logs | sudo journalctl -f |

Do not use chmod 777. Give only the permissions needed.

## 5. Controlled service-failure exercise

Only do this with your own local test server:

1. Start Django using the command in section 2.
2. Start the monitor in section 3.
3. Record the time and confirm the service is reachable.
4. Stop Django with Ctrl+C in its terminal.
5. Observe the monitor's service alert and note the timestamp.
6. Start Django again with the same command.
7. Observe the monitor return to an OK status.
8. Record actual timestamps, messages and recovery time in INCIDENT_REPORT_TEMPLATE.md.

This simulates an application process stopping. It is not a production outage.

## 6. Evidence checklist

- [ ] Screenshot of Ubuntu VM and python manage.py check passing
- [ ] Screenshot of Django responding to curl
- [ ] Screenshot of monitor metrics
- [ ] Log excerpt showing service alert after stopping Django
- [ ] Log excerpt showing recovery after restarting Django
- [ ] Notes explaining ps, df, free, ss, permissions and logs
