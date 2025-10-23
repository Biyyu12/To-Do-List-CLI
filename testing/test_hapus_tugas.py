import unittest
from unittest.mock import patch
from main import hapus_tugas

class TestHapusTugas(unittest.TestCase):

    def setUp(self):
        """Buat data baru untuk setiap tes."""
        self.tasks = [
            {"id": 1, "title": "Tugas A", "status": "Belum Selesai"},
            {"id": 2, "title": "Tugas B", "status": "Belum Selesai"}
        ]

    def test_hapus_tugas_sukses_konfirmasi_y(self):
        """
        Tes apakah tugas berhasil dihapus jika dikonfirmasi 'y'.
        """
        initial_len = len(self.tasks) # Awalnya 2
        
        # Palsukan input: ID "1", lalu konfirmasi "y"
        with patch('main.lihat_semua_tugas'):
            with patch('builtins.input', side_effect=["1", "y"]):
                with patch('builtins.print'): # Abaikan pesan sukses
                    hapus_tugas(self.tasks)
        
        # Periksa Hasil
        self.assertEqual(len(self.tasks), initial_len - 1) # Sekarang 1
        # Pastikan ID 1 sudah hilang
        self.assertFalse(any(t['id'] == 1 for t in self.tasks))

    def test_hapus_tugas_dibatalkan_konfirmasi_n(self):
        """
        Tes apakah penghapusan dibatalkan jika dikonfirmasi 'n'.
        """
        initial_len = len(self.tasks) # Awalnya 2
        
        # Palsukan input: ID "1", lalu konfirmasi "n"
        with patch('main.lihat_semua_tugas'):
            with patch('builtins.input', side_effect=["1", "n"]):
                with patch('builtins.print'): # Abaikan pesan
                    hapus_tugas(self.tasks)
        
        # Periksa Hasil (Tidak ada yang berubah)
        self.assertEqual(len(self.tasks), initial_len)

if __name__ == '__main__':
    unittest.main()
    