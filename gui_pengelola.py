import os
from tkinter import messagebox
import customtkinter as ctk

from database.db_postgres import DatabasePostgres
from models.bank_sampah import BankSampah
from models.jenis_sampah import JENIS_SAMPAH
from models.penyetor import Penyetor
from services.layanan_setoran import LayananSetoran
from tema import *
from utils.data_unesa import PRODI_UNESA
from utils.format import format_poin

try:
    from vision.deteksi_sampah import deteksi_dari_kamera
except ImportError:
    def deteksi_dari_kamera():
        raise ValueError("Fitur deteksi belum dipasang (folder vision).")

ctk.set_appearance_mode("light")

ADMIN_USER = os.getenv("ADMIN_USER", "admin")
ADMIN_PASS = os.getenv("ADMIN_PASS", "admin123")


class AplikasiPengelola(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Campus Cycle - Pengelola")
        self.geometry("1000x660")
        self.resizable(False, False)
        self.configure(fg_color=BG)

        self.db = DatabasePostgres()
        self.bank_sampah = BankSampah("Bank Sampah Kampus")
        self.layanan_setoran = LayananSetoran(self.bank_sampah)
        self.tombol_menu = {}

        for penyetor in self.db.ambil_semua_penyetor():
            self.bank_sampah.tambah_penyetor(penyetor)

        self.halaman_login()

    def bersihkan_wadah(self, wadah):
        for widget in wadah.winfo_children():
            widget.destroy()

    def halaman_login(self):
        self.bersihkan_wadah(self)

        teks_banner = (
            (60, 230, "Campus Cycle", 46, True),
            (60, 300, "Panel pengelola bank sampah", 18, False),
        )
        gradien(self, 500, 660, UNGU, teks_banner, radius=0).place(x=0, y=0)

        kotak_login = kartu(self)
        kotak_login.place(relx=0.75, rely=0.5, anchor="center")

        teks(kotak_login, "Login Pengelola", ukuran=24, tebal=True).pack(padx=40, pady=(36, 20))

        input_user = ctk.CTkEntry(kotak_login, width=280, height=44, placeholder_text="Username")
        input_user.pack(padx=40, pady=6)

        input_sandi = ctk.CTkEntry(kotak_login, width=280, height=44, placeholder_text="Password", show="•")
        input_sandi.pack(padx=40, pady=6)

        def proses_masuk(event=None):
            if input_user.get() == ADMIN_USER and input_sandi.get() == ADMIN_PASS:
                self.halaman_utama()
            else:
                messagebox.showerror("Gagal", "Username atau password salah.")

        input_sandi.bind("<Return>", proses_masuk)
        tombol(kotak_login, "Masuk", proses_masuk, width=280).pack(padx=40, pady=(16, 36))

    def halaman_utama(self):
        self.bersihkan_wadah(self)

        sidebar = ctk.CTkFrame(self, fg_color=SIDE, corner_radius=0, width=220)
        sidebar.pack(side="left", fill="y")

        teks(sidebar, "♻ Campus Cycle\nPanel Pengelola", ukuran=18, warna=PUTIH, tebal=True).pack(padx=24, pady=28)

        daftar_menu = (
            ("Dashboard", self.tampilkan_dashboard),
            ("Catat Setoran", self.tampilkan_form_setoran),
            ("Daftar Penyetor", self.tampilkan_form_daftar),
            ("Riwayat", self.tampilkan_riwayat),
        )

        self.tombol_menu = {}
        for nama_menu, fungsi_tujuan in daftar_menu:
            btn = tombol(sidebar, nama_menu, fungsi_tujuan, warna=SIDE, anchor="w")
            btn.pack(fill="x", padx=14, pady=3)
            self.tombol_menu[nama_menu] = btn

        tombol(sidebar, "Keluar", self.halaman_login, warna="#2a3d6e").pack(
            side="bottom", fill="x", padx=14, pady=18
        )

        self.area_konten = ctk.CTkScrollableFrame(self, fg_color=BG)
        self.area_konten.pack(side="left", fill="both", expand=True, padx=20, pady=16)

        self.tampilkan_dashboard()

    def siapkan_halaman(self, nama_menu_aktif):
        for nama_menu, btn in self.tombol_menu.items():
            warna_tombol = UTAMA if nama_menu == nama_menu_aktif else SIDE
            btn.configure(fg_color=warna_tombol)

        self.bersihkan_wadah(self.area_konten)
        teks(self.area_konten, nama_menu_aktif, ukuran=26, tebal=True).pack(anchor="w", pady=(0, 14))

    def perbarui_poin_penyetor(self):
        for data_terbaru in self.db.ambil_semua_penyetor():
            penyetor_lokal = self.bank_sampah.cari_penyetor(data_terbaru.nim)
            if penyetor_lokal:
                penyetor_lokal.total_poin = data_terbaru.total_poin

    def tampilkan_dashboard(self):
        self.perbarui_poin_penyetor()
        self.siapkan_halaman("Dashboard")

        semua_penyetor = self.bank_sampah.daftar_penyetor
        jumlah_penyetor = len(semua_penyetor)
        jumlah_setoran = len(self.bank_sampah.daftar_setoran)
        total_seluruh_poin = sum(penyetor.total_poin for penyetor in semua_penyetor)

        wadah_ringkasan = ctk.CTkFrame(self.area_konten, fg_color="transparent")
        wadah_ringkasan.pack(anchor="w")

        kartu_ringkasan = (
            ("Penyetor", jumlah_penyetor, UNGU),
            ("Setoran sesi ini", jumlah_setoran, BIRU),
            ("Total poin", total_seluruh_poin, HIJAU),
        )

        for judul_kartu, angka, warna_kartu in kartu_ringkasan:
            teks_kartu = (
                (22, 18, judul_kartu, 15, False),
                (22, 48, str(angka), 40, True),
            )
            gradien(wadah_ringkasan, 232, 120, warna_kartu, teks_kartu).pack(side="left", padx=(0, 12))

        teks(self.area_konten, "Peringkat penyetor", ukuran=18, tebal=True).pack(anchor="w", pady=(18, 6))

        penyetor_urut = sorted(semua_penyetor, key=lambda penyetor: penyetor.total_poin, reverse=True)
        for peringkat, penyetor in enumerate(penyetor_urut, start=1):
            judul_baris = f"#{peringkat}  {penyetor.nama}"
            subjudul_baris = f"{penyetor.nim}  •  {penyetor.fakultas}"
            baris(self.area_konten, judul_baris, subjudul_baris, format_poin(penyetor.total_poin))

    def tampilkan_form_setoran(self):
        self.siapkan_halaman("Catat Setoran")

        wadah = kartu(self.area_konten)
        wadah.pack(fill="x")

        peta_penyetor = {}
        for penyetor in self.bank_sampah.daftar_penyetor:
            label_pilihan = f"{penyetor.nim} - {penyetor.nama}"
            peta_penyetor[label_pilihan] = penyetor

        pilih_penyetor = ctk.CTkComboBox(
            wadah,
            values=list(peta_penyetor.keys()),
            state="readonly",
            width=420,
            height=40,
        )
        pilih_penyetor.pack(padx=24, pady=(24, 10), anchor="w")

        kolom_berat = {}
        for jenis, info_sampah in JENIS_SAMPAH.items():
            teks(wadah, f"{jenis} (kg)  •  {info_sampah.POIN_PER_KG} poin/kg").pack(anchor="w", padx=24)
            input_berat = ctk.CTkEntry(wadah, width=420, height=40, placeholder_text="0")
            input_berat.pack(anchor="w", padx=24, pady=(0, 8))
            kolom_berat[jenis] = input_berat

        def jalankan_deteksi_kamera():
            try:
                jenis_terdeteksi = deteksi_dari_kamera()
            except ValueError as err:
                messagebox.showerror("Error", str(err))
                return

            if jenis_terdeteksi:
                kolom_berat[jenis_terdeteksi].focus_set()
                messagebox.showinfo("Terdeteksi", f"{jenis_terdeteksi}. Isi beratnya.")

        def simpan_setoran():
            pilihan_terpilih = pilih_penyetor.get()
            if pilihan_terpilih not in peta_penyetor:
                messagebox.showerror("Error", "Pilih penyetor dulu.")
                return

            try:
                daftar_sampah = self.ambil_daftar_sampah_dari_form(kolom_berat)
                self.perbarui_poin_penyetor()

                penyetor_terpilih = peta_penyetor[pilihan_terpilih]
                hasil_setoran = self.layanan_setoran.catat_setoran(penyetor_terpilih.nim, daftar_sampah)
                self.db.simpan_setoran(hasil_setoran)
            except ValueError as err:
                messagebox.showerror("Error", str(err))
                return

            messagebox.showinfo("Berhasil", f"Tersimpan: {format_poin(hasil_setoran.total_poin())}")
            self.tampilkan_form_setoran()

        tombol(wadah, "📷 Deteksi Sampah", jalankan_deteksi_kamera, width=420).pack(anchor="w", padx=24, pady=(8, 4))
        tombol(wadah, "Simpan Setoran", simpan_setoran, warna="#059669", width=420).pack(
            anchor="w", padx=24, pady=(4, 24)
        )

    def ambil_daftar_sampah_dari_form(self, kolom_berat):
        daftar_sampah = []
        for jenis, input_berat in kolom_berat.items():
            teks_berat = input_berat.get().strip().replace(",", ".")
            berat = float(teks_berat) if teks_berat else 0.0

            if berat < 0:
                raise ValueError("Berat tidak boleh negatif.")

            if berat > 0:
                objek_sampah = JENIS_SAMPAH[jenis](berat)
                daftar_sampah.append(objek_sampah)

        return daftar_sampah

    def tampilkan_form_daftar(self):
        self.siapkan_halaman("Daftar Penyetor")

        wadah = kartu(self.area_konten)
        wadah.pack(fill="x")

        input_nim = ctk.CTkEntry(wadah, width=420, height=40, placeholder_text="NIM")
        input_nama = ctk.CTkEntry(wadah, width=420, height=40, placeholder_text="Nama")
        pilih_fakultas = ctk.CTkComboBox(wadah, values=list(PRODI_UNESA), state="readonly", width=420, height=40)

        for komponen in (input_nim, input_nama, pilih_fakultas):
            komponen.pack(anchor="w", padx=24, pady=(16, 0))

        def simpan_penyetor_baru():
            nim = input_nim.get().strip()
            nama = input_nama.get().strip()
            fakultas = pilih_fakultas.get() or "Umum"

            if not nim or not nama:
                messagebox.showerror("Error", "NIM dan nama harus diisi.")
                return

            penyetor_baru = Penyetor(nim, nama, fakultas)
            try:
                self.bank_sampah.tambah_penyetor(penyetor_baru)
            except ValueError as err:
                messagebox.showerror("Error", str(err))
                return

            self.db.simpan_penyetor(penyetor_baru)
            messagebox.showinfo("Berhasil", f"{penyetor_baru.nama} terdaftar.")
            self.tampilkan_form_daftar()

        tombol(wadah, "Daftarkan", simpan_penyetor_baru, width=420).pack(anchor="w", padx=24, pady=24)

    def tampilkan_riwayat(self):
        self.siapkan_halaman("Riwayat")

        daftar_setoran = self.bank_sampah.daftar_setoran