import unittest
import io # Diperlukan untuk menangkap output print
from contextlib import redirect_stdout # Tool untuk menangkap print
from main import lihat_semua_tugas

class TestLihatTugas(unittest.TestCase):

    def setUp(self):
        """Setup data dummy untuk tes ini."""
        self.sample_tasks = [
            {"id": 1, "title": "Tugas Tes 1", "description": "Desc 1", "status": "Belum Selesai", "estimasi_waktu_pengerjaan": 30},
            {"id": 2, "title": "Tugas Tes 2", "description": "Desc 2", "status": "Selesai", "estimasi_waktu_pengerjaan": 60}
        ]

    def test_lihat_tugas_dengan_data(self):
        """
        Tes apakah output print menampilkan data tugas dengan benar.
        """
        f = io.StringIO()
        # 'redirect_stdout' akan mengirim semua 'print' ke variabel 'f'
        with redirect_stdout(f):
            lihat_semua_tugas(self.sample_tasks)
        
        output = f.getvalue() # Ambil string hasil print
        
        # Periksa apakah output mengandung teks yang kita harapkan
        self.assertIn("DAFTAR SEMUA TUGAS", output)
        self.assertIn("Tugas Tes 1", output)
        self.assertIn("[X] Selesai", output) # Untuk Tugas Tes 2

    def test_lihat_tugas_kosong(self):
        """
        Tes apakah pesan yang benar ditampilkan jika list tugas kosong.
        """
        f = io.StringIO()
        with redirect_stdout(f):
            lihat_semua_tugas([]) # Kirim list kosong
        
        output = f.getvalue()
        
        self.assertIn("Belum ada tugas yang ditambahkan", output)

if __name__ == '__main__':
    unittest.main()