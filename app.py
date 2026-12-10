import os
from tkinter import messagebox

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from database.db_postgres import DatabasePostgres
from gui_mahasiswa import AplikasiMahasiswa
from gui_pengelola import ADMIN_PASS, ADMIN_USER, AplikasiPengelola
from models.penyetor import Penyetor
from tema import *
from utils.data_unesa import PRODI_UNESA

try:
    from vision.scan_ktm import scan_ktm
except ImportError:
    def scan_ktm():
        raise ValueError("Fitur scan KTM belum dipasang (folder vision).")

ctk.set_appearance_mode("light")

WARNA_KREM = "#fffaf0"
FOLDER_ASET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def buat_gambar_latar():
    """Susun latar belakang login: foto kampus, lingkaran emas, maskot, dan kartu form."""
    ukuran_kanvas = (2000, 1320)
    path_foto = os.path.join(FOLDER_ASET, "kampus_unesa.jpg")

    if os.path.exists(path_foto):
        kanvas = ImageOps.fit(Image.open(path_foto).convert("RGB"), ukuran_kanvas, Image.LANCZOS)
        kanvas = kanvas.filter(ImageFilter.UnsharpMask(radius=3, percent=110, threshold=3))
        kanvas = ImageEnhance.Brightness(kanvas).enhance(0.55).convert("RGBA")
    else:
        kanvas = Image.new("RGBA", ukuran_kanvas, (31, 47, 92, 255))

    kuas = ImageDraw.Draw(kanvas)

    kuas.ellipse((20, 270, 940, 1190), fill=(242, 179, 61, 255))
    path_maskot = os.path.join(FOLDER_ASET, "maskot.png")
    if os.path.exists(path_maskot):
        maskot = ImageOps.contain(Image.open(path_maskot).convert("RGBA"), (900, 1120))
        posisi_maskot = (480 - maskot.width // 2, 1300 - maskot.height)
        kanvas.alpha_composite(maskot, posisi_maskot)

    # 3. Gambar kotak kartu krem & tempel logo UNESA di sisi kanan
    kuas.rounded_rectangle((1060, 150, 1900, 1170), 56, fill=WARNA_KREM, outline="#f2b33d", width=5)
    path_logo = os.path.join(FOLDER_ASET, "logo_unesa.png")
    if os.path.exists(path_logo):
        logo = ImageOps.contain(Image.open(path_logo).convert("RGBA"), (110, 110))
        posisi_logo = (1480 - logo.width // 2, 180)
        kanvas.alpha_composite(logo, posisi_logo)

    return kanvas


class JendelaLogin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Campus Cycle - Login")
        self.geometry("1000x660")
        self.resizable(False, False)
        self.configure(fg_color=BG)

        self.data_login = None 
        self.db = DatabasePostgres()
        self.protocol("WM_DELETE_WINDOW", self.quit)

        self.siapkan_tampilan()

    def siapkan_tampilan(self):
        gambar_latar = ctk.CTkImage(buat_gambar_latar(), size=(1000, 660))
        ctk.CTkLabel(self, text="", image=gambar_latar).place(x=0, y=0)

        teks(self, "Selamat Datang", 28, tebal=True, fg_color=WARNA_KREM).place(x=740, y=170, anchor="center")
        teks(self, "Masuk ke Campus Cycle", 13, ABU, fg_color=WARNA_KREM).place(x=740, y=205, anchor="center")

        tombol_peran = ctk.CTkSegmentedButton(
            self,
            values=["Mahasiswa", "Pengelola"],
            width=300,
            height=40,
            selected_color=SIDE,
            selected_hover_color=HOVER,
            unselected_color="#8793ad",
            fg_color="#8793ad",
            bg_color=WARNA_KREM,
            command=self.ganti_mode_login,
            dynamic_resizing=False,
        )
        tombol_peran.place(x=740, y=255, anchor="center")

        self.wadah_form = ctk.CTkFrame(self, fg_color=WARNA_KREM, corner_radius=0, width=300, height=220)
        self.wadah_form.place(x=590, y=295)
        self.wadah_form.pack_propagate(False)

        tombol_peran.set("Mahasiswa")
        self.ganti_mode_login("Mahasiswa")

    def ganti_mode_login(self, peran):
        for widget in self.wadah_form.winfo_children():
            widget.destroy()

        if peran == "Mahasiswa":
            teks(self.wadah_form, "Arahkan KTM ke kamera", 13, ABU).pack(pady=(30, 16))
            tombol(self.wadah_form, "📷 Scan KTM", self.proses_login_mahasiswa, EMAS, width=300).pack()
        else:
            self.tampilkan_form_pengelola()

    def tampilkan_form_pengelola(self):
        input_user = ctk.CTkEntry(self.wadah_form, width=300, height=44, placeholder_text="Username")
        input_user.pack(pady=6)

        input_sandi = ctk.CTkEntry(self.wadah_form, width=300, height=44, placeholder_text="Password", show="•")
        input_sandi.pack(pady=6)

        def cek_login_admin(event=None):
            if input_user.get() == ADMIN_USER and input_sandi.get() == ADMIN_PASS:
                self.selesai_login("Pengelola")
            else:
                messagebox.showerror("Gagal", "Username atau password salah.")

        input_sandi.bind("<Return>", cek_login_admin)
        tombol(self.wadah_form, "Masuk  →", cek_login_admin, EMAS, width=300).pack(pady=12)

    def proses_login_mahasiswa(self):
        try:
            nim = scan_ktm()
        except ValueError as err:
            messagebox.showerror("Error", str(err))
            return

        if not nim:
            return

        semua_penyetor = self.db.ambil_semua_penyetor()
        sudah_terdaftar = False
        for penyetor in semua_penyetor:
            if penyetor.nim == nim:
                sudah_terdaftar = True
                break

        if sudah_terdaftar:
            self.selesai_login("Mahasiswa", nim)
        else:
            mau_daftar = messagebox.askyesno("Belum terdaftar", f"KTM {nim} belum terdaftar.\nDaftar sekarang?")
            if mau_daftar:
                self.buka_popup_daftar(nim)

    def buka_popup_daftar(self, nim):
        popup = ctk.CTkToplevel(self)
        popup.title("Daftar Mahasiswa")
        popup.geometry("380x400")
        popup.configure(fg_color=WARNA_KREM)
        popup.after(100, popup.grab_set)

        teks(popup, "Daftar Akun", 22, tebal=True, fg_color=WARNA_KREM).pack(pady=(24, 4))
        teks(popup, f"NIM: {nim}", 13, ABU, fg_color=WARNA_KREM).pack(pady=(0, 16))

        input_nama = ctk.CTkEntry(popup, width=300, height=42, placeholder_text="Nama lengkap")
        input_nama.pack(pady=6)

        pilih_fakultas = ctk.CTkComboBox(popup, values=list(PRODI_UNESA), state="readonly", width=300, height=42)
        pilih_fakultas.set("Pilih fakultas")
        pilih_fakultas.pack(pady=6)

        def simpan_data():
            nama = input_nama.get().strip()
            fakultas = pilih_fakultas.get()

            if not nama or fakultas not in PRODI_UNESA:
                messagebox.showerror("Error", "Isi nama dan pilih fakultas.", parent=popup)
                return

            mahasiswa_baru = Penyetor(nim, nama, fakultas)
            self.db.simpan_penyetor(mahasiswa_baru)
            popup.destroy()

            messagebox.showinfo("Berhasil", "Pendaftaran berhasil. Kamu langsung masuk.")
            self.selesai_login("Mahasiswa", nim)

        tombol(popup, "Daftar & Masuk", simpan_data, EMAS, width=300).pack(pady=24)

    def selesai_login(self, peran, nim=None):
        self.data_login = (peran, nim)
        self.quit()


def jalankan_aplikasi_utama(peran, nim):
    if peran == "Mahasiswa":
        aplikasi = AplikasiMahasiswa()
    else:
        aplikasi = AplikasiPengelola()

    aplikasi.nim = nim
    status_logout = False

    def saat_klik_keluar():
        nonlocal status_logout
        status_logout = True
        aplikasi.quit()

    aplikasi.halaman_login = saat_klik_keluar
    aplikasi.protocol("WM_DELETE_WINDOW", aplikasi.quit)

    aplikasi.halaman_utama()
    aplikasi.mainloop()
    aplikasi.destroy()

    return status_logout


if __name__ == "__main__":
    while True:
        jendela_login = JendelaLogin()
        jendela_login.mainloop()
        hasil_login = jendela_login.data_login
        jendela_login.destroy()

        if hasil_login is None:
            break

        peran, nim = hasil_login
        apakah_logout = jalankan_aplikasi_utama(peran, nim)

        if not apakah_logout:
            break