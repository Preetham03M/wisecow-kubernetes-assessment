#!/usr/bin/env python3
"""Check CPU, memory, disk and process count on a Linux system."""

import argparse
import os
import shutil
import time


def cpu_usage():
    def read_cpu():
        with open("/proc/stat") as f:
            values = list(map(int, f.readline().split()[1:]))
        idle = values[3] + values[4]
        return idle, sum(values)

    idle1, total1 = read_cpu()
    time.sleep(1)
    idle2, total2 = read_cpu()
    total_diff = total2 - total1
    if total_diff == 0:
        return 0.0
    return 100 * (1 - (idle2 - idle1) / total_diff)


def memory_usage():
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            key, value = line.split(":", 1)
            info[key] = int(value.split()[0])
    used = info["MemTotal"] - info["MemAvailable"]
    return used / info["MemTotal"] * 100


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cpu-limit", type=float, default=80)
    parser.add_argument("--memory-limit", type=float, default=80)
    parser.add_argument("--disk-limit", type=float, default=80)
    parser.add_argument("--process-limit", type=int, default=500)
    parser.add_argument("--log-file", default="system_health.log")
    args = parser.parse_args()

    disk = shutil.disk_usage("/")
    metrics = {
        "CPU": (cpu_usage(), args.cpu_limit, "%"),
        "Memory": (memory_usage(), args.memory_limit, "%"),
        "Disk": (disk.used / disk.total * 100, args.disk_limit, "%"),
        "Processes": (
            sum(1 for name in os.listdir("/proc") if name.isdigit()),
            args.process_limit,
            "",
        ),
    }

    alerts = []
    for name, (value, limit, unit) in metrics.items():
        print(f"{name}: {value:.1f}{unit} (limit {limit}{unit})")
        if value > limit:
            alerts.append(f"ALERT: {name} is {value:.1f}{unit}, above {limit}{unit}")

    if alerts:
        for alert in alerts:
            print(alert)
        with open(args.log_file, "a") as log:
            log.write("\n".join(alerts) + "\n")
        return 1

    print("System health is OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
