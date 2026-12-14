# Capture Webcam Berkala ke Google Drive

Program Python yang mengambil foto dari webcam setiap 5 menit dan mengirimkannya ke folder `IoT-Webcam` di Google Drive.

Alur: Webcam (sensor) → Laptop (edge device) → folder Google Drive for desktop → Internet → Google Drive (cloud)

Program Python menyalin foto ke folder Google Drive di laptop, lalu aplikasi Google Drive for desktop yang mengunggahnya ke cloud. Tidak perlu Google Cloud Console atau `credentials.json`.

## 1. Pasang Google Drive for desktop (sekali saja)

1. Unduh dari https://www.google.com/drive/download/ lalu pasang.
2. Login dengan akun Google yang akan menerima foto.
3. Buka File Explorer. Harus muncul drive Google (biasanya `G:`) berisi folder `My Drive` atau `Drive Saya`.

## 2. Pasang library

Butuh Python 3.10 atau lebih baru. Jalankan di dalam folder proyek:

```powershell
python -m pip install -r requirements.txt
```

## 3. Jalankan

Uji satu kali:

```powershell
python main.py --sekali
```

Uji cepat dengan jeda 10 detik:

```powershell
python main.py --interval 10
```

Mode normal (setiap 5 menit):

```powershell
python main.py
```

Tekan `Ctrl+C` untuk berhenti.

## Struktur

| File | Fungsi |
| --- | --- |
| `main.py` | Penjadwalan, antrean, logging |
| `camera.py` | Ambil gambar dari webcam |
| `drive_uploader.py` | Cari folder Google Drive dan salin foto |
| `config.py` | Pengaturan |
| `captures/pending/` | Foto yang belum terkirim |
| `captures/uploaded/` | Foto yang sudah disalin ke Drive |
| `app.log` | Catatan aktivitas |

## Jika ada masalah

- **Folder Google Drive tidak ditemukan:** pastikan aplikasinya berjalan dan sudah login, atau isi `DRIVE_ROOT` di `config.py`.
- **Kamera tidak bisa dibuka:** tutup aplikasi lain yang memakai kamera (Zoom, Teams), atau ubah `CAMERA_INDEX` di `config.py`. Cek juga izin kamera di Settings → Privacy & security → Camera.
- **Internet putus:** foto tetap tersimpan di folder Drive dan diunggah aplikasi setelah internet kembali.
- **Aplikasi Google Drive ditutup:** jalankan lagi. Jangan tutup selama pengambilan data.
- **Laptop sleep:** program ikut berhenti sementara. Matikan sleep selama pengambilan data.

## Catatan

Pesan "disalin ke Google Drive" di log berarti foto sudah ada di folder Drive. Untuk memastikan sudah sampai di cloud, cek https://drive.google.com. Folder proyek ini berada di OneDrive, jadi foto di `captures/` juga ikut tersinkron ke OneDrive.

## Hasil

Dua foto di folder `IoT-Webcam` dengan jarak 5 menit (23:11 dan 23:16):

![Folder IoT-Webcam di Google Drive](docs/hasil-drive.png)
