<div align="center">
  <img src="assets/logo.svg" alt="Movie Flow Logo" width="120" />

  # 🎬 Movie Flow AI

  **Otomatisasi Cerdas untuk Pembuatan Akun & Manajemen Workflow MovieFlow**

  [![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
  [![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-06B6D4.svg?style=flat-square)](https://github.com/TomSchimansky/CustomTkinter)
  [![Selenium](https://img.shields.io/badge/Automation-Selenium-43B02A.svg?style=flat-square&logo=selenium&logoColor=white)](https://www.selenium.dev/)
  [![License](https://img.shields.io/badge/License-MIT-F59E0B.svg?style=flat-square)](LICENSE)

  Dibuat dengan ⚡ oleh **Jarot**
</div>

---

## 🚀 Fitur Utama

- **GUI Dashboard Modern**: Antarmuka *Dark Mode* elegan dengan aksen *Neon Cyan* berbasis CustomTkinter.
- **Generator Akun Paralel**: Pembuatan akun otomatis menggunakan *ThreadPoolExecutor* tanpa membuat antarmuka *freeze*.
- **Integrasi Email Sementara**: Menggunakan API GuerrillaMail untuk penerimaan kode dan tautan verifikasi akun secara otomatis.
- **Stealth Automation**: Konfigurasi Selenium anti-deteksi bot (`navigator.webdriver` spoofing, exclude automation switches).
- **Statistik Akurat**: Pemantauan real-time untuk Target Akun, Akun Berhasil Dibuat, dan Gagal Proses.
- **Live Terminal Log**: Pencatatan aktivitas berstempel waktu secara langsung pada dashboard.
- **Graceful Shutdown**: Tombol berhenti darurat yang menutup seluruh sesi browser yang aktif secara aman.

---

## 📁 Struktur Proyek

```
Movie Flow/
├── assets/                  # Aset SVG & logo
│   ├── logo.svg
│   ├── play.svg
│   └── stop.svg
├── core/                    # Logika otomasi & layanan backend
│   ├── __init__.py
│   ├── email_service.py     # Klien GuerrillaMail API & parser tautan verifikasi
│   └── account_creator.py   # Otomasi Selenium & manajemen instance browser
├── ui/                      # Presentasi & antarmuka grafis
│   ├── __init__.py
│   ├── theme.py             # Definisi warna (Dark Mode / Neon Cyan) & font
│   └── app_ui.py            # Komponen dashboard CustomTkinter
├── config.py                # Konfigurasi aplikasi, kredensial, & konstanta
├── main.py                  # Entry point aplikasi & thread pool controller
├── MovieFlow.spec           # Konfigurasi PyInstaller untuk build .exe
├── requirements.txt         # Daftar pustaka dependensi
├── icon.ico                 # Ikon aplikasi
└── README.md                # Dokumentasi proyek
```

---

## 🛠️ Prasyarat & Instalasi

### 1. Kebutuhan Sistem
- Python 3.10 atau versi yang lebih baru (disarankan Python 3.11)
- Google Chrome terpasang di sistem

### 2. Clone Repository
```bash
git clone https://github.com/Jarotttttt/MovieFlow.git
cd MovieFlow
```

### 3. Pasang Dependensi
```bash
pip install -r requirements.txt
```

### 4. Jalankan Aplikasi
```bash
python main.py
```

---

## 📦 Build Standalone Executable (.exe)

Untuk memaketkan aplikasi menjadi file `.exe` mandiri menggunakan PyInstaller:

```bash
pip install pyinstaller
pyinstaller MovieFlow.spec
```

Hasil build akan berada di folder `dist/MovieFlow.exe`.

---

## ⚙️ Konfigurasi

Pengaturan bawaan dapat disesuaikan melalui file `config.py`:
- `DEFAULT_PASSWORD`: Password bawaan yang digunakan untuk akun baru.
- `EMAIL_VERIFY_TIMEOUT`: Batas waktu tunggu (detik) untuk penerimaan email verifikasi.
- `WEB_DRIVER_TIMEOUT`: Batas waktu tunggu elemen web Selenium.

---

## 📝 Lisensi & Disclaimer

Proyek ini dilisensikan di bawah lisensi MIT.

> **Disclaimer:** Alat ini dibuat untuk tujuan pembelajaran dan otomatisasi workflow pribadi. Segala penggunaan yang melanggar ketentuan layanan platform pihak ketiga menjadi tanggung jawab masing-masing pengguna.

<br>
<p align="center"><b>© 2026 Jarot - All Rights Reserved.</b></p>
