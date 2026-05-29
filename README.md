# Future Recon v2.0 🚀
**Alat Otomasi Pengintai Jaringan & Pemetaan Celah Keamanan**

Future Recon v2.0 adalah *tools* berbasis Python yang diintegrasikan dengan Nmap untuk melakukan pengintaian (*network reconnaissance*) secara otomatis. Alat ini dibuat untuk mempermudah praktisi IT, network admin, atau pemula cybersecurity dalam menganalisis perangkat dan celah keamanan di dalam jaringan dengan cepat tanpa harus mengetik perintah Nmap yang rumit satu per satu.

---

## 🛠️ Alat Ini Kerjanya Buat Apa?

1. **Mencari Perangkat Aktif (Host Discovery):** Memetakan perangkat apa saja (Laptop, HP, IoT, Router) yang sedang terhubung di dalam jaringan lokal atau target IP spesifik.
2. **Memeriksa Pintu Jaringan (Port Scanning):** Mendeteksi port/pintu digital mana saja yang terbuka di perangkat target.
3. **Mendeteksi Versi Aplikasi (Service Version Detection):** Mengetahui jenis dan versi sistem operasi atau aplikasi yang berjalan di port yang terbuka tersebut.
4. **Memberikan Saran Keamanan (Security Advisory):** Menganalisis secara otomatis apakah ada versi aplikasi atau konfigurasi port yang usang dan berpotensi bahaya.
5. **Membuat Laporan Otomatis (Auto-Reporting):** Menyimpan semua hasil pengintaian ke dalam file format **JSON** yang rapi agar bisa diolah untuk laporan audit keamanan.

---

## 🚀 Cara Instalasi dan Penggunaan

Bagi orang lain atau rekan IT yang ingin mencoba *tools* ini, berikut adalah panduan langkah demi langkah yang harus dijalankan di terminal Linux (Ubuntu/Debian):

### 1. Persiapan Sistem (Prerequisites)
Pastikan sistem sudah menginstal `nmap` dan `python3`. Jika belum, instal dengan perintah:
```bash
sudo apt update && sudo apt install nmap python3 -y
