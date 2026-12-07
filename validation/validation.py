import csv

from config.config import GENERATED_DIR

SIMULATION_FILE = GENERATED_DIR / "simulation_log.csv"
PERFORMANCE_FILE = GENERATED_DIR / "performance_results.csv"


def load_csv(file_path):
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path}")
        return []

    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        return list(csv.DictReader(file))


def validasi_simulasi():
    print("\n========== VALIDASI SIMULASI PARKIR ==========")

    data = load_csv(SIMULATION_FILE)

    if not data:
        print("Data simulasi belum tersedia.")
        return False

    total_data = len(data)

    accepted = sum(
        1 for row in data
        if row["status"] == "Diterima"
    )

    rejected = sum(
        1 for row in data
        if row["status"] == "Ditolak"
    )

    valid_count = accepted + rejected

    print(f"Total kendaraan : {total_data}")
    print(f"Kendaraan diterima : {accepted}")
    print(f"Kendaraan ditolak : {rejected}")

    if valid_count == total_data:
        print("Validasi jumlah data: Sesuai")
        return True

    print("Validasi jumlah data: Tidak Sesuai")
    return False


def validasi_eksperimen():
    print("\n========== VALIDASI EKSPERIMEN ==========")

    data = load_csv(PERFORMANCE_FILE)

    if not data:
        print("Data eksperimen belum tersedia.")
        return False

    scenarios = {
        "Sequential",
        "1 Worker",
        "2 Worker",
        "4 Worker"
    }

    all_valid = True

    for scenario in scenarios:
        scenario_data = [
            row for row in data
            if row["scenario"] == scenario
        ]

        print(f"\nSkenario: {scenario}")
        print(f"Jumlah pengujian: {len(scenario_data)}")

        if len(scenario_data) != 3:
            print("Status: Tidak Sesuai")
            all_valid = False
            continue

        validation_status = all(
            row["validation"] == "Sesuai"
            for row in scenario_data
        )

        if validation_status:
            print("Status validasi hasil: Sesuai")
        else:
            print("Status validasi hasil: Tidak Sesuai")
            all_valid = False

    return all_valid


def main():
    simulation_valid = validasi_simulasi()
    experiment_valid = validasi_eksperimen()

    print("\n========== KESIMPULAN VALIDASI ==========")

    if simulation_valid and experiment_valid:
        print("Seluruh pemeriksaan validasi berhasil.")
    else:
        print("Masih terdapat pemeriksaan yang belum sesuai.")


if __name__ == "__main__":
    main()
