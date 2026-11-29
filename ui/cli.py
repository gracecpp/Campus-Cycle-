import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.bank_sampah import BankSampah
from models.penyetor import Penyetor
from models.jenis_sampah import JENIS_SAMPAH
from services.layanan_setoran import LayananSetoran
from utils.format import format_poin


class MenuBankSampah:
    def __init__(self, bank, layanan):
        self.bank = bank
        self.layanan = layanan

    def jalankan(self):
        print()
        print("CAMPUS CYCLE - Bank Sampah Kampus")
        print("Universitas Negeri Surabaya (UNESA)")
        print()

        while True:
            print("-------- MENU --------")
            print("1. Daftar Penyetor Baru")
            print("2. Catat Setoran Sampah")
            print("3. Lihat Daftar Penyetor")
            print("4. Lihat Riwayat Setoran")
            print("5. Statistik")
            print("6. Cari Penyetor")
            print("0. Keluar")
            print("----------------------")

            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.menu_daftar()
            elif pilihan == "2":
                self.menu_setor()
            elif pilihan == "3":
                self.menu_lihat_penyetor()
            elif pilihan == "4":
                self.menu_riwayat()
            elif pilihan == "5":
                self.menu_statistik()
            elif pilihan == "6":
                self.menu_cari()
            elif pilihan == "0":
                print("Terima kasih!")
                break
            else:
                print("Pilihan tidak valid.")
            print()

    def menu_daftar(self):
        print("\n--- Daftar Penyetor Baru ---")
        nim = input("NIM: ").strip()
        nama = input("Nama: ").strip()
        fakultas = input("Fakultas (kosongkan = Umum): ").strip() or "Umum"

        if not nim or not nama:
            print("NIM dan Nama tidak boleh kosong.")
            return
        try:
            self.bank.tambah_penyetor(Penyetor(nim, nama, fakultas))
            print(f"{nama} ({nim}) berhasil didaftarkan.")
        except ValueError as e:
            print(f"Gagal: {e}")

    def menu_setor(self):
        print("\n--- Catat Setoran ---")

        if not self.bank.daftar_penyetor:
            print("Belum ada penyetor. Daftarkan dulu.")
            return

        nim = input("NIM penyetor: ").strip()
        penyetor = self.bank.cari_penyetor(nim)
        if penyetor is None:
            print(f"NIM {nim} tidak ditemukan.")
            return

        print(f"Penyetor: {penyetor.nama} (poin: {format_poin(penyetor.total_poin)})")

        daftar_sampah = []
        for jenis, kelas in JENIS_SAMPAH.items():
            while True:
                try:
                    teks = input(f"Berat {jenis} kg ({kelas.POIN_PER_KG} poin/kg): ").strip()
                    teks = teks.replace(",", ".") or "0"
                    berat = float(teks)
                    if berat < 0:
                        print("Berat tidak boleh negatif.")
                        continue
                    if berat > 0:
                        daftar_sampah.append(kelas(berat))
                    break
                except ValueError:
                    print("Masukkan angka yang valid.")

        if not daftar_sampah:
            print("Tidak ada sampah diinput. Dibatalkan.")
            return

        try:
            setoran = self.layanan.catat_setoran(nim, daftar_sampah)
            print(f"Setoran #{setoran.nomor} berhasil!")
            print(f"Poin setoran: {format_poin(setoran.total_poin())}")
            print(f"Berat total: {setoran.total_berat()} kg")
            print(f"Poin {penyetor.nama} sekarang: {format_poin(penyetor.total_poin)}")
        except ValueError as e:
            print(f"Gagal: {e}")

    def menu_lihat_penyetor(self):
        print("\n--- Daftar Penyetor ---")
        daftar = self.bank.daftar_penyetor
        if not daftar:
            print("Belum ada penyetor.")
            return

        print(f"{'No':<4} {'NIM':<14} {'Nama':<20} {'Fakultas':<15} {'Poin'}")
        for i, p in enumerate(daftar, 1):
            fak = getattr(p, "fakultas", "Umum")
            print(f"{i:<4} {p.nim:<14} {p.nama:<20} {fak:<15} {format_poin(p.total_poin)}")

        total = sum(p.total_poin for p in daftar)
        print(f"\nTotal poin semua: {format_poin(total)}")

    def menu_riwayat(self):
        print("\n--- Riwayat Setoran ---")
        daftar = self.bank.daftar_setoran
        if not daftar:
            print("Belum ada setoran.")
            return

        for s in daftar:
            isi = ", ".join(f"{item.sampah.jenis} {item.sampah.berat}kg" for item in s.items)
            print(f"#{s.nomor} {s.waktu} | {s.penyetor.nama} | {isi} | {format_poin(s.total_poin())}")

    def menu_statistik(self):
        print("\n--- Statistik ---")
        daftar_p = self.bank.daftar_penyetor
        daftar_s = self.bank.daftar_setoran

        total_poin = sum(p.total_poin for p in daftar_p)
        total_berat = sum(s.total_berat() for s in daftar_s)

        print(f"Jumlah penyetor: {len(daftar_p)}")
        print(f"Jumlah setoran: {len(daftar_s)}")
        print(f"Total berat: {round(total_berat, 2)} kg")
        print(f"Total poin: {format_poin(total_poin)}")

        if daftar_p:
            terbaik = max(daftar_p, key=lambda p: p.total_poin)
            print(f"Penyetor terbaik: {terbaik.nama} ({format_poin(terbaik.total_poin)})")

    def menu_cari(self):
        print("\n--- Cari Penyetor ---")
        nim = input("Masukkan NIM: ").strip()
        p = self.bank.cari_penyetor(nim)
        if p is None:
            print(f"NIM {nim} tidak ditemukan.")
            return

        fak = getattr(p, "fakultas", "Umum")
        print(f"NIM: {p.nim}")
        print(f"Nama: {p.nama}")
        print(f"Fakultas: {fak}")
        print(f"Total Poin: {format_poin(p.total_poin)}")

        riwayat = [s for s in self.bank.daftar_setoran if s.penyetor.nim == nim]
        if riwayat:
            print(f"\nRiwayat ({len(riwayat)} setoran):")
            for s in riwayat:
                isi = ", ".join(f"{i.sampah.jenis} {i.sampah.berat}kg" for i in s.items)
                print(f"  #{s.nomor} {s.waktu} | {isi} | {format_poin(s.total_poin())}")
