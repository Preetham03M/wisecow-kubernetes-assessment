# system health check
import os
import shutil
import time


def get_cpu():

    def read():
        f = open("/proc/stat")
        values = list(map(int, f.readline().split()[1:]))
        f.close()
        return values[3] + values[4], sum(values)

    idle1, total1 = read()
    time.sleep(1)
    idle2, total2 = read()
    return 100 * (1 - (idle2 - idle1) / (total2 - total1))


def get_memory():
    data = {}
    f = open("/proc/meminfo")
    for line in f:
        name, value = line.split(":", 1)
        data[name] = int(value.split()[0])
    f.close()
    used = data["MemTotal"] - data["MemAvailable"]
    return used / data["MemTotal"] * 100


cpu = get_cpu()
memory = get_memory()
disk = shutil.disk_usage("/")
disk_used = disk.used / disk.total * 100
processes = len([x for x in os.listdir("/proc") if x.isdigit()])

print("CPU usage:", round(cpu, 1), "%")
print("Memory usage:", round(memory, 1), "%")
print("Disk usage:", round(disk_used, 1), "%")
print("Running processes:", processes)

alerts = []
if cpu > 80:
    alerts.append("CPU is high")
if memory > 80:
    alerts.append("Memory is high")
if disk_used > 80:
    alerts.append("Disk is almost full")
if processes > 500:
    alerts.append("Too many processes")

if alerts:
    for alert in alerts:
        print("ALERT:", alert)
    log = open("system_health.log", "a")
    for alert in alerts:
        log.write(alert + "\n")
    log.close()
else:
    print("System is healthy")
