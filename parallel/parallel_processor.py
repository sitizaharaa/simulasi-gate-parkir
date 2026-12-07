import csv
import time
import multiprocessing
import statistics

from config.config import GENERATED_DIR
from parallel.performance_monitor import PerformanceMonitor

SIMULATION_LOG_FILE = GENERATED_DIR / "simulation_log.csv"
PERFORMANCE_FILE = GENERATED_DIR / "performance_results.csv"

WORKER_SCENARIOS = [1, 2, 4]
REPEAT_EXPERIMENT = 3


def analyze_chunk(vehicles):
    result = {
        "total": 0,
        "accepted": 0,
        "rejected": 0,
        "vehicle_types": {},
        "hourly_arrivals": {},
        "revenue": 0,
        "car_events": [],
        "motorcycle_events": [],
    }

    for vehicle in vehicles:
        vehicle_type = vehicle["vehicle_type"]
        status = vehicle["status"]

        arrival_minute = int(vehicle["arrival_minute"])
        hour = (arrival_minute % 1440) // 60

        result["total"] += 1

        result["vehicle_types"][vehicle_type] = (
            result["vehicle_types"].get(vehicle_type, 0) + 1
        )

        result["hourly_arrivals"][hour] = (
            result["hourly_arrivals"].get(hour, 0) + 1
        )

        if status == "Diterima":
            result["accepted"] += 1
            result["revenue"] += int(vehicle["parking_fee"])

            exit_minute = int(vehicle["exit_minute"])

            if vehicle_type == "Mobil":
                result["car_events"].append((arrival_minute, 1))
                result["car_events"].append((exit_minute, -1))

            elif vehicle_type == "Motor":
                result["motorcycle_events"].append((arrival_minute, 1))
                result["motorcycle_events"].append((exit_minute, -1))

        elif status == "Ditolak":
            result["rejected"] += 1

    return result


def merge_results(partial_results):
    combined = {
        "total": 0,
        "accepted": 0,
        "rejected": 0,
        "vehicle_types": {},
        "hourly_arrivals": {},
        "revenue": 0,
        "car_events": [],
        "motorcycle_events": [],
    }

    for result in partial_results:
        combined["total"] += result["total"]
        combined["accepted"] += result["accepted"]
        combined["rejected"] += result["rejected"]
        combined["revenue"] += result["revenue"]

        for vehicle_type, count in result["vehicle_types"].items():
            combined["vehicle_types"][vehicle_type] = (
                combined["vehicle_types"].get(vehicle_type, 0) + count
            )

        for hour, count in result["hourly_arrivals"].items():
            combined["hourly_arrivals"][hour] = (
                combined["hourly_arrivals"].get(hour, 0) + count
            )

        combined["car_events"].extend(result["car_events"])
        combined["motorcycle_events"].extend(
            result["motorcycle_events"]
        )

    return combined


def load_simulation_data():
    with open(
        SIMULATION_LOG_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        return list(reader)


def run_experiment(vehicles, worker_count):
    monitor = PerformanceMonitor()

    monitor.start()

    if worker_count == 0:
        result = analyze_chunk(vehicles)

    elif not vehicles:
        result = analyze_chunk([])

    else:
        chunk_size = (
            len(vehicles) + worker_count - 1
        ) // worker_count

        chunks = [
            vehicles[i:i + chunk_size]
            for i in range(0, len(vehicles), chunk_size)
        ]

        with multiprocessing.Pool(
            processes=worker_count
        ) as pool:
            partial_results = pool.map(analyze_chunk, chunks)

        result = merge_results(partial_results)

    metrics = monitor.stop(total_data=len(vehicles))

    return result, metrics


def validate_results(reference, tested_result):
    return reference == tested_result


def save_performance_results(rows):
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "scenario",
        "workers",
        "repeat",
        "execution_time",
        "cpu_usage",
        "memory_usage",
        "peak_memory",
        "throughput",
        "validation",
    ]

    with open(
        PERFORMANCE_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def calculate_median_results(all_results):
    summary = {}

    metrics = [
        "execution_time",
        "cpu_usage",
        "memory_usage",
        "peak_memory",
        "throughput",
    ]

    for scenario, results in all_results.items():
        summary[scenario] = {}

        for metric in metrics:
            values = [result[metric] for result in results]

            summary[scenario][metric] = statistics.median(values)

    return summary


def print_all_experiment_results(rows):
    print("\n========== RINCIAN SELURUH PENGUJIAN ==========\n")

    print(
        f"{'Skenario':<15}"
        f"{'Uji ke-':>9}"
        f"{'Waktu (s)':>13}"
        f"{'CPU (%)':>11}"
        f"{'RAM (MB)':>12}"
        f"{'Peak RAM':>12}"
        f"{'Throughput':>14}"
        f"{'Validasi':>13}"
    )

    print("-" * 99)

    for row in rows:
        print(
            f"{row['scenario']:<15}"
            f"{row['repeat']:>9}"
            f"{row['execution_time']:>13.6f}"
            f"{row['cpu_usage']:>11.2f}"
            f"{row['memory_usage']:>12.2f}"
            f"{row['peak_memory']:>12.2f}"
            f"{row['throughput']:>14.2f}"
            f"{row['validation']:>13}"
        )

    print("-" * 99)


def print_median_summary(summary):
    print("\n========== RINGKASAN NILAI TENGAH (MEDIAN) ==========\n")

    print(
        f"{'Skenario':<15}"
        f"{'Waktu (s)':>13}"
        f"{'CPU (%)':>12}"
        f"{'RAM (MB)':>12}"
        f"{'Peak RAM':>12}"
        f"{'Throughput':>15}"
    )

    print("-" * 79)

    for scenario, metrics in summary.items():
        print(
            f"{scenario:<15}"
            f"{metrics['execution_time']:>13.6f}"
            f"{metrics['cpu_usage']:>12.2f}"
            f"{metrics['memory_usage']:>12.2f}"
            f"{metrics['peak_memory']:>12.2f}"
            f"{metrics['throughput']:>15.2f}"
        )

    print("-" * 79)


def main():
    vehicles = load_simulation_data()

    if not vehicles:
        print("Data simulasi belum tersedia.")
        return

    print("\n========== EKSPERIMEN MULTIPROCESSING ==========")
    print(f"Total data kendaraan : {len(vehicles)}")
    print(f"Jumlah pengulangan   : {REPEAT_EXPERIMENT}")
    print("\nSkenario yang diuji:")
    print("1. Sequential (tanpa worker)")
    print("2. Multiprocessing dengan 1 Worker")
    print("3. Multiprocessing dengan 2 Worker")
    print("4. Multiprocessing dengan 4 Worker")

    scenarios = [
        ("Sequential", 0)
    ] + [
        (f"{worker} Worker", worker)
        for worker in WORKER_SCENARIOS
    ]

    all_results = {}
    saved_rows = []
    reference_result = None

    for scenario, worker_count in scenarios:
        all_results[scenario] = []

        print(f"\n\n========== SKENARIO: {scenario.upper()} ==========")

        for repeat in range(1, REPEAT_EXPERIMENT + 1):
            print(
                f"\nPengujian ke-{repeat} dari {REPEAT_EXPERIMENT}"
            )
            print(f"Metode yang diuji: {scenario}")
            print(f"Jumlah data: {len(vehicles)} kendaraan")

            result, metrics = run_experiment(
                vehicles,
                worker_count
            )

            if reference_result is None:
                reference_result = result

            is_valid = validate_results(
                reference_result,
                result
            )

            validation_status = (
                "Sesuai" if is_valid else "Tidak Sesuai"
            )

            print(f"Waktu eksekusi : {metrics['execution_time']:.6f} detik")
            print(f"CPU Usage      : {metrics['cpu_usage']:.2f}%")
            print(f"RAM Usage      : {metrics['memory_usage']:.2f} MB")
            print(f"Peak RAM       : {metrics['peak_memory']:.2f} MB")
            print(f"Throughput     : {metrics['throughput']:.2f} data/detik")
            print(f"Validasi hasil : {validation_status}")

            all_results[scenario].append(metrics)

            saved_rows.append({
                "scenario": scenario,
                "workers": worker_count,
                "repeat": repeat,
                "execution_time": metrics["execution_time"],
                "cpu_usage": metrics["cpu_usage"],
                "memory_usage": metrics["memory_usage"],
                "peak_memory": metrics["peak_memory"],
                "throughput": metrics["throughput"],
                "validation": validation_status,
            })

    save_performance_results(saved_rows)

    summary = calculate_median_results(all_results)

    print_all_experiment_results(saved_rows)
    print_median_summary(summary)

    print("\n========== HASIL VALIDASI ==========")

    if all(row["validation"] == "Sesuai" for row in saved_rows):
        print("Semua hasil analisis sesuai dengan Sequential.")
    else:
        print("Terdapat hasil analisis yang tidak sesuai.")

    print("\n========== PENYIMPANAN DATA ==========")
    print("Data eksperimen berhasil disimpan.")
    print(f"Lokasi file: {PERFORMANCE_FILE}")

    print("\nIsi file CSV:")
    print("1. Skenario pengujian")
    print("2. Jumlah worker")
    print("3. Pengulangan pengujian")
    print("4. Waktu eksekusi")
    print("5. Penggunaan CPU")
    print("6. Penggunaan RAM")
    print("7. Peak RAM")
    print("8. Throughput")
    print("9. Status validasi")


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
