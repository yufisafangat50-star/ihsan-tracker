# Ihsan Tracker

Ihsan Tracker adalah aplikasi dasbor produktivitas dan pertumbuhan spiritual (personal growth) yang dibangun menggunakan Python dan Streamlit. Aplikasi ini bertujuan membantu pengguna untuk menyeimbangkan pencapaian duniawi (melalui manajemen tugas dan kebiasaan) dengan ibadah harian.

## Fitur Utama

1. **Manajemen Tugas (Tasks)**
   Membuat, melacak, dan menyelesaikan tugas berdasarkan prioritas (Low, Medium, High, Urgent) dan kategori (Akademik, Penelitian, Karier, dsb).

2. **Pelacakan Kebiasaan (Habits)**
   Membangun konsistensi dengan mencatat kebiasaan harian atau mingguan.

3. **Pelacakan Spiritual (Ibadah)**
   Mencatat aktivitas sholat wajib, sholat sunnah, dzikir, dan tilawah Al-Quran.

4. **Jurnal Refleksi (Muhasabah)**
   Halaman khusus untuk mencatat rasa syukur dan evaluasi perbaikan diri harian.

5. **Gamifikasi & Poin Pengalaman (XP)**
   Sistem poin otomatis yang memberikan penghargaan berupa XP saat menyelesaikan tugas dan kebiasaan, serta sistem pencapaian (Achievements).

6. **Analitik Korelasi**
   Menampilkan grafik tren mingguan dan analisis korelasi (menggunakan metode Pearson) antara produktivitas dan spiritualitas pengguna.

7. **Jadwal Sholat Otomatis**
   Integrasi langsung dengan Aladhan API untuk menampilkan jadwal sholat terkini secara in-app berdasarkan waktu lokal.

## Persyaratan Sistem

- Python 3.9 atau lebih baru
- PostgreSQL (dapat menggunakan layanan cloud seperti Supabase)

## Instalasi dan Persiapan

1. Kloning repositori ini ke komputer lokal Anda:
   ```bash
   git clone https://github.com/yufisafangat50-star/ihsan-tracker.git
   cd ihsan-tracker
   ```

2. Instal seluruh pustaka yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```

3. Atur konfigurasi database. Buat folder bernama `.streamlit` di akar direktori, lalu buat file `secrets.toml` di dalamnya:
   ```toml
   # .streamlit/secrets.toml
   DATABASE_URL = "postgresql://user:password@host:port/dbname"
   ```

4. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run app.py
   ```

Aplikasi akan otomatis membuat skema database pada saat pertama kali dijalankan.

## Struktur Direktori

- `app.py`: File entri utama aplikasi.
- `pages/`: Berisi berbagai halaman antarmuka (Dashboard, Tasks, Habits, Spiritual, Analytics, Muhasabah).
- `database/`: Mengelola koneksi, eksekusi query, dan skema SQL (schema.sql).
- `models/`: Menangani manipulasi data mentah ke database.
- `services/`: Lapisan logika bisnis (autentikasi, kalkulasi poin).
- `components/`: Potongan antarmuka yang dapat digunakan kembali (Sidebar, Metric Card).
- `assets/`: Berisi file statis seperti CSS untuk tata letak visual.
- `utils/`: Kumpulan konstanta, pembantu waktu, dan logika penunjang lainnya.
