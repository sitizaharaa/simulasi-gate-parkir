import csv

from config.config import GENERATED_DIR


SIMULATION_LOG_FILE = GENERATED_DIR / "simulation_log.csv"


def analyze_parking_revenue():
    car_revenue = 0
    motorcycle_revenue = 0

    car_count = 0
    motorcycle_count = 0

    total_revenue = 0
    paying_vehicles = 0

    with open(
        SIMULATION_LOG_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for vehicle in reader:
            vehicle_type = vehicle["vehicle_type"]
            status = vehicle["status"]
            fee = int(vehicle["parking_fee"])

            if status == "Diterima":
                total_revenue += fee
                paying_vehicles += 1

                if vehicle_type == "Mobil":
                    car_revenue += fee
                    car_count += 1

                elif vehicle_type == "Motor":
                    motorcycle_revenue += fee
                    motorcycle_count += 1

    average_revenue = (
        total_revenue / paying_vehicles
        if paying_vehicles > 0 else 0
    )

    print("\n========== ANALISIS PENDAPATAN PARKIR ==========\n")

    print(
        f"{'Jenis Kendaraan':<20}"
        f"{'Jumlah':^12}"
        f"{'Pendapatan':>18}"
    )

    print("-" * 50)

    print(
        f"{'Mobil':<20}"
        f"{car_count:^12}"
        f"{'Rp ' + format(car_revenue, ','):>18}"
    )

    print(
        f"{'Motor':<20}"
        f"{motorcycle_count:^12}"
        f"{'Rp ' + format(motorcycle_revenue, ','):>18}"
    )

    print("-" * 50)

    print(
        f"{'Total':<20}"
        f"{paying_vehicles:^12}"
        f"{'Rp ' + format(total_revenue, ','):>18}"
    )

    print("\n========== RINGKASAN PENDAPATAN ==========")
    print(f"Total pendapatan        : Rp{total_revenue:,}")
    print(f"Kendaraan membayar      : {paying_vehicles}")
    print(f"Rata-rata per kendaraan : Rp{average_revenue:,.2f}")


if __name__ == "__main__":
    analyze_parking_revenue()
