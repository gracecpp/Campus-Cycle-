import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.penyetor import Penyetor
from models.setoran import Setoran
from models.bank_sampah import BankSampah
from models.jenis_sampah import SampahPlastik, SampahKertas, SampahLogam
from services.layanan_setoran import LayananSetoran
from utils.format import format_poin


class TestPenyetor(unittest.TestCase):
    def setUp(self):
        self.p = Penyetor("25032014040", "Raffi", "Teknik")

    def test_atribut(self):
        self.assertEqual(self.p.nim, "25032014040")
        self.assertEqual(self.p.nama, "Raffi")
        self.assertEqual(self.p.fakultas, "Teknik")
        self.assertEqual(self.p.total_poin, 0)

    def test_tambah_poin(self):
        self.p.tambah_poin(50)
        self.assertEqual(self.p.total_poin, 50)
        self.p.tambah_poin(30)
        self.assertEqual(self.p.total_poin, 80)

    def test_poin_negatif_ditolak(self):
        with self.assertRaises(ValueError):
            self.p.tambah_poin(-10)

    def test_set_poin(self):
        self.p.total_poin = 100
        self.assertEqual(self.p.total_poin, 100)

    def test_set_poin_negatif(self):
        with self.assertRaises(ValueError):
            self.p.total_poin = -5

    def test_str(self):
        self.assertIn("Raffi", str(self.p))
        self.assertIn("25032014040", str(self.p))

    def test_fakultas_default(self):
        p = Penyetor("123", "Tes")
        self.assertEqual(p.fakultas, "Umum")

    def test_poin_awal(self):
        p = Penyetor("456", "Init", total_poin=200)
        self.assertEqual(p.total_poin, 200)


class TestBankSampahRaffi(unittest.TestCase):
    def setUp(self):
        self.bank = BankSampah("Test")
        self.bank.tambah_penyetor(Penyetor("001", "Andi", "FMIPA"))

    def test_tambah_penyetor(self):
        self.assertEqual(len(self.bank.daftar_penyetor), 1)
        self.bank.tambah_penyetor(Penyetor("002", "Budi"))
        self.assertEqual(len(self.bank.daftar_penyetor), 2)

    def test_nim_duplikat(self):
        with self.assertRaises(ValueError):
            self.bank.tambah_penyetor(Penyetor("001", "Duplikat"))

    def test_cari_ada(self):
        p = self.bank.cari_penyetor("001")
        self.assertIsNotNone(p)
        self.assertEqual(p.nama, "Andi")

    def test_cari_tidak_ada(self):
        self.assertIsNone(self.bank.cari_penyetor("999"))

    def test_nomor_berikutnya(self):
        self.assertEqual(self.bank.nomor_berikutnya(), 1)

    def test_simpan_setoran(self):
        s = Setoran(1, self.bank.cari_penyetor("001"))
        s.tambah_item(SampahPlastik(1))
        self.bank.simpan_setoran(s)
        self.assertEqual(self.bank.nomor_berikutnya(), 2)

    def test_daftar_setoran_tuple(self):
        self.assertIsInstance(self.bank.daftar_setoran, tuple)


class TestSetoran(unittest.TestCase):
    def setUp(self):
        self.s = Setoran(1, Penyetor("003", "Cici"))

    def test_total_poin(self):
        self.s.tambah_item(SampahPlastik(2))
        self.s.tambah_item(SampahLogam(1))
        self.assertEqual(self.s.total_poin(), 40)

    def test_total_berat(self):
        self.s.tambah_item(SampahKertas(3))
        self.s.tambah_item(SampahLogam(1))
        self.assertEqual(self.s.total_berat(), 4.0)

    def test_items_tuple(self):
        self.s.tambah_item(SampahPlastik(1))
        self.assertIsInstance(self.s.items, tuple)

    def test_str(self):
        self.s.tambah_item(SampahPlastik(1))
        self.assertIn("Cici", str(self.s))

    def test_waktu_ada(self):
        self.assertIsNotNone(self.s.waktu)


class TestLayanan(unittest.TestCase):
    def setUp(self):
        self.bank = BankSampah("Test")
        self.bank.tambah_penyetor(Penyetor("004", "Dodi", "FEB"))
        self.layanan = LayananSetoran(self.bank)

    def test_catat(self):
        s = self.layanan.catat_setoran("004", [SampahPlastik(2)])
        self.assertEqual(s.total_poin(), 20)

    def test_poin_akumulasi(self):
        self.layanan.catat_setoran("004", [SampahPlastik(1)])
        self.layanan.catat_setoran("004", [SampahLogam(1)])
        self.assertEqual(self.bank.cari_penyetor("004").total_poin, 30)

    def test_nim_salah(self):
        with self.assertRaises(ValueError):
            self.layanan.catat_setoran("999", [SampahPlastik(1)])

    def test_sampah_kosong(self):
        with self.assertRaises(ValueError):
            self.layanan.catat_setoran("004", [])

    def test_nomor_urut(self):
        s1 = self.layanan.catat_setoran("004", [SampahKertas(1)])
        s2 = self.layanan.catat_setoran("004", [SampahLogam(1)])
        self.assertEqual(s1.nomor, 1)
        self.assertEqual(s2.nomor, 2)

    def test_berat_invalid(self):
        with self.assertRaises(ValueError):
            SampahPlastik(0)


class TestFormat(unittest.TestCase):
    def test_seribu(self):
        self.assertEqual(format_poin(1000), "1.000 poin")

    def test_nol(self):
        self.assertEqual(format_poin(0), "0 poin")

    def test_besar(self):
        self.assertIn("poin", format_poin(1500000))


if __name__ == "__main__":
    unittest.main(verbosity=2)
