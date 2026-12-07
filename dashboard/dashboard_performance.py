import csv
import statistics
import matplotlib.pyplot as plt

from config.config import GENERATED_DIR

PERFORMANCE_FILE = GENERATED_DIR / "performance_results.csv"
DASHBOARD_FILE = GENERATED_DIR / "dashboard_performance.png"


def load_performance_data():
    if not PERFORMANCE_FILE.exists():
        print("Data hasil eksperimen belum ditemukan.")
        print("Jalankan parallel_processor.py terlebih dahulu.")
        return []

    with open(
        PERFORMANCE_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        return list(reader)


def calculate_median(data):
    scenarios = {}

    for row in data:
        scenario = row["scenario"]

        if scenario not in scenarios:
            scenarios[scenario] = {
                "execution_time": [],
                "cpu_usage": [],
                "memory_usage": [],
                "throughput": []
            }

        for metric in scenarios[scenario]:
            scenarios[scenario][metric].append(
                float(row[metric])
            )

    median_results = {}

    for scenario, metrics in scenarios.items():
        median_results[scenario] = {}

        for metric, values in metrics.items():
            median_results[scenario][metric] = (
                statistics.median(values)
            )

    return median_results


def create_dashboard(results):
    scenarios = list(results.keys())

    execution_times = [
        results[s]["execution_time"]
        for s in scenarios
    ]

    cpu_usages = [
        results[s]["cpu_usage"]
        for s in scenarios
    ]

    memory_usages = [
        results[s]["memory_usage"]
        for s in scenarios
    ]

    throughputs = [
        results[s]["throughput"]
        for s in scenarios
    ]

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    fig.suptitle(
        "Dashboard Perbandingan Kinerja Multiprocessing",
        fontsize=16,
        fontweight="bold"
    )

    chart_data = [
        (
            axes[0, 0],
            execution_times,
            "Waktu Eksekusi",
            "Waktu (detik)"
        ),
        (
            axes[0, 1],
            cpu_usages,
            "Penggunaan CPU",
            "CPU (%)"
        ),
        (
            axes[1, 0],
            memory_usages,
            "Penggunaan RAM",
            "RAM (MB)"
        ),
        (
            axes[1, 1],
            throughputs,
            "Throughput",
            "Data per detik"
        )
    ]

    for ax, values, title, ylabel in chart_data:
        bars = ax.bar(scenarios, values)

        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.set_xlabel("Skenario")
        ax.tick_params(axis="x", rotation=15)
        ax.grid(axis="y", linestyle="--", alpha=0.4)

        for bar, value in zip(bars, values):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{value:.2f}",
                ha="center",
                va="bottom",
                fontsize=9
            )

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    GENERATED_DIR.mkdir(parents=True, exist_ok=True)

    plt.savefig(
        DASHBOARD_FILE,
        dpi=300,
        bbox_inches="tight"
    )

    print("\nDashboard berhasil dibuat.")
    print(f"Lokasi gambar: {DASHBOARD_FILE}")

    plt.show()


def main():
    data = load_performance_data()

    if not data:
        return

    results = calculate_median(data)

    print("\n========== RINGKASAN KINERJA ==========\n")

    for scenario, metrics in results.items():
        print(f"\n{scenario}")
        print(
            f"Waktu eksekusi : "
            f"{metrics['execution_time']:.6f} detik"
        )
        print(
            f"Penggunaan CPU : "
            f"{metrics['cpu_usage']:.2f}%"
        )
        print(
            f"Penggunaan RAM : "
            f"{metrics['memory_usage']:.2f} MB"
        )
        print(
            f"Throughput     : "
            f"{metrics['throughput']:.2f} data/detik"
        )

    create_dashboard(results)


if __name__ == "__main__":
    main()
