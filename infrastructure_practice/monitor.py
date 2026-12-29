#!/usr/bin/env python3
"""Monitor CPU, memory, disk usage and an HTTP service; write rotating logs."""
from __future__ import annotations
import argparse
import logging
from logging.handlers import RotatingFileHandler
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen
import psutil

def configure_logging(log_file: Path) -> logging.Logger:
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("infra_monitor")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s",
                                  datefmt="%Y-%m-%d %H:%M:%S")
    handler = RotatingFileHandler(log_file, maxBytes=1_000_000,
                                  backupCount=3, encoding="utf-8")
    handler.setFormatter(formatter)
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    logger.addHandler(handler)
    logger.addHandler(console)
    return logger

def check_http_service(url: str, timeout: float) -> tuple[bool, str]:
    try:
        with urlopen(url, timeout=timeout) as response:
            return 200 <= response.status < 400, f"HTTP {response.status} from {url}"
    except HTTPError as exc:
        # A 4xx means the web server answered (the path/auth may be wrong);
        # a 5xx indicates an application/server-side failure.
        reachable = 400 <= exc.code < 500
        return reachable, f"HTTP {exc.code} (server responded) from {url}"
    except (URLError, TimeoutError, OSError) as exc:
        return False, f"Cannot reach {url}: {exc}"

def run_check(args: argparse.Namespace, logger: logging.Logger) -> None:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage(args.disk_path).percent
    logger.info("METRICS | CPU=%.1f%% | Memory=%.1f%% | Disk(%s)=%.1f%%",
                cpu, memory, args.disk_path, disk)
    for name, value, limit in (
        ("CPU", cpu, args.cpu_limit),
        ("Memory", memory, args.memory_limit),
        ("Disk", disk, args.disk_limit),
    ):
        if value >= limit:
            logger.warning("ALERT | %s usage %.1f%% is at/above %.1f%%",
                           name, value, limit)
    if args.url:
        ok, message = check_http_service(args.url, args.timeout)
        (logger.info if ok else logger.error)("%s | SERVICE | %s",
                                               "OK" if ok else "ALERT", message)
    if args.process:
        wanted = args.process.casefold()
        found = None
        try:
            for proc in psutil.process_iter(["name", "cmdline"]):
                name = proc.info.get("name") or ""
                cmd = " ".join(proc.info.get("cmdline") or [])
                if wanted in name.casefold() or wanted in cmd.casefold():
                    found = proc.pid
                    break
        except (psutil.Error, OSError) as exc:
            logger.error("Could not inspect processes: %s", exc)
        if found is None:
            logger.error("ALERT | PROCESS | '%s' was not found", args.process)
        else:
            logger.info("OK | PROCESS | '%s' is running (PID %s)", args.process, found)

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Basic host and service monitor")
    p.add_argument("--url", default="http://127.0.0.1:8000/",
                   help="HTTP health URL; empty string skips the URL check")
    p.add_argument("--process", default="", help="Optional process name/command substring")
    p.add_argument("--interval", type=int, default=30)
    p.add_argument("--timeout", type=float, default=3.0)
    p.add_argument("--cpu-limit", type=float, default=85.0)
    p.add_argument("--memory-limit", type=float, default=85.0)
    p.add_argument("--disk-limit", type=float, default=85.0)
    p.add_argument("--disk-path", default="/")
    p.add_argument("--log-file", default="logs/monitor.log")
    p.add_argument("--once", action="store_true")
    args = p.parse_args()
    if args.interval < 1:
        p.error("--interval must be at least 1 second")
    return args

def main() -> None:
    args = parse_args()
    logger = configure_logging(Path(args.log_file))
    logger.info("Monitoring started")
    try:
        while True:
            run_check(args, logger)
            if args.once:
                break
            time.sleep(args.interval)
    except KeyboardInterrupt:
        logger.info("Monitoring stopped by user")

if __name__ == "__main__":
    main()
