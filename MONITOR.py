#!/usr/bin/env python3
# monitor.py — System Health Monitor v1.0
# Simple cross-platform system resource monitor that logs usage and warns when thresholds exceeded.

import psutil
import time
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("system_health.log")
SAMPLE_INTERVAL = 5       # seconds between checks
CPU_WARN = 85.0           # percent
MEM_WARN = 85.0           # percent
DISK_WARN = 90.0          # percent (for root partition)

def human_ts():
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

def check_once():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    return cpu, mem, disk

def format_line(cpu, mem, disk):
    warn = []
    if cpu >= CPU_WARN:
        warn.append(f"CPU_HIGH({cpu}%)")
    if mem >= MEM_WARN:
        warn.append(f"MEM_HIGH({mem}%)")
    if disk >= DISK_WARN:
        warn.append(f"DISK_HIGH({disk}%)")
    flags = " | ".join(warn) if warn else "OK"
    return f"{human_ts()} | CPU: {cpu:.1f}% | MEM: {mem:.1f}% | DISK: {disk:.1f}% | {flags}\n"

def run_monitor(iterations=None):
    iterations = None if iterations is None else int(iterations)
    count = 0
    with LOG_FILE.open("a", encoding="utf-8") as fh:
        while True:
            cpu, mem, disk = check_once()
            line = format_line(cpu, mem, disk)
            fh.write(line)
            fh.flush()
            print(line.strip())
            count += 1
            if iterations is not None and count >= iterations:
                break
            time.sleep(max(0, SAMPLE_INTERVAL - 1))

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="System Health Monitor (simple)")
    p.add_argument("--interval", type=int, default=SAMPLE_INTERVAL, help="seconds between samples")
    p.add_argument("--iterations", type=int, help="number of samples to take, default: infinite")
    p.add_argument("--cpu-warn", type=float, help="CPU warn threshold percent")
    p.add_argument("--mem-warn", type=float, help="Memory warn threshold percent")
    p.add_argument("--disk-warn", type=float, help="Disk warn threshold percent")
    args = p.parse_args()

    SAMPLE_INTERVAL = args.interval or SAMPLE_INTERVAL
    if args.cpu_warn: CPU_WARN = args.cpu_warn
    if args.mem_warn: MEM_WARN = args.mem_warn
    if args.disk_warn: DISK_WARN = args.disk_warn

    run_monitor(iterations=args.iterations)