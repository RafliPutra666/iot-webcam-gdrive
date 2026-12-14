"""Kirim foto ke Google Drive lewat folder Google Drive for desktop."""
import shutil
import string
from pathlib import Path

import config

DRIVE_NAMES = ("My Drive", "Drive Saya")


def find_drive_root() -> Path:
    """Cari folder Google Drive di komputer ini."""
    if config.DRIVE_ROOT:
        root = Path(config.DRIVE_ROOT)
        if root.is_dir():
            return root
        raise FileNotFoundError(f"DRIVE_ROOT di config.py tidak ada: {root}")

    bases = [Path(f"{letter}:/") for letter in string.ascii_uppercase[3:]]  # D: s.d. Z:
    bases.append(Path.home())
    for base in bases:
        for name in DRIVE_NAMES:
            if (base / name).is_dir():
                return base / name
    raise FileNotFoundError(
        "Folder Google Drive tidak ditemukan. Pastikan Google Drive for desktop "
        "sudah terpasang dan login, atau isi DRIVE_ROOT di config.py."
    )


class DriveUploader:
    def __init__(self):
        self.root = None

    def connect(self) -> Path:
        """Dipanggil sekali saat program dimulai."""
        self.root = find_drive_root()
        return self.root / config.DRIVE_FOLDER_NAME

    def upload(self, path: Path) -> Path:
        """Salin satu foto ke folder Drive dan kembalikan lokasi salinannya."""
        # Kalau drive hilang (aplikasi ditutup), jangan membuat folder tiruan.
        if not self.root.is_dir():
            raise FileNotFoundError(f"Google Drive tidak tersedia: {self.root}")
        folder = self.root / config.DRIVE_FOLDER_NAME
        folder.mkdir(exist_ok=True)
        target = folder / path.name
        shutil.copyfile(path, target)
        return target
