# To-Do-List-CLI

To-Do List CLI adalah aplikasi berbasis command-line (CLI) sederhana yang dibuat dengan Python. Aplikasi ini memungkinkan pengguna untuk mengelola daftar tugas harian dengan cepat dan efisien, dengan data yang otomatis tersimpan.

## Fitur
- Lihat Semua Tugas: Menampilkan daftar tugas dalam format tabel yang rapi (ID, Status, Estimasi, Judul).

- Tambah Tugas: Menambahkan tugas baru. Status otomatis diatur ke "Belum Selesai".

- Tandai Tugas Selesai: Mengubah status tugas yang ada menjadi "Selesai" berdasarkan ID.

- Hapus Tugas: Menghapus tugas dari daftar berdasarkan ID, lengkap dengan konfirmasi (y/n).

## Struktur Proyek
```
/
├── main.py         # Logika utama aplikasi
├── tasks.json      # File database untuk menyimpan tugas
└── testing/        # Folder berisi semua unit test
    ├── __init__.py
    ├── test_tambah_tugas.py
    ├── test_lihat_tugas.py
    ├── test_tandai_selesai.py
    └── test_hapus_tugas.py
```
## Instalasi dan Menjalankan

1. Pastikan Anda memiliki Python 3 terinstal di sistem Anda.

2. Unduh atau clone repositori ini ke mesin lokal Anda.

3. Buka terminal Anda dan arahkan ke direktori proyek.

4. Jalankan aplikasi dengan perintah:
```
python main.py
```

## Cara Penggunaan
Setelah menjalankan aplikasi, Anda akan melihat menu utama:
```
========= Aplikasi To-Do List ==========
1. Lihat Semua Tugas
2. Tambah Tugas
3. Tandai Tugas Selesai
4. Hapus Tugas
5. Keluar
========================================
```
**1. Menambahkan Tugas**
1. Pilih opsi 2.

2. Masukkan Judul tugas (misal: "Belajar Python").

3. Masukkan Deskripsi tugas (misal: "Mengerjakan modul 3").

4. Masukkan Estimasi Waktu Pengerjaan dalam menit (misal: 60).

5. Tugas akan otomatis ditambahkan dengan status "Belum Selesai".

**2. Menandai Tugas Selesai**
1. Pilih opsi 3.

2. Aplikasi akan menampilkan semua tugas.

3. Masukkan ID tugas yang ingin Anda tandai selesai.

4. Status tugas tersebut akan diperbarui menjadi "Selesai".

**3. Menghapus Tugas**
1. Pilih opsi 4.

2. Aplikasi akan menampilkan semua tugas.

3. Masukkan ID tugas yang ingin Anda hapus.

4. Anda akan diminta konfirmasi (y/n) sebelum tugas dihapus secara permanen.

## Testing
Proyek ini dilengkapi dengan unit test menggunakan framework unittest bawaan Python.

Untuk menjalankan semua tes, jalankan perintah berikut dari direktori root proyek:
```
python -m unittest discover
```

## Struktur Data
Setiap tugas disimpan dalam file tasks.json sebagai dictionary Python dengan format berikut:
```
{
  "id": 1,
  "title": "Siapkan environment Python",
  "description": "Install Python 3.10 dan buat virtual environment.",
  "status": "Belum Selesai",
  "estimasi_waktu_pengerjaan": 30
}
```
ID unik untuk tugas baru akan dibuat secara otomatis berdasarkan ID tertinggi yang ada.