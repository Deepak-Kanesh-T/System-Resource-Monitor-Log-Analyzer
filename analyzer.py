from config import LOG_FILE

def analyze_logs():
    print("\nAnalyzing Logs...\n")

    cpu_spikes = 0
    memory_spikes = 0
    disk_spikes = 0

    with open(LOG_FILE, "r") as f:
        for line in f:
            parts = line.split(" - ")[-1]

            values = dict(item.split("=") for item in parts.split(", "))

            cpu = float(values["CPU"])
            memory = float(values["MEMORY"])
            disk = float(values["DISK"])

            if cpu > 80:
                cpu_spikes += 1
            if memory > 80:
                memory_spikes += 1
            if disk > 90:
                disk_spikes += 1

    print(f"CPU Spikes: {cpu_spikes}")
    print(f"Memory Spikes: {memory_spikes}")
    print(f"Disk Spikes: {disk_spikes}")

if __name__ == "__main__":
    analyze_logs()