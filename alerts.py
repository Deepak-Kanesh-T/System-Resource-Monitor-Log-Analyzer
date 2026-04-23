from config import CPU_THRESHOLD, MEMORY_THRESHOLD, DISK_THRESHOLD
from colorama import Fore

def check_alerts(cpu, memory, disk):
    if cpu > CPU_THRESHOLD:
        print(Fore.RED + f"[ALERT] High CPU Usage: {cpu}%")

    if memory > MEMORY_THRESHOLD:
        print(Fore.RED + f"[ALERT] High Memory Usage: {memory}%")

    if disk > DISK_THRESHOLD:
        print(Fore.RED + f"[ALERT] High Disk Usage: {disk}%")