import unittest
from unittest.mock import patch
from main import tandai_selesai

class TestTandaiSelesai(unittest.TestCase):

    def setUp(self):
        """Buat data baru untuk setiap tes."""
        self.tasks = [
            {"id": 1, "title": "Tugas A", "status": "Belum Selesai"},
            {"id": 2, "title": "Tugas B", "status": "Belum Selesai"}
        ]

    def test_tandai_selesai_sukses(self):
        """
        Tes apakah status tugas berhasil diubah.
        """
        # Pastikan status awalnya "Belum Selesai"
        self.assertEqual(self.tasks[0]['status'], "Belum Selesai")
        
        # Palsukan input pengguna (memilih ID "1")
        # Kita juga mem-patch 'lihat_semua_tugas' agar tidak mencetak ke layar
        with patch('main.lihat_semua_tugas'):
            with patch('builtins.input', side_effect=["1"]):
                with patch('builtins.print'): # Abaikan pesan sukses
                    tandai_selesai(self.tasks)
        
        # Periksa Hasil
        self.assertEqual(self.tasks[0]['status'], "Selesai")

    def test_tandai_selesai_id_tidak_ditemukan(self):
        """
        Tes jika pengguna memasukkan ID yang tidak ada.
        """
        # Palsukan input pengguna (memilih ID "99")
        with patch('main.lihat_semua_tugas'):
            with patch('builtins.input', side_effect=["99"]):
                with patch('builtins.print'): # Abaikan pesan error
                    tandai_selesai(self.tasks)
        
        # Periksa Hasil (Tidak ada yang berubah)
        self.assertEqual(self.tasks[0]['status'], "Belum Selesai")
        self.assertEqual(self.tasks[1]['status'], "Belum Selesai")

if __name__ == '__main__':
    unittest.main()