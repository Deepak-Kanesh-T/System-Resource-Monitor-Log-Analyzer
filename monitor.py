import psutil
import time
from logger import log_data
from alerts import check_alerts
from config import INTERVAL
from colorama import Fore, init

init(autoreset=True)

def get_system_stats():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    return cpu, memory, disk

def display(cpu, memory, disk):
    print(Fore.GREEN + f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

def run_monitor():
    print("Starting System Monitor...\n")
    while True:
        cpu, memory, disk = get_system_stats()

        display(cpu, memory, disk)

        log_entry = f"CPU={cpu}, MEMORY={memory}, DISK={disk}"
        log_data(log_entry)

        check_alerts(cpu, memory, disk)

        time.sleep(INTERVAL)

if __name__ == "__main__":
    run_monitor()