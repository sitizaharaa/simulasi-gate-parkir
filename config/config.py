from pathlib import Path

# =====================================
# PATH PROYEK
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
GENERATED_DIR = DATA_DIR / "generated"

VEHICLE_DATA_FILE = GENERATED_DIR / "vehicle_data.csv"

# =====================================
# KONFIGURASI GATE PARKIR
# =====================================

CAR_ENTRY_GATE = "Gate 1 - Mobil Masuk"
MOTOR_ENTRY_GATE = "Gate 2 - Motor Masuk"

CAR_EXIT_GATE = "Gate 3 - Mobil Keluar"
MOTOR_EXIT_GATE = "Gate 4 - Motor Keluar"

# =====================================
# KAPASITAS PARKIR
# =====================================

CAR_CAPACITY = 150
MOTORCYCLE_CAPACITY = 150

# =====================================
# TARIF PARKIR
# =====================================

CAR_TARIFF = 5000
MOTORCYCLE_TARIFF = 2000

# =====================================
# DATA SIMULASI
# =====================================

START_DATE = "2026-01-01"

SIMULATION_DAYS = 10
VEHICLES_PER_DAY = 100

MOTORCYCLE_RATIO = 0.70
CAR_RATIO = 0.30

MIN_PARKING_DURATION = 15
MAX_PARKING_DURATION = 600

RANDOM_SEED = 42

# =====================================
# EKSPERIMEN
# =====================================

WORKER_SCENARIOS = [1, 2, 4]
REPEAT_EXPERIMENT = 3

# =====================================
# MONITORING
# =====================================

MONITOR_INTERVAL = 0.1
