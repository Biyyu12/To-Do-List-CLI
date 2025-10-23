import unittest
from unittest.mock import patch
# Impor fungsi yang akan diuji dari main.py
from main import tambah_tugas, get_next_id

class TestTambahTugas(unittest.TestCase):

    def test_tambah_tugas_sukses(self):
        """
        Tes apakah tugas baru berhasil ditambahkan ke list.
        """
        tasks = []
        
        # Sediakan input palsu: Judul, Deskripsi, Estimasi Waktu
        # 'patch' akan menggantikan fungsi 'input()'
        with patch('builtins.input', side_effect=["Tugas Baru", "Deskripsi tes", "30"]):
            tambah_tugas(tasks)
            
        # Periksa Hasil
        self.assertEqual(len(tasks), 1) # Pastikan list sekarang berisi 1 item
        self.assertEqual(tasks[0]['title'], "Tugas Baru")
        self.assertEqual(tasks[0]['description'], "Deskripsi tes")
        self.assertEqual(tasks[0]['status'], "Belum Selesai")
        self.assertEqual(tasks[0]['estimasi_waktu_pengerjaan'], 30)

    def test_tambah_tugas_validasi_input_waktu(self):
        """
        Tes apakah validasi waktu (harus angka) berfungsi.
        """
        tasks = []
        
        # Input palsu: Judul, Deskripsi, 
        # "abc" (gagal), "30" (sukses)
        with patch('builtins.input', side_effect=["Tugas Validasi", "Desc", "abc", "30"]):
            # Kita patch 'print' agar tidak mengotori output tes
            with patch('builtins.print'):
                tambah_tugas(tasks)
        
        # Periksa Hasil
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]['title'], "Tugas Validasi")
        self.assertEqual(tasks[0]['estimasi_waktu_pengerjaan'], 30)

if __name__ == '__main__':
    unittest.main()