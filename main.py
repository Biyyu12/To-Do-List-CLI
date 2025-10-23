import json
import time
import os

# --- FUNGSI PENDUKUNG DATA ---
def clear_screen():
    """Membersihkan layar terminal (cross-platform)."""
    # 'nt' adalah untuk OS Windows
    # 'posix' (sisanya) adalah untuk macOS dan Linux
    os.system('cls' if os.name == 'nt' else 'clear')

def muat_data_tugas():
    """
    Memuat data tugas dari file dummy_tasks.json ke dalam aplikasi.

    Returns:
        list: Daftar tugas yang dimuat dari file.
              - Jika file ditemukan, mengembalikan list berisi dictionary tugas
              - Jika file tidak ditemukan, mengembalikan list kosong
              - Jika file rusak (invalid JSON), mengembalikan list kosong

    Format dictionary tugas:
    {
        "id": int,
        "title": str,
        "description": str,
        "status": str,
        "estimasi_waktu_pengerjaan": int
    }

    Exceptions yang ditangani:
        - FileNotFoundError: Jika file dummy_tasks.json tidak ditemukan
        - JSONDecodeError: Jika format JSON dalam file tidak valid
    """
    try:
        with open('dummy_tasks.json', 'r') as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        print("File 'dummy_tasks.json' tidak ditemukan. Membuat list tugas baru.")
        return []
    except json.JSONDecodeError:
        print("Error membaca 'dummy_tasks.json'. File mungkin rusak.")
        return []

def simpan_data_tugas(daftar_tugas):
    """
    Menyimpan daftar tugas ke dalam file dummy_tasks.json.

    Args:
        daftar_tugas (list): List berisi dictionary tugas yang akan disimpan ke file

    Format file JSON yang dihasilkan akan terformat rapi dengan indent=2 untuk
    memudahkan pembacaan.

    Exceptions yang ditangani:
        - IOError: Jika terjadi kesalahan saat menulis ke file,
                  fungsi akan mencetak pesan error
    """
    try:
        # 'w' artinya mode 'write' (tulis ulang file)
        with open('dummy_tasks.json', 'w') as f:
            # indent=2 membuat file JSON lebih mudah dibaca manusia
            json.dump(daftar_tugas, f, indent=2)
    except IOError as e:
        print(f"Error: Gagal menyimpan data ke 'dummy_tasks.json'. {e}")

def get_next_id(daftar_tugas):
    """
    Menghasilkan ID unik berikutnya untuk tugas baru.

    Args:
        daftar_tugas (list): List berisi dictionary tugas yang ada

    Returns:
        int: ID unik berikutnya, dihitung dari ID tertinggi yang ada + 1
             Jika list kosong, mengembalikan 1

    Contoh:
        - Jika list kosong -> return 1
        - Jika ID tertinggi 5 -> return 6
    """
    if not daftar_tugas:
        return 1
    # Cari ID tertinggi di list dan tambahkan 1
    return max(tugas["id"] for tugas in daftar_tugas) + 1

# --- FUNGSI INTI (DARI ANDA + PENINGKATAN) ---

def tambah_tugas(daftar_tugas):
    """
    Menambahkan tugas baru ke dalam daftar tugas.

    Args:
        daftar_tugas (list): List berisi dictionary tugas yang akan ditambahi

    Input yang diminta dari pengguna:
        - Judul tugas (str)
        - Deskripsi tugas (str)
        - Estimasi waktu pengerjaan (int, dalam menit)

    Validasi:
        - Estimasi waktu harus berupa angka positif
        - Jika input tidak valid, pengguna diminta input ulang

    Side Effects:
        - Menambahkan dictionary tugas baru ke daftar_tugas
        - Mencetak pesan konfirmasi setelah penambahan berhasil
    """
    print("\n--- Tambah Tugas Baru ---")
    title = input("Masukkan judul tugas: ")
    description = input("Masukkan deskripsi tugas: ")
    
    # Validasi input untuk estimasi waktu
    while True:
        estimasi_waktu_str = input("Masukkan estimasi waktu pengerjaan (menit): ")
        try:
            estimasi_waktu = int(estimasi_waktu_str)
            if estimasi_waktu <= 0:
                print("Estimasi waktu harus angka positif.")
            else:
                break # Input valid, keluar dari loop
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    new_task = {
        "id": get_next_id(daftar_tugas),
        "title": title,
        "description": description,
        "status": "Belum Selesai", 
        "estimasi_waktu_pengerjaan": estimasi_waktu
    }
    daftar_tugas.append(new_task)
    print(f"\n[OK] Tugas '{title}' berhasil ditambahkan!")

def tandai_selesai(daftar_tugas):
    """
    Mengubah status tugas menjadi 'Selesai' berdasarkan ID yang dipilih.

    Args:
        daftar_tugas (list): List berisi dictionary tugas yang akan diupdate

    Input yang diminta dari pengguna:
        - ID tugas yang akan ditandai selesai (int)

    Validasi:
        - ID harus berupa angka
        - ID harus ada dalam daftar tugas

    Side Effects:
        - Menampilkan daftar tugas sebelum meminta input
        - Mengubah status tugas menjadi 'Selesai' jika ID valid
        - Mencetak pesan konfirmasi jika perubahan berhasil
        - Mencetak pesan error jika ID tidak valid atau tidak ditemukan
    """
    print("\n--- Tandai Tugas Selesai ---")
    lihat_semua_tugas(daftar_tugas) # Tampilkan list dulu
    
    if not daftar_tugas:
        return # Tidak ada tugas untuk ditandai

    try:
        id_tugas_str = input("Masukkan ID tugas yang ingin ditandai selesai: ")
        id_tugas = int(id_tugas_str)
    except ValueError:
        print("Input tidak valid. Masukkan ID berupa angka.")
        return

    ditemukan = False
    for tugas_item in daftar_tugas:
        if tugas_item["id"] == id_tugas:
            tugas_item["status"] = "Selesai"
            print(f"\n[OK] Tugas '{tugas_item['title']}' berhasil diperbarui!")
            ditemukan = True
            break
    
    if not ditemukan:
        print("ID tugas tidak ditemukan.")

def hapus_tugas(daftar_tugas):
    """
    Menghapus tugas dari daftar berdasarkan ID yang dipilih.

    Args:
        daftar_tugas (list): List berisi dictionary tugas yang akan dimodifikasi

    Input yang diminta dari pengguna:
        - ID tugas yang akan dihapus (int)
        - Konfirmasi penghapusan (y/n)

    Validasi:
        - ID harus berupa angka
        - ID harus ada dalam daftar tugas
        - Konfirmasi harus diberikan sebelum penghapusan

    Side Effects:
        - Menampilkan daftar tugas sebelum meminta input
        - Menghapus tugas dari daftar jika dikonfirmasi
        - Mencetak pesan konfirmasi jika penghapusan berhasil
        - Mencetak pesan pembatalan jika user memilih tidak menghapus
        - Mencetak pesan error jika ID tidak valid atau tidak ditemukan
    """
    print("\n--- Hapus Tugas ---")
    lihat_semua_tugas(daftar_tugas) # Tampilkan list dulu
    
    if not daftar_tugas:
        return # Tidak ada tugas untuk dihapus

    try:
        id_tugas_str = input("Masukkan ID tugas yang ingin dihapus: ")
        id_tugas = int(id_tugas_str)
    except ValueError:
        print("Input tidak valid. Masukkan ID berupa angka.")
        return

    tugas_dihapus = None
    for tugas_item in daftar_tugas:
        if tugas_item["id"] == id_tugas:
            tugas_dihapus = tugas_item
            break
    
    if tugas_dihapus:
        # Konfirmasi sebelum hapus
        konfirmasi = input(f"Anda yakin ingin menghapus '{tugas_dihapus['title']}'? (y/n): ")
        if konfirmasi.lower() == 'y':
            daftar_tugas.remove(tugas_dihapus)
            print(f"\n[OK] Tugas '{tugas_dihapus['title']}' berhasil dihapus!")
        else:
            print("Penghapusan dibatalkan.")
    else:
        print("ID tugas tidak ditemukan.")

# --- FUNGSI TAMPILAN ---

def lihat_semua_tugas(daftar_tugas):
    """
    Menampilkan semua tugas dalam format tabel yang rapi.

    Args:
        daftar_tugas (list): List berisi dictionary tugas yang akan ditampilkan

    Format tampilan:
        - Header: ID | Status | Estimasi (m) | Judul
        - Status ditampilkan dengan format [X] untuk selesai, [ ] untuk belum
        - Menggunakan padding untuk perataan kolom
        - Dipisahkan dengan garis pembatas

    Side Effects:
        - Mencetak pesan khusus jika daftar tugas kosong
        - Mencetak tabel berisi informasi semua tugas jika ada
        - Menambahkan garis pembatas di awal dan akhir tabel
    """
    print("\n--- DAFTAR SEMUA TUGAS ---")
    
    if not daftar_tugas:
        print("Belum ada tugas yang ditambahkan.")
        print("----------------------------")
        return

    print(f"{'ID':<4} | {'Status':<15} | {'Estimasi (m)':<15} | {'Judul':<30}")
    print("-" * 70) 

    for tugas in daftar_tugas:
        penanda_status = "[X]" if tugas['status'] == "Selesai" else "[ ]"
        status_lengkap = f"{penanda_status} {tugas['status']}"
        
        print(f"{tugas['id']:<4} | {status_lengkap:<15} | {tugas['estimasi_waktu_pengerjaan']:<15} | {tugas['title']:<30}")

    print("----------------------------\n")

def menu():
    """Menampilkan menu utama aplikasi."""
    print("\n========= Aplikasi To-Do List ==========")
    print("1. Lihat Semua Tugas")
    print("2. Tambah Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Keluar")
    print("========================================")

# --- FUNGSI UTAMA ---

def main():
    """Fungsi utama untuk menjalankan loop aplikasi."""
    
    data_tugas = muat_data_tugas() 
    
    while True:
        clear_screen()

        menu()
        
        pilihan = input("Masukkan pilihan Anda (1-5): ")

        clear_screen()
        
        if pilihan == '1':
            lihat_semua_tugas(data_tugas)
            
        elif pilihan == '2':
            tambah_tugas(data_tugas)
            simpan_data_tugas(data_tugas) 
            
        elif pilihan == '3':
            tandai_selesai(data_tugas)
            simpan_data_tugas(data_tugas) 
            
        elif pilihan == '4':
            hapus_tugas(data_tugas)
            simpan_data_tugas(data_tugas) 
        
        elif pilihan == '5':
            print("\nTerima kasih telah menggunakan aplikasi To-Do List!")
            break
        
        else:
            print("Pilihan tidak valid. Silakan masukkan angka antara 1 dan 5.")
            
        if pilihan != '5':
             input("\nTekan Enter untuk kembali ke menu...")

if __name__ == "__main__":
    main()