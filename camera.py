"""Pengambilan gambar dari webcam menggunakan OpenCV."""
import sys
from datetime import datetime
from pathlib import Path

import cv2

import config


def capture_image(output_dir: Path = config.PENDING_DIR) -> Path:
    """Ambil satu foto, simpan sebagai JPG, lalu kembalikan lokasinya."""
    # CAP_DSHOW membuat kamera lebih cepat terbuka di Windows.
    backend = cv2.CAP_DSHOW if sys.platform == "win32" else cv2.CAP_ANY
    camera = cv2.VideoCapture(config.CAMERA_INDEX, backend)
    try:
        if not camera.isOpened():
            raise RuntimeError(f"Kamera index {config.CAMERA_INDEX} tidak bisa dibuka")

        # Beri waktu kamera menyesuaikan pencahayaan.
        for _ in range(config.WARMUP_FRAMES):
            camera.read()

        ok, frame = camera.read()
        if not ok:
            raise RuntimeError("Gagal membaca gambar dari kamera")
    finally:
        camera.release()

    ok, encoded = cv2.imencode(".jpg", frame)
    if not ok:
        raise RuntimeError("Gagal mengubah gambar ke format JPG")

    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"capture_{datetime.now():%Y%m%d_%H%M%S}.jpg"
    # Tulis ke file sementara dulu agar tidak ada JPG setengah jadi yang terunggah.
    temp_path = path.with_suffix(".tmp")
    temp_path.write_bytes(encoded.tobytes())
    temp_path.replace(path)
    return path
