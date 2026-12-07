import csv
from collections import Counter

from config.config import GENERATED_DIR


SIMULATION_LOG_FILE = GENERATED_DIR / "simulation_log.csv"


def analyze_vehicle_arrivals():
    vehicle_counts = Counter()
    hourly_counts = Counter()

    total_vehicles = 0

    with open(
        SIMULATION_LOG_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for vehicle in reader:
            vehicle_type = vehicle["vehicle_type"]
            arrival_minute = int(vehicle["arrival_minute"])

            vehicle_counts[vehicle_type] += 1

            hour = (arrival_minute % 1440) // 60
            hourly_counts[hour] += 1

            total_vehicles += 1

    print("\n=== KEDATANGAN KENDARAAN ====")

    print(f"{'Jenis Kendaraan':<20}{'Jumlah':>10}")
    print("-" * 30)

    for vehicle_type, count in sorted(vehicle_counts.items()):
        print(f"{vehicle_type:<20}{count:>10}")

    print("-" * 30)
    print(f"{'Total Kendaraan':<20}{total_vehicles:>10}")

    print("\n==== KEDATANGAN BERDASARKAN JAM ====")

    print(f"{'Jam':<15}{'Jumlah Kendaraan':>20}")
    print("-" * 35)

    for hour in range(24):
        print(f"{hour:02d}.00 - {hour:02d}.59{hourly_counts[hour]:>12}")

    busiest_hour = max(hourly_counts, key=hourly_counts.get)

    print("-" * 35)
    print(
        f"Jam paling ramai: "
        f"{busiest_hour:02d}.00 - {busiest_hour:02d}.59"
    )
    print(f"Jumlah kendaraan: {hourly_counts[busiest_hour]}")


if __name__ == "__main__":
    analyze_vehicle_arrivals()
