from tkinter import messagebox
import customtkinter as ctk

from database.db_postgres import DatabasePostgres
from models.jenis_sampah import JENIS_SAMPAH
from models.penyetor import Penyetor
from services.leaderboard import LeaderboardFakultas
from services.redeem import LayananRedeem
from tema import *
from utils.format import format_poin

try:
    from vision.deteksi_sampah import deteksi_dari_kamera
except ImportError:
    def deteksi_dari_kamera():
        raise ValueError("Fitur deteksi belum dipasang")

try:
    from vision.scan_ktm import scan_ktm
except ImportError:
    def scan_ktm():
        raise ValueError("Fitur scan KTM belum dipasang")

ctk.set_appearance_mode("light")

WARNA_JENIS = {
    "Plastik": ("#1f3a78", "#6ADAFF"),
    "Logam": ("#b7791f", "#FFE14C"),
    "Kertas": ("#3f4a63", "#FF7ABF"),
}


class AplikasiMahasiswa(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Campus Cycle - Mahasiswa")
        self.geometry("1000x660")
        self.configure(fg_color=BG)
        self.resizable(False, False)

        self.db = DatabasePostgres()
        self.layanan_redeem = LayananRedeem()
        self.nim = None
        self.tombol_menu = {}

        self.halaman_login()

    def bersihkan_wadah(self, wadah):
        for widget in wadah.winfo_children():
            widget.destroy()

    def ambil_profil_mahasiswa(self):
        semua_penyetor = self.db.ambil_semua_penyetor()
        for penyetor in semua_penyetor:
            if penyetor.nim == self.nim:
                return penyetor
        return Penyetor(self.nim, "Mahasiswa", "-")

    def halaman_login(self):
        self.bersihkan_wadah(self)

        teks_banner = (
            (60, 230, "Campus Cycle", 46, True),
            (60, 300, "Setor sampah, kumpulkan poin.", 18, False),
        )
        gradien(self, 500, 660, UNGU, teks_banner, radius=0).place(x=0, y=0)

        kotak_login = kartu(self)
        kotak_login.place(relx=0.75, rely=0.5, anchor="center")

        teks(kotak_login, "Selamat datang 👋", ukuran=24, tebal=True).pack(padx=40, pady=(36, 4))
        teks(kotak_login, "Masuk dengan KTM kamu", ukuran=13, warna=ABU).pack(pady=(0, 24))
        tombol(kotak_login, "Scan KTM", self.proses_login, width=260).pack(padx=40, pady=(0, 36))

    def proses_login(self):
        try:
            nim_terbaca = scan_ktm()
        except ValueError as err:
            messagebox.showerror("Error", str(err))
            return

        if nim_terbaca:
            self.nim = nim_terbaca
            self.halaman_utama()

    def halaman_utama(self):
        self.bersihkan_wadah(self)

        sidebar = ctk.CTkFrame(self, fg_color=SIDE, corner_radius=0, width=220)
        sidebar.pack(side="left", fill="y")

        teks(sidebar, "♻ Campus Cycle", ukuran=18, warna=PUTIH, tebal=True).pack(padx=24, pady=28)

        daftar_menu = (
            ("Beranda", self.tampilkan_beranda),
            ("Deteksi Sampah", self.tampilkan_deteksi),
            ("Riwayat", self.tampilkan_riwayat),
            ("Tukar Poin", self.tampilkan_hadiah),
            ("Leaderboard", self.tampilkan_leaderboard),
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

        self.tampilkan_beranda()

    def siapkan_halaman(self, menu_aktif, judul_halaman):
        for nama_menu, btn in self.tombol_menu.items():
            warna_tombol = UTAMA if nama_menu == menu_aktif else SIDE
            btn.configure(fg_color=warna_tombol)

        self.bersihkan_wadah(self.area_konten)
        teks(self.area_konten, judul_halaman, ukuran=26, tebal=True).pack(anchor="w", pady=(0, 14))

    def cari_target_hadiah(self, poin_saat_ini):
        katalog = self.layanan_redeem.tampilkan_katalog()
        katalog_urut = sorted(katalog, key=lambda item: item.poin)

        for hadiah in katalog_urut:
            if hadiah.poin > poin_saat_ini:
                return hadiah

        return katalog_urut[-1]

    def tampilkan_beranda(self):
        mahasiswa = self.ambil_profil_mahasiswa()
        self.siapkan_halaman("Beranda", f"Halo, {mahasiswa.nama} 👋")

        target_hadiah = self.cari_target_hadiah(mahasiswa.total_poin)

        teks_kartu_poin = (
            (30, 20, f"{mahasiswa.nim}  |  {mahasiswa.fakultas}", 13, False),
            (30, 48, format_poin(mahasiswa.total_poin), 48, True),
            (30, 126, f"Target: {target_hadiah.nama} ({target_hadiah.poin} poin)", 14, False),
        )
        gradien(self.area_konten, 720, 170, UNGU, teks_kartu_poin).pack(anchor="w")

        progress_poin = ctk.CTkProgressBar(self.area_konten, progress_color=UTAMA, height=10, width=710)
        persentase = min(mahasiswa.total_poin / target_hadiah.poin, 1)
        progress_poin.set(persentase)
        progress_poin.pack(anchor="w", padx=5, pady=10)

        wadah_kartu_sampah = ctk.CTkFrame(self.area_konten, fg_color="transparent")
        wadah_kartu_sampah.pack(anchor="w", pady=10)

        for jenis, info_sampah in JENIS_SAMPAH.items():
            teks_jenis = (
                (22, 18, jenis, 17, True),
                (22, 48, str(info_sampah.POIN_PER_KG), 36, True),
                (22, 96, "poin / kg", 13, False),
            )
            kartu_jenis = gradien(wadah_kartu_sampah, 232, 130, WARNA_JENIS[jenis], teks_jenis)
            kartu_jenis.pack(side="left", padx=(0, 12))

        tombol(self.area_konten, "Cek jenis sampah dengan kamera", self.tampilkan_deteksi).pack(fill="x", padx=5)

    def tampilkan_deteksi(self):
        self.siapkan_halaman("Deteksi Sampah", "Deteksi Sampah")

        wadah = kartu(self.area_konten)
        wadah.pack(fill="x")

        label_hasil = teks(wadah, "📷\nArahkan sampah ke kamera", ukuran=22, warna=ABU, tebal=True)
        label_hasil.pack(pady=50)

        def mulai_kamera():
            try:
                jenis_terdeteksi = deteksi_dari_kamera()
            except ValueError as err:
                messagebox.showerror("Error", str(err))
                return

            if jenis_terdeteksi:
                poin_per_kg = JENIS_SAMPAH[jenis_terdeteksi].POIN_PER_KG
                warna_teks = WARNA_JENIS[jenis_terdeteksi][0]
                label_hasil.configure(
                    text=f"{jenis_terdeteksi}\n{poin_per_kg} poin/kg",
                    text_color=warna_teks,
                )

        tombol(wadah, "Buka Kamera", mulai_kamera, width=240).pack()
        teks(wadah, "SPASI ambil hasil • ESC batal. Penimbangan dilakukan petugas.", ukuran=12, warna=ABU).pack(pady=16)

    def tampilkan_riwayat(self):
        self.siapkan_halaman("Riwayat", "Riwayat Setoran")

        daftar_riwayat = self.db.ambil_riwayat(self.nim)
        if not daftar_riwayat:
            teks(self.area_konten, "Belum ada setoran.", warna=ABU).pack(anchor="w")
            return

        for waktu, detail, poin in daftar_riwayat:
            baris(self.area_konten, detail, str(waktu), f"+{poin}")

    def tampilkan_hadiah(self):
        mahasiswa = self.ambil_profil_mahasiswa()
        self.siapkan_halaman("Tukar Poin", "Tukar Poin")

        teks(self.area_konten, f"Saldo: {format_poin(mahasiswa.total_poin)}", ukuran=14, warna=ABU).pack(anchor="w")

        for item in self.layanan_redeem.tampilkan_katalog():
            keterangan = f"{format_poin(item.poin)} • stok {item.stok}"
            baris_hadiah = baris(self.area_konten, item.nama, keterangan, "")

            tombol_tukar = tombol(
                baris_hadiah,
                "Tukar",
                lambda kode_item=item.kode: self.proses_tukar_poin(kode_item),
                width=90,
            )
            tombol_tukar.place(relx=0.97, rely=0.5, anchor="e")

    def proses_tukar_poin(self, kode_hadiah):
        mahasiswa = self.ambil_profil_mahasiswa()
        try:
            pesan_sukses = self.layanan_redeem.tukar_poin(mahasiswa, kode_hadiah)
        except ValueError as err:
            messagebox.showerror("Gagal", str(err))
            return

        self.db.simpan_penyetor(mahasiswa)
        messagebox.showinfo("Berhasil", pesan_sukses)
        self.tampilkan_hadiah()

    def tampilkan_leaderboard(self):
        self.siapkan_halaman("Leaderboard", "Leaderboard Fakultas")

        semua_penyetor = self.db.ambil_semua_penyetor()
        peringkat_fakultas = LeaderboardFakultas().hitung_peringkat(semua_penyetor)

        ikon_medali = {1: "🥇", 2: "🥈", 3: "🥉"}

        for urutan, data_fakultas in enumerate(peringkat_fakultas, start=1):
            simbol = ikon_medali.get(urutan, f"#{urutan}")
            nama_fakultas = data_fakultas["fakultas"]
            total_poin = format_poin(data_fakultas["total_poin"])

            baris(self.area_konten, f"{simbol}  {nama_fakultas}", "Total poin fakultas", total_poin)


if __name__ == "__main__":
    AplikasiMahasiswa().mainloop()

