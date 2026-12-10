import csv
import heapq

from config.config import (
    GENERATED_DIR,
    VEHICLE_DATA_FILE,
    CAR_CAPACITY,
    MOTORCYCLE_CAPACITY,
    CAR_TARIFF,
    MOTORCYCLE_TARIFF,
    CAR_ENTRY_GATE,
    MOTOR_ENTRY_GATE,
    CAR_EXIT_GATE,
    MOTOR_EXIT_GATE,
)


SIMULATION_LOG_FILE = GENERATED_DIR / "simulation_log.csv"


def calculate_parking_fee(duration, vehicle_type):
    hours = (duration + 59) // 60

    if vehicle_type == "Mobil":
        return hours * CAR_TARIFF

    return hours * MOTORCYCLE_TARIFF


def run_parking_simulation():
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)

    with open(
        VEHICLE_DATA_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        vehicles = list(csv.DictReader(file))

    vehicles.sort(
        key=lambda vehicle: int(vehicle["arrival_minute"])
    )

    car_capacity_used = 0
    motorcycle_capacity_used = 0

    # Menyimpan penggunaan kapasitas tertinggi
    peak_car_occupancy = 0
    peak_motorcycle_occupancy = 0

    car_departures = []
    motorcycle_departures = []

    results = []
    sequence = 0

    def process_departures_until(current_minute):
        nonlocal car_capacity_used
        nonlocal motorcycle_capacity_used

        while (
            car_departures
            and car_departures[0][0] <= current_minute
        ):
            exit_minute, _, vehicle = heapq.heappop(
                car_departures
            )

            car_capacity_used -= 1

            vehicle["exit_minute"] = exit_minute
            vehicle["exit_gate"] = CAR_EXIT_GATE

            duration = int(
                vehicle["parking_duration_minutes"]
            )

            vehicle["parking_fee"] = calculate_parking_fee(
                duration, "Mobil"
            )

        while (
            motorcycle_departures
            and motorcycle_departures[0][0] <= current_minute
        ):
            exit_minute, _, vehicle = heapq.heappop(
                motorcycle_departures
            )

            motorcycle_capacity_used -= 1

            vehicle["exit_minute"] = exit_minute
            vehicle["exit_gate"] = MOTOR_EXIT_GATE

            duration = int(
                vehicle["parking_duration_minutes"]
            )

            vehicle["parking_fee"] = calculate_parking_fee(
                duration, "Motor"
            )

    # =====================================
    # PROSES KEDATANGAN KENDARAAN
    # =====================================

    for vehicle in vehicles:
        arrival_minute = int(vehicle["arrival_minute"])

        parking_duration = int(
            vehicle["parking_duration_minutes"]
        )

        vehicle_type = vehicle["vehicle_type"]

        # Memproses kendaraan yang sudah keluar
        process_departures_until(arrival_minute)

        if vehicle_type == "Mobil":
            entry_gate = CAR_ENTRY_GATE

            if car_capacity_used < CAR_CAPACITY:
                car_capacity_used += 1

                # Memperbarui okupansi tertinggi mobil
                peak_car_occupancy = max(
                    peak_car_occupancy,
                    car_capacity_used
                )

                vehicle["status"] = "Diterima"
                vehicle["exit_gate"] = CAR_EXIT_GATE

                vehicle["exit_minute"] = (
                    arrival_minute + parking_duration
                )

                sequence += 1

                heapq.heappush(
                    car_departures,
                    (
                        vehicle["exit_minute"],
                        sequence,
                        vehicle
                    )
                )

            else:
                vehicle["status"] = "Ditolak"
                vehicle["exit_gate"] = "-"
                vehicle["exit_minute"] = "-"
                vehicle["parking_fee"] = 0

        elif vehicle_type == "Motor":
            entry_gate = MOTOR_ENTRY_GATE

            if motorcycle_capacity_used < MOTORCYCLE_CAPACITY:
                motorcycle_capacity_used += 1

                # Memperbarui okupansi tertinggi motor
                peak_motorcycle_occupancy = max(
                    peak_motorcycle_occupancy,
                    motorcycle_capacity_used
                )

                vehicle["status"] = "Diterima"
                vehicle["exit_gate"] = MOTOR_EXIT_GATE

                vehicle["exit_minute"] = (
                    arrival_minute + parking_duration
                )

                sequence += 1

                heapq.heappush(
                    motorcycle_departures,
                    (
                        vehicle["exit_minute"],
                        sequence,
                        vehicle
                    )
                )

            else:
                vehicle["status"] = "Ditolak"
                vehicle["exit_gate"] = "-"
                vehicle["exit_minute"] = "-"
                vehicle["parking_fee"] = 0

        else:
            entry_gate = "-"
            vehicle["status"] = "Jenis Tidak Dikenal"
            vehicle["exit_gate"] = "-"
            vehicle["exit_minute"] = "-"
            vehicle["parking_fee"] = 0

        vehicle["entry_gate"] = entry_gate

        vehicle["parking_fee"] = vehicle.get(
            "parking_fee", 0
        )

        results.append(vehicle)

    # Memproses seluruh kendaraan yang masih parkir
    process_departures_until(float("inf"))

    # =====================================
    # MENYIMPAN HASIL SIMULASI
    # =====================================

    fieldnames = [
        "vehicle_id",
        "vehicle_type",
        "arrival_minute",
        "parking_duration_minutes",
        "entry_gate",
        "exit_gate",
        "exit_minute",
        "status",
        "parking_fee",
    ]

    with open(
        SIMULATION_LOG_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    # =====================================
    # PERHITUNGAN HASIL SIMULASI
    # =====================================

    total = len(results)

    accepted = sum(
        1 for v in results
        if v["status"] == "Diterima"
    )

    rejected = sum(
        1 for v in results
        if v["status"] == "Ditolak"
    )

    car_accepted = sum(
        1 for v in results
        if v["vehicle_type"] == "Mobil"
        and v["status"] == "Diterima"
    )

    car_rejected = sum(
        1 for v in results
        if v["vehicle_type"] == "Mobil"
        and v["status"] == "Ditolak"
    )

    motor_accepted = sum(
        1 for v in results
        if v["vehicle_type"] == "Motor"
        and v["status"] == "Diterima"
    )

    motor_rejected = sum(
        1 for v in results
        if v["vehicle_type"] == "Motor"
        and v["status"] == "Ditolak"
    )

    total_revenue = sum(
        int(v["parking_fee"])
        for v in results
    )

    # =====================================
    # MENAMPILKAN HASIL SIMULASI
    # =====================================

    print("\n======================= HASIL SIMULASI PARKIR =======================")

    print(
        f"{'ID':<12}"
        f"{'Jenis':<10}"
        f"{'Datang':<10}"
        f"{'Durasi':<10}"
        f"{'Gate Masuk':<24}"
        f"{'Gate Keluar':<24}"
        f"{'Status':<12}"
        f"{'Tarif':>12}"
    )

    print("-" * 90)

    for vehicle in results:
        print(
            f"{vehicle['vehicle_id']:<12}"
            f"{vehicle['vehicle_type']:<10}"
            f"{vehicle['arrival_minute']:<10}"
            f"{vehicle['parking_duration_minutes']:<10}"
            f"{vehicle['entry_gate']:<24}"
            f"{vehicle['exit_gate']:<24}"
            f"{vehicle['status']:<12}"
            f"Rp{int(vehicle['parking_fee']):>9,}"
        )

    # =====================================
    # RINGKASAN SIMULASI
    # =====================================

    print("\n======================= RINGKASAN SIMULASI =======================")

    print(f"Total kendaraan    : {total}")
    print(f"Kendaraan diterima : {accepted}")
    print(f"Kendaraan ditolak  : {rejected}")

    print("\nRINCIAN MOBIL")
    print(f"Mobil diterima     : {car_accepted}")
    print(f"Mobil ditolak      : {car_rejected}")

    print("\nRINCIAN MOTOR")
    print(f"Motor diterima     : {motor_accepted}")
    print(f"Motor ditolak      : {motor_rejected}")

    print("\nPENGGUNAAN KAPASITAS TERTINGGI")

    print(
        f"Mobil              : "
        f"{peak_car_occupancy}/{CAR_CAPACITY} slot"
    )

    print(
        f"Motor              : "
        f"{peak_motorcycle_occupancy}/{MOTORCYCLE_CAPACITY} slot"
    )

    print("\nTOTAL PENDAPATAN")
    print(f"Rp{total_revenue:,}")

    print("\nHASIL PENYIMPANAN")
    print("Simulasi berhasil disimpan.")
    print(f"File: {SIMULATION_LOG_FILE}")


if __name__ == "__main__":
    run_parking_simulation()
