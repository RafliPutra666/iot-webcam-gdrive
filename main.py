"""Program utama: ambil foto webcam berkala lalu kirim ke Google Drive."""
import argparse
import logging
import sys
import time

import config
from camera import capture_image
from drive_uploader import DriveUploader


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(config.LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def upload_pending(uploader) -> None:
    """Kirim semua foto yang masih antre, dari yang paling lama."""
    for path in sorted(config.PENDING_DIR.glob("*.jpg")):
        try:
            target = uploader.upload(path)
        except Exception as error:
            logging.error("Pengiriman %s gagal, dicoba lagi nanti: %s", path.name, error)
            return
        logging.info("Foto disalin ke Google Drive: %s", target)
        config.UPLOADED_DIR.mkdir(parents=True, exist_ok=True)
        path.replace(config.UPLOADED_DIR / path.name)


def run_cycle(uploader) -> None:
    try:
        path = capture_image()
        logging.info("Foto diambil: %s", path.name)
    except Exception as error:
        logging.error("Pengambilan foto gagal: %s", error)
    # Antrean tetap diproses walaupun kamera sedang bermasalah.
    upload_pending(uploader)


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture webcam berkala ke Google Drive")
    parser.add_argument("--interval", type=int, default=config.INTERVAL_SECONDS,
                        help="jeda antar foto dalam detik (default: %(default)s)")
    parser.add_argument("--sekali", action="store_true",
                        help="ambil dan kirim satu kali saja, lalu keluar")
    args = parser.parse_args()
    if args.interval < 1:
        parser.error("--interval minimal 1 detik")

    setup_logging()
    config.PENDING_DIR.mkdir(parents=True, exist_ok=True)

    uploader = DriveUploader()
    try:
        logging.info("Folder tujuan: %s", uploader.connect())
    except FileNotFoundError as error:
        logging.error("%s", error)
        sys.exit(1)

    logging.info("Program berjalan, interval %d detik. Tekan Ctrl+C untuk berhenti.",
                 args.interval)
    next_run = time.monotonic()
    try:
        while True:
            run_cycle(uploader)
            if args.sekali:
                break
            # Jadwal dihitung dari waktu mulai agar lama proses tidak menggeser interval.
            next_run += args.interval
            while next_run <= time.monotonic():
                next_run += args.interval
            time.sleep(max(0, next_run - time.monotonic()))
    except KeyboardInterrupt:
        logging.info("Program dihentikan")


if __name__ == "__main__":
    main()
