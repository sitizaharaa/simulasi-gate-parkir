import csv
from collections import Counter

from config.config import GENERATED_DIR


SIMULATION_LOG_FILE = GENERATED_DIR / "simulation_log.csv"


def analyze_vehicle_rejection():
    status_counts = Counter()
    rejection_by_type = Counter()

    total_vehicles = 0
    accepted = 0
    rejected = 0

    with open(
        SIMULATION_LOG_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for vehicle in reader:
            total_vehicles += 1

            status = vehicle["status"]
            vehicle_type = vehicle["vehicle_type"]

            status_counts[status] += 1

            if status == "Diterima":
                accepted += 1

            elif status == "Ditolak":
                rejected += 1
                rejection_by_type[vehicle_type] += 1

    rejection_percentage = (
        (rejected / total_vehicles) * 100
        if total_vehicles > 0 else 0
    )

    print("\n===== PENERIMAAN DAN PENOLAKAN =====")

    print(f"{'Status Kendaraan':<25}{'Jumlah':>10}")
    print("-" * 35)

    for status, count in sorted(status_counts.items()):
        print(f"{status:<25}{count:>10}")

    print("-" * 35)
    print(f"{'Total Kendaraan':<25}{total_vehicles:>10}")

    print("\n==== PENOLAKAN BERDASARKAN JENIS ====")

    print(f"{'Jenis Kendaraan':<25}{'Ditolak':>10}")
    print("-" * 35)

    for vehicle_type in ["Mobil", "Motor"]:
        print(
            f"{vehicle_type:<25}"
            f"{rejection_by_type[vehicle_type]:>10}"
        )

    print("-" * 35)

    print("\n======= RINGKASAN ========")
    print(f"Total kendaraan    : {total_vehicles}")
    print(f"Kendaraan diterima : {accepted}")
    print(f"Kendaraan ditolak  : {rejected}")
    print(f"Persentase ditolak : {rejection_percentage:.2f}%")


if __name__ == "__main__":
    analyze_vehicle_rejection()
