import csv
import random

from config.config import (
    GENERATED_DIR,
    VEHICLE_DATA_FILE,
    MOTORCYCLE_RATIO,
    CAR_RATIO,
    MIN_PARKING_DURATION,
    MAX_PARKING_DURATION,
    RANDOM_SEED
)


def generate_vehicle_data(days=10, vehicles_per_day=100):
    random.seed(RANDOM_SEED)

    # Membuat folder penyimpanan jika belum tersedia
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)

    total_vehicles = days * vehicles_per_day
    total_minutes = days * 24 * 60

    vehicle_data = []

    # Membuat data kendaraan
    for i in range(1, total_vehicles + 1):
        vehicle_type = random.choices(
            ["Motor", "Mobil"],
            weights=[MOTORCYCLE_RATIO, CAR_RATIO],
            k=1
        )[0]

        arrival_minute = random.randint(0, total_minutes - 1)

        parking_duration = random.randint(
            MIN_PARKING_DURATION,
            MAX_PARKING_DURATION
        )

        vehicle = {
            "vehicle_id": f"V{i:07d}",
            "vehicle_type": vehicle_type,
            "arrival_minute": arrival_minute,
            "parking_duration_minutes": parking_duration
        }

        vehicle_data.append(vehicle)

    # Mengurutkan kendaraan berdasarkan waktu kedatangan
    vehicle_data.sort(key=lambda x: x["arrival_minute"])

    # Menyimpan data ke CSV
    with open(
        VEHICLE_DATA_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        fieldnames = [
            "vehicle_id",
            "vehicle_type",
            "arrival_minute",
            "parking_duration_minutes"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(vehicle_data)

    # Menghitung jumlah kendaraan berdasarkan jenis
    total_motor = sum(
        1 for vehicle in vehicle_data
        if vehicle["vehicle_type"] == "Motor"
    )

    total_mobil = sum(
        1 for vehicle in vehicle_data
        if vehicle["vehicle_type"] == "Mobil"
    )

    # Menampilkan seluruh data kendaraan
    print("\n======================= DATA KENDARAAN ======================")
    print(
        f"{'ID Kendaraan':<15}"
        f"{'Jenis':<12}"
        f"{'Kedatangan':<18}"
        f"{'Durasi Parkir':<15}"
    )
    print("-" * 60)

    for vehicle in vehicle_data:
        print(
            f"{vehicle['vehicle_id']:<15}"
            f"{vehicle['vehicle_type']:<12}"
            f"{vehicle['arrival_minute']:<18}"
            f"{vehicle['parking_duration_minutes']:<15}"
        )

    # Menampilkan ringkasan data secara otomatis
    print("\n========== RINGKASAN DATA KENDARAAN ==========")
    print(f"Periode simulasi       : {days} hari")
    print(f"Kendaraan per hari     : {vehicles_per_day}")
    print(f"Total kendaraan        : {len(vehicle_data)}")
    print(f"Jumlah motor           : {total_motor}")
    print(f"Jumlah mobil           : {total_mobil}")
    print(f"Data berhasil disimpan : {VEHICLE_DATA_FILE}")

    return vehicle_data


if __name__ == "__main__":
    generate_vehicle_data(
        days=1,
        vehicles_per_day=400
    )
