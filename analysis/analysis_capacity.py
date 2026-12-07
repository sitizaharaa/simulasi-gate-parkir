import csv

from config.config import (
    GENERATED_DIR,
    CAR_CAPACITY,
    MOTORCYCLE_CAPACITY,
)

SIMULATION_LOG_FILE = GENERATED_DIR / "simulation_log.csv"


def analyze_parking_capacity():
    with open(
        SIMULATION_LOG_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        vehicles = list(reader)

    if not vehicles:
        print("Data simulasi belum tersedia.")
        return

    # Menentukan akhir waktu simulasi berdasarkan kedatangan terakhir
    max_simulation_minute = max(
        int(vehicle["arrival_minute"])
        for vehicle in vehicles
    )

    car_events = []
    motorcycle_events = []

    car_accepted = 0
    motorcycle_accepted = 0

    car_exited = 0
    motorcycle_exited = 0

    car_still_parked = 0
    motorcycle_still_parked = 0

    for vehicle in vehicles:
        if vehicle["status"] != "Diterima":
            continue

        arrival_minute = int(vehicle["arrival_minute"])
        exit_minute = int(vehicle["exit_minute"])

        if vehicle["vehicle_type"] == "Mobil":
            car_accepted += 1
            car_events.append((arrival_minute, 1))
            car_events.append((exit_minute, -1))

            if exit_minute <= max_simulation_minute:
                car_exited += 1
            else:
                car_still_parked += 1

        elif vehicle["vehicle_type"] == "Motor":
            motorcycle_accepted += 1
            motorcycle_events.append((arrival_minute, 1))
            motorcycle_events.append((exit_minute, -1))

            if exit_minute <= max_simulation_minute:
                motorcycle_exited += 1
            else:
                motorcycle_still_parked += 1

    def calculate_peak_occupancy(events):
        current_occupancy = 0
        peak_occupancy = 0

        events.sort(key=lambda event: (event[0], event[1]))

        for minute, change in events:
            current_occupancy += change
            peak_occupancy = max(
                peak_occupancy,
                current_occupancy
            )

        return peak_occupancy

    car_peak = calculate_peak_occupancy(car_events)
    motorcycle_peak = calculate_peak_occupancy(motorcycle_events)

    car_usage = (car_peak / CAR_CAPACITY) * 100
    motorcycle_usage = (
        motorcycle_peak / MOTORCYCLE_CAPACITY
    ) * 100

    car_remaining = CAR_CAPACITY - car_peak
    motorcycle_remaining = MOTORCYCLE_CAPACITY - motorcycle_peak

    print("\n========== ANALISIS KAPASITAS PARKIR ==========\n")

    print(f"{'KETERANGAN':<38}{'MOBIL':>10}{'MOTOR':>10}")
    print("=" * 58)

    print(f"{'Kapasitas tersedia':<38}{CAR_CAPACITY:>10}{MOTORCYCLE_CAPACITY:>10}")
    print(f"{'Total kendaraan masuk':<38}{car_accepted:>10}{motorcycle_accepted:>10}")
    print(f"{'Total kendaraan keluar':<38}{car_exited:>10}{motorcycle_exited:>10}")
    print(f"{'Kendaraan masih parkir':<38}{car_still_parked:>10}{motorcycle_still_parked:>10}")
    print(f"{'Penggunaan parkir tertinggi':<38}{car_peak:>10}{motorcycle_peak:>10}")
    print(f"{'Slot tersedia saat terpadat':<38}{car_remaining:>10}{motorcycle_remaining:>10}")
    print(f"{'Persentase penggunaan tertinggi':<37}{car_usage:>9.2f}%{motorcycle_usage:>9.2f}%")

    print("=" * 58)


if __name__ == "__main__":
    analyze_parking_capacity()
