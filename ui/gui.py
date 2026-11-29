import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.bank_sampah import BankSampah
from models.penyetor import Penyetor
from models.jenis_sampah import JENIS_SAMPAH
from services.layanan_setoran import LayananSetoran
from utils.format import format_poin

HIJAU_TUA = "#1B5E20"
HIJAU = "#2E7D32"
HIJAU_MUDA = "#4CAF50"
HIJAU_CERAH = "#A5D6A7"
BG = "#E8F5E9"
PUTIH = "#FFFFFF"
EMAS = "#C8A436"


def gambar_logo(parent, size=46):
    canvas = tk.Canvas(parent, width=size, height=size, bg=HIJAU_TUA, highlightthickness=0)
    mid = size // 2
    canvas.create_oval(2, 2, size - 2, size - 2, outline=EMAS, width=2, fill=HIJAU_TUA)
    canvas.create_rectangle(mid - 3, 10, mid + 3, size - 16, fill=EMAS, outline="")
    canvas.create_polygon(mid - 3, 10, mid, 4, mid + 3, 10, fill=EMAS, outline="")
    for i, dy in enumerate([8, 14, 22]):
        canvas.create_arc(4, dy, mid - 2 + i * 2, size - 10,
                          start=30 + i * 10, extent=55 - i * 5,
                          outline=EMAS, width=2, style=tk.ARC)
        canvas.create_arc(mid + 2 - i * 2, dy, size - 4, size - 10,
                          start=95 + i * 10, extent=55 - i * 5,
                          outline=EMAS, width=2, style=tk.ARC)
    canvas.create_text(mid, size - 7, text="UNESA", fill=EMAS,
                       font=("Arial", max(6, int(size * 0.14)), "bold"))
    return canvas


def load_logo(parent, size=46):
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    path = os.path.join(root_dir, "assets", "logo_unesa.png")
    if os.path.exists(path):
        try:
            from PIL import Image, ImageTk
            img = Image.open(path).resize((size, size), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            lbl = tk.Label(parent, image=photo, bg=HIJAU_TUA)
            lbl.image = photo
            return lbl
        except Exception:
            pass
    return gambar_logo(parent, size)


class AplikasiBankSampah(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Campus Cycle - Bank Sampah Kampus")
        self.geometry("760x540")
        self.minsize(640, 480)
        self.configure(bg=BG)

        self.bank = BankSampah("Bank Sampah Kampus")
        self.layanan = LayananSetoran(self.bank)
        self.entry_berat = {}

        self.setup_style()
        self.buat_header()
        self.buat_tabs()
        self.buat_statusbar()
        self.refresh()

    def setup_style(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure("TNotebook", background=BG)
        s.configure("TNotebook.Tab", background=HIJAU_CERAH, foreground=HIJAU_TUA,
                     padding=[12, 5], font=("Segoe UI", 9, "bold"))
        s.map("TNotebook.Tab",
              background=[("selected", HIJAU)], foreground=[("selected", PUTIH)])
        s.configure("TFrame", background=BG)
        s.configure("TLabel", background=BG, foreground="#1A1A1A", font=("Segoe UI", 10))
        s.configure("Sub.TLabel", background=BG, foreground="#555", font=("Segoe UI", 9))
        s.configure("Judul.TLabel", background=BG, foreground=HIJAU_TUA,
                     font=("Segoe UI", 11, "bold"))
        s.configure("TButton", background=HIJAU, foreground=PUTIH,
                     font=("Segoe UI", 9, "bold"), padding=6, relief="flat")
        s.map("TButton", background=[("active", HIJAU_MUDA)])
        s.configure("TEntry", fieldbackground=PUTIH, foreground="#1A1A1A",
                     font=("Segoe UI", 10))
        s.configure("Treeview", background=PUTIH, foreground="#1A1A1A",
                     fieldbackground=PUTIH, rowheight=24, font=("Segoe UI", 9))
        s.configure("Treeview.Heading", background=HIJAU_TUA, foreground=PUTIH,
                     font=("Segoe UI", 9, "bold"), relief="flat")
        s.map("Treeview", background=[("selected", HIJAU_MUDA)])

    def buat_header(self):
        header = tk.Frame(self, bg=HIJAU_TUA, height=68)
        header.pack(fill="x")
        header.pack_propagate(False)

        logo = load_logo(header, 46)
        logo.pack(side="left", padx=(12, 8), pady=11)

        info = tk.Frame(header, bg=HIJAU_TUA)
        info.pack(side="left", pady=10)
        tk.Label(info, text="Campus Cycle - Bank Sampah Kampus",
                 bg=HIJAU_TUA, fg=PUTIH, font=("Segoe UI", 13, "bold")).pack(anchor="w")
        tk.Label(info, text="Universitas Negeri Surabaya (UNESA)",
                 bg=HIJAU_TUA, fg=HIJAU_CERAH, font=("Segoe UI", 9)).pack(anchor="w")

    def buat_tabs(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=(8, 0))

        tab_daftar = ttk.Frame(self.notebook, padding=16)
        tab_setor = ttk.Frame(self.notebook, padding=16)
        tab_penyetor = ttk.Frame(self.notebook, padding=10)
        tab_riwayat = ttk.Frame(self.notebook, padding=10)

        self.notebook.add(tab_daftar, text=" Daftar Penyetor ")
        self.notebook.add(tab_setor, text=" Catat Setoran ")
        self.notebook.add(tab_penyetor, text=" Penyetor & Poin ")
        self.notebook.add(tab_riwayat, text=" Riwayat Setoran ")

        self.isi_tab_daftar(tab_daftar)
        self.isi_tab_setor(tab_setor)
        self.isi_tab_penyetor(tab_penyetor)
        self.isi_tab_riwayat(tab_riwayat)

    def isi_tab_daftar(self, tab):
        ttk.Label(tab, text="Daftarkan Mahasiswa Baru", style="Judul.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        ttk.Label(tab, text="NIM").grid(row=1, column=0, sticky="w", pady=6)
        self.inp_nim = ttk.Entry(tab, width=32)
        self.inp_nim.grid(row=1, column=1, pady=6, padx=(10, 0))

        ttk.Label(tab, text="Nama").grid(row=2, column=0, sticky="w", pady=6)
        self.inp_nama = ttk.Entry(tab, width=32)
        self.inp_nama.grid(row=2, column=1, pady=6, padx=(10, 0))

        ttk.Label(tab, text="Fakultas").grid(row=3, column=0, sticky="w", pady=6)
        self.inp_fakultas = ttk.Entry(tab, width=32)
        self.inp_fakultas.grid(row=3, column=1, pady=6, padx=(10, 0))

        ttk.Button(tab, text="Daftarkan", command=self.daftar_penyetor).grid(
            row=4, column=1, sticky="w", padx=(10, 0), pady=14)

        self.inp_nim.bind("<Return>", lambda e: self.inp_nama.focus())
        self.inp_nama.bind("<Return>", lambda e: self.inp_fakultas.focus())
        self.inp_fakultas.bind("<Return>", lambda e: self.daftar_penyetor())

    def isi_tab_setor(self, tab):
        ttk.Label(tab, text="Input Setoran Sampah", style="Judul.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        ttk.Label(tab, text="Penyetor").grid(row=1, column=0, sticky="w", pady=6)
        self.combo_penyetor = ttk.Combobox(tab, state="readonly", width=30)
        self.combo_penyetor.grid(row=1, column=1, pady=6, padx=(10, 0))

        baris = 2
        for jenis, kelas in JENIS_SAMPAH.items():
            ttk.Label(tab, text=f"Berat {jenis} (kg) - {kelas.POIN_PER_KG} poin/kg").grid(
                row=baris, column=0, sticky="w", pady=5)
            entry = ttk.Entry(tab, width=32)
            entry.insert(0, "0")
            entry.grid(row=baris, column=1, pady=5, padx=(10, 0))
            self.entry_berat[jenis] = entry
            baris += 1

        ttk.Button(tab, text="Simpan Setoran", command=self.simpan_setoran).grid(
            row=baris, column=1, sticky="w", padx=(10, 0), pady=14)

    def isi_tab_penyetor(self, tab):
        ttk.Label(tab, text="Daftar Penyetor & Total Poin",
                  style="Judul.TLabel").pack(anchor="w", pady=(0, 8))
        frame = ttk.Frame(tab)
        frame.pack(fill="both", expand=True)

        self.tabel_penyetor = ttk.Treeview(
            frame, columns=("nim", "nama", "fakultas", "poin"), show="headings")
        for col, text, w in [("nim", "NIM", 110), ("nama", "Nama", 180),
                              ("fakultas", "Fakultas", 150), ("poin", "Total Poin", 100)]:
            self.tabel_penyetor.heading(col, text=text)
            self.tabel_penyetor.column(col, width=w, anchor="center")

        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.tabel_penyetor.yview)
        self.tabel_penyetor.configure(yscrollcommand=scroll.set)
        self.tabel_penyetor.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def isi_tab_riwayat(self, tab):
        ttk.Label(tab, text="Riwayat Setoran",
                  style="Judul.TLabel").pack(anchor="w", pady=(0, 8))
        frame = ttk.Frame(tab)
        frame.pack(fill="both", expand=True)

        self.tabel_riwayat = ttk.Treeview(
            frame, columns=("no", "waktu", "penyetor", "isi", "poin"), show="headings")
        for col, text, w in [("no", "No", 36), ("waktu", "Waktu", 140),
                              ("penyetor", "Penyetor", 120),
                              ("isi", "Isi Setoran", 220), ("poin", "Poin", 80)]:
            self.tabel_riwayat.heading(col, text=text)
            self.tabel_riwayat.column(col, width=w, anchor="center")

        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.tabel_riwayat.yview)
        self.tabel_riwayat.configure(yscrollcommand=scroll.set)
        self.tabel_riwayat.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def buat_statusbar(self):
        self.status = tk.Label(self, text="Siap.", anchor="center",
                               bg=HIJAU, fg=PUTIH, font=("Segoe UI", 9), pady=4)
        self.status.pack(fill="x", side="bottom")

    def daftar_penyetor(self):
        nim = self.inp_nim.get().strip()
        nama = self.inp_nama.get().strip()
        fakultas = self.inp_fakultas.get().strip() or "Umum"

        if not nim or not nama:
            messagebox.showerror("Error", "NIM dan Nama harus diisi!", parent=self)
            return
        try:
            self.bank.tambah_penyetor(Penyetor(nim, nama, fakultas))
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)
            return

        messagebox.showinfo("Berhasil", f"{nama} ({nim}) berhasil didaftarkan.", parent=self)
        self.inp_nim.delete(0, tk.END)
        self.inp_nama.delete(0, tk.END)
        self.inp_fakultas.delete(0, tk.END)
        self.refresh()

    def simpan_setoran(self):
        idx = self.combo_penyetor.current()
        if idx < 0:
            messagebox.showerror("Error", "Pilih penyetor dulu!", parent=self)
            return

        penyetor = self.bank.daftar_penyetor[idx]
        daftar_sampah = []

        try:
            for jenis, entry in self.entry_berat.items():
                teks = entry.get().strip().replace(",", ".") or "0"
                berat = float(teks)
                if berat < 0:
                    raise ValueError("Berat negatif")
                if berat > 0:
                    daftar_sampah.append(JENIS_SAMPAH[jenis](berat))
        except ValueError:
            messagebox.showerror("Error",
                                 "Berat harus angka positif, contoh: 2 atau 1.5", parent=self)
            return

        try:
            setoran = self.layanan.catat_setoran(penyetor.nim, daftar_sampah)
        except ValueError as e:
            messagebox.showerror("Error", str(e), parent=self)
            return

        messagebox.showinfo("Berhasil",
                            f"Setoran #{setoran.nomor} tersimpan.\n"
                            f"Penyetor: {penyetor.nama}\n"
                            f"Total: {format_poin(setoran.total_poin())}", parent=self)
        for entry in self.entry_berat.values():
            entry.delete(0, tk.END)
            entry.insert(0, "0")
        self.refresh()

    def refresh(self):
        daftar_p = self.bank.daftar_penyetor
        daftar_s = self.bank.daftar_setoran

        self.combo_penyetor["values"] = [f"{p.nim} - {p.nama}" for p in daftar_p]

        self.tabel_penyetor.delete(*self.tabel_penyetor.get_children())
        for p in daftar_p:
            fak = getattr(p, "fakultas", "Umum")
            self.tabel_penyetor.insert(
                "", tk.END, values=(p.nim, p.nama, fak, format_poin(p.total_poin)))

        self.tabel_riwayat.delete(*self.tabel_riwayat.get_children())
        for s in reversed(daftar_s):
            isi = ", ".join(f"{i.sampah.jenis} {i.sampah.berat}kg" for i in s.items)
            self.tabel_riwayat.insert(
                "", tk.END,
                values=(s.nomor, s.waktu, s.penyetor.nama, isi, format_poin(s.total_poin())))

        total = sum(p.total_poin for p in daftar_p)
        berat = round(sum(s.total_berat() for s in daftar_s), 2)
        self.status.config(
            text=f"Penyetor: {len(daftar_p)}  |  Setoran: {len(daftar_s)}  |  "
                 f"Berat: {berat} kg  |  Poin: {format_poin(total)}")


if __name__ == "__main__":
    app = AplikasiBankSampah()
    app.mainloop()
