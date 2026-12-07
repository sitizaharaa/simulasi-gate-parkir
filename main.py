import os
import runpy
import importlib


def bersihkan_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_menu():
    bersihkan_terminal()

    print("========================================")
    print("          SIMULASI GATE PARKIR")
    print("========================================")
    print("1. Pembuatan Data Kendaraan")
    print("2. Proses Simulasi Parkir")
    print("3. Hasil Analisis Parkir")
    print("4. Pengujian Kinerja Multiprocessing")
    print("5. Visualisasi Kinerja Sistem")
    print("6. Jalankan Seluruh Tahapan")
    print("7. Validasi Hasil")
    print("0. Keluar")
    print("========================================")


def jalankan_file(module_name):
    runpy.run_module(module_name, run_name="__main__")


def jalankan_multiprocessing():
    module_name = "parallel.parallel_processor"
    module = importlib.import_module(module_name)
    module.main()


def analisis_data():
    print("\n========== HASIL ANALISIS PARKIR ==========")

    jalankan_file("analysis.analysis_arrival")
    jalankan_file("analysis.analysis_rejection")
    jalankan_file("analysis.analysis_revenue")
    jalankan_file("analysis.analysis_capacity")


def jalankan_semua():
    bersihkan_terminal()

    print("\n========== PEMBUATAN DATA KENDARAAN ==========")
    jalankan_file("data.data_generator")

    print("\n========== PROSES SIMULASI PARKIR ==========")
    jalankan_file("simulation.parking_simulator")

    analisis_data()

    jalankan_multiprocessing()

    jalankan_file("dashboard.dashboard_performance")

    jalankan_file("validation.validation")


def main():
    while True:
        tampilkan_menu()

        pilihan = input("Pilih menu 0-7 : ").strip()

        if pilihan == "1":
            bersihkan_terminal()
            jalankan_file("data.data_generator")

        elif pilihan == "2":
            bersihkan_terminal()
            jalankan_file("simulation.parking_simulator")

        elif pilihan == "3":
            bersihkan_terminal()
            analisis_data()

        elif pilihan == "4":
            bersihkan_terminal()
            jalankan_multiprocessing()

        elif pilihan == "5":
            bersihkan_terminal()
            jalankan_file("dashboard.dashboard_performance")

        elif pilihan == "6":
            jalankan_semua()

        elif pilihan == "7":
            bersihkan_terminal()
            jalankan_file("validation.validation")

        elif pilihan == "0":
            bersihkan_terminal()
            print("Terima kasih.")
            break

        else:
            bersihkan_terminal()
            print("Pilihan tidak tersedia. Silakan masukkan pilihan 0-7.")

        input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    main()
