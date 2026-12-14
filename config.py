"""Pengaturan program. Ubah nilai di sini sesuai kebutuhan."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Jadwal dan kamera
INTERVAL_SECONDS = 300      # 300 detik = 5 menit
CAMERA_INDEX = 0            # 0 = webcam utama, 1 = webcam kedua
WARMUP_FRAMES = 20          # frame awal yang dibuang agar foto tidak gelap

# Penyimpanan lokal
PENDING_DIR = BASE_DIR / "captures" / "pending"     # menunggu dikirim
UPLOADED_DIR = BASE_DIR / "captures" / "uploaded"   # sudah disalin ke Drive
LOG_FILE = BASE_DIR / "app.log"

# Google Drive for desktop
# Biarkan None agar dicari otomatis. Kalau tidak ketemu, isi sendiri,
# misalnya: DRIVE_ROOT = r"G:\My Drive"
DRIVE_ROOT = None
DRIVE_FOLDER_NAME = "IoT-Webcam"
