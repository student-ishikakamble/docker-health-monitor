import docker
from tabulate import tabulate

client = docker.from_env()

def get_container_data():
    containers = client.containers.list(all=True)

    data = []

    for c in containers:
        try:
            stats = c.stats(stream=False)

            cpu = calculate_cpu(stats)
            mem = calculate_memory(stats)

            data.append([
                c.name,
                c.status,
                f"{cpu:.2f}%",
                f"{mem:.2f} MB"
            ])
        except:
            data.append([
                c.name,
                c.status,
                "N/A",
                "N/A"
            ])

    return data


def calculate_cpu(stats):
    try:
        cpu_delta = stats["cpu_stats"]["cpu_usage"]["total_usage"] - stats["precpu_stats"]["cpu_usage"]["total_usage"]
        system_delta = stats["cpu_stats"]["system_cpu_usage"] - stats["precpu_stats"]["system_cpu_usage"]

        if system_delta > 0:
            return (cpu_delta / system_delta) * 100.0
        return 0.0
    except:
        return 0.0


def calculate_memory(stats):
    try:
        mem = stats["memory_stats"]["usage"]
        return mem / (1024 * 1024)
    except:
        return 0.0


def show_dashboard():
    data = get_container_data()

    print("\n🚀 DOCKER HEALTH MONITOR\n")

    print(tabulate(
        data,
        headers=["Container", "Status", "CPU", "Memory"],
        tablefmt="grid"
    ))

    running = sum(1 for d in data if d[1] == "running")
    stopped = sum(1 for d in data if d[1] != "running")

    print("\n📊 SUMMARY")
    print(f"Running containers: {running}")
    print(f"Stopped containers: {stopped}")


if __name__ == "__main__":
    show_dashboard()