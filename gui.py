import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

from database.db_postgres import DatabasePostgres
from models.bank_sampah import BankSampah
from models.jenis_sampah import JENIS_SAMPAH
from models.penyetor import Penyetor
from services.layanan_setoran import LayananSetoran
from utils.format import format_poin

# ── Palet warna green campus ──────────────────────────────────────────────────
BG        = "#f0f7f0"      # background utama
PRIMARY   = "#2e7d32"      # hijau tua (header, tombol)
SECONDARY = "#4caf50"      # hijau tengah
ACCENT    = "#a5d6a7"      # hijau muda (hover / strip)
WHITE     = "#ffffff"
TEXT_DARK = "#1b5e20"
TEXT_GRAY = "#555555"
# ─────────────────────────────────────────────────────────────────────────────

ASSETS = os.path.join(os.path.dirname(__file__), "assets")


class AplikasiBankSampah(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Campus Cycle — Bank Sampah Kampus")
        self.geometry("720x520")
        self.minsize(640, 460)
        self.configure(bg=BG)

        self.bank    = BankSampah("Bank Sampah Kampus")
        self.layanan = LayananSetoran(self.bank)
        self.db      = DatabasePostgres()
        self.entry_berat = {}

        self._build_style()
        self._load_images()
        self._buat_header()
        self._buat_body()
        self.refresh()

    # ── Style ttk ──────────────────────────────────────────────────────────────
    def _build_style(self):
        s = ttk.Style(self)
        s.theme_use("clam")

        s.configure(".",            background=BG,      foreground=TEXT_DARK,
                    font=("Segoe UI", 10))
        s.configure("TFrame",       background=BG)
        s.configure("TLabel",       background=BG,      foreground=TEXT_DARK)
        s.configure("TLabelframe",  background=BG,      foreground=PRIMARY)
        s.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"), foreground=PRIMARY)

        s.configure("TNotebook",    background=PRIMARY, tabmargins=[2, 4, 0, 0])
        s.configure("TNotebook.Tab",background=SECONDARY, foreground=WHITE,
                    padding=[12, 6], font=("Segoe UI", 9, "bold"))
        s.map("TNotebook.Tab",
              background=[("selected", PRIMARY)],
              foreground=[("selected", WHITE)])

        s.configure("Green.TButton", background=PRIMARY,  foreground=WHITE,
                    font=("Segoe UI", 10, "bold"), relief="flat", padding=[14, 6])
        s.map("Green.TButton",
              background=[("active", SECONDARY)],
              foreground=[("active", WHITE)])

        s.configure("Treeview",         background=WHITE,    foreground=TEXT_DARK,
                    fieldbackground=WHITE, rowheight=26)
        s.configure("Treeview.Heading", background=PRIMARY,  foreground=WHITE,
                    font=("Segoe UI", 9, "bold"))
        s.map("Treeview",               background=[("selected", ACCENT)],
                                        foreground=[("selected", TEXT_DARK)])

        s.configure("TEntry",       fieldbackground=WHITE, foreground=TEXT_DARK,
                    insertcolor=TEXT_DARK)
        s.configure("TCombobox",    fieldbackground=WHITE, foreground=TEXT_DARK)

        s.configure("Status.TLabel", background=PRIMARY, foreground=WHITE,
                    font=("Segoe UI", 9), anchor="center", padding=[0, 4])

    # ── Gambar ─────────────────────────────────────────────────────────────────
    def _load_images(self):
        self._img_recycle = self._load_img("recycle_icon.png", (40, 40))
        self._img_unesa   = self._load_img("logo_unesa.png",   (48, 48))

    def _load_img(self, filename, size):
        path = os.path.join(ASSETS, filename)
        if not os.path.exists(path):
            return None
        try:
            img = Image.open(path).convert("RGBA").resize(size, Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception:
            return None

    # ── Header ─────────────────────────────────────────────────────────────────
    def _buat_header(self):
        hdr = tk.Frame(self, bg=PRIMARY, height=70)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)

        # logo recycle (kiri)
        RECYCLE_EMOJI = "♻"
        lbl_recycle = tk.Label(hdr, text=RECYCLE_EMOJI, font=("Segoe UI", 28),
                               bg=PRIMARY, fg=WHITE)
        if self._img_recycle:
            lbl_recycle = tk.Label(hdr, image=self._img_recycle, bg=PRIMARY)
        lbl_recycle.pack(side="left", padx=14)

        # judul (tengah)
        center = tk.Frame(hdr, bg=PRIMARY)
        center.pack(side="left", expand=True)
        tk.Label(center, text="Campus Cycle", font=("Segoe UI", 18, "bold"),
                 bg=PRIMARY, fg=WHITE).pack()
        tk.Label(center, text="Bank Sampah Kampus — UNESA",
                 font=("Segoe UI", 9), bg=PRIMARY, fg=ACCENT).pack()

        # logo UNESA (kanan)
        if self._img_unesa:
            tk.Label(hdr, image=self._img_unesa, bg=PRIMARY).pack(side="right", padx=14)
        else:
            tk.Label(hdr, text="UNESA", font=("Segoe UI", 11, "bold"),
                     bg=PRIMARY, fg=ACCENT).pack(side="right", padx=14)

    # ── Body (notebook) ────────────────────────────────────────────────────────
    def _buat_body(self):
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=8)

        t1 = ttk.Frame(notebook, padding=16)
        t2 = ttk.Frame(notebook, padding=16)
        t3 = ttk.Frame(notebook, padding=10)
        t4 = ttk.Frame(notebook, padding=10)
        notebook.add(t1, text="  ➕ Daftar Penyetor  ")
        notebook.add(t2, text="  ♻ Catat Setoran  ")
        notebook.add(t3, text="  🏆 Penyetor & Poin  ")
        notebook.add(t4, text="  📋 Riwayat  ")

        self.buat_tab_daftar(t1)
        self.buat_tab_setor(t2)
        self.buat_tab_penyetor(t3)
        self.buat_tab_riwayat(t4)

        self.status = ttk.Label(self, style="Status.TLabel")
        self.status.pack(fill="x")

    # ── Tab 1: Daftar ──────────────────────────────────────────────────────────
    def buat_tab_daftar(self, tab):
        for i, (lbl, attr) in enumerate([("NIM", "entry_nim"),
                                          ("Nama", "entry_nama"),
                                          ("Fakultas", "entry_fakultas")]):
            ttk.Label(tab, text=lbl).grid(row=i, column=0, sticky="w", pady=6)
            e = ttk.Entry(tab, width=32)
            e.grid(row=i, column=1, pady=6, padx=12)
            setattr(self, attr, e)

        ttk.Button(tab, text="✔  Daftarkan", style="Green.TButton",
                   command=self.daftar_penyetor).grid(row=3, column=1, sticky="w",
                                                       padx=12, pady=12)

    # ── Tab 2: Setor ───────────────────────────────────────────────────────────
    def buat_tab_setor(self, tab):
        ttk.Label(tab, text="Penyetor").grid(row=0, column=0, sticky="w", pady=6)
        self.combo_penyetor = ttk.Combobox(tab, state="readonly", width=30)
        self.combo_penyetor.grid(row=0, column=1, pady=6, padx=12)

        for i, (jenis, kelas) in enumerate(JENIS_SAMPAH.items(), start=1):
            ttk.Label(tab, text=f"Berat {jenis} (kg) — {kelas.POIN_PER_KG} poin/kg").grid(
                row=i, column=0, sticky="w", pady=6)
            e = ttk.Entry(tab, width=32)
            e.insert(0, "0")
            e.grid(row=i, column=1, pady=6, padx=12)
            self.entry_berat[jenis] = e

        ttk.Button(tab, text="💾  Simpan Setoran", style="Green.TButton",
                   command=self.simpan_setoran).grid(row=len(JENIS_SAMPAH)+1,
                                                      column=1, sticky="w",
                                                      padx=12, pady=12)

    # ── Tab 3: Penyetor ────────────────────────────────────────────────────────
    def buat_tab_penyetor(self, tab):
        self.tabel_penyetor = ttk.Treeview(
            tab, columns=("nim","nama","fakultas","poin"), show="headings")
        for col, txt, w in (("nim","NIM",110),("nama","Nama",180),
                             ("fakultas","Fakultas",130),("poin","Total Poin",100)):
            self.tabel_penyetor.heading(col, text=txt)
            self.tabel_penyetor.column(col, width=w)
        self.tabel_penyetor.pack(fill="both", expand=True)

    # ── Tab 4: Riwayat ─────────────────────────────────────────────────────────
    def buat_tab_riwayat(self, tab):
        self.tabel_riwayat = ttk.Treeview(
            tab, columns=("no","penyetor","isi","poin"), show="headings")
        for col, txt, w in (("no","No",40),("penyetor","Penyetor",120),
                             ("isi","Isi Setoran",300),("poin","Poin",90)):
            self.tabel_riwayat.heading(col, text=txt)
            self.tabel_riwayat.column(col, width=w)
        self.tabel_riwayat.pack(fill="both", expand=True)

    # ── Aksi ───────────────────────────────────────────────────────────────────
    def daftar_penyetor(self):
        nim      = self.entry_nim.get().strip()
        nama     = self.entry_nama.get().strip()
        fakultas = self.entry_fakultas.get().strip() or "Umum"
        if not nim or not nama:
            messagebox.showerror("Error", "NIM dan nama harus diisi.")
            return
        try:
            self.bank.tambah_penyetor(Penyetor(nim, nama, fakultas))
            self.db.simpan_penyetor(self.bank.daftar_penyetor[-1])
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return
        messagebox.showinfo("Berhasil", f"{nama} berhasil didaftarkan. ✔")
        for e in (self.entry_nim, self.entry_nama, self.entry_fakultas):
            e.delete(0, tk.END)
        self.refresh()

    def simpan_setoran(self):
        idx = self.combo_penyetor.current()
        if idx < 0:
            messagebox.showerror("Error", "Pilih penyetor dulu.")
            return
        penyetor = self.bank.daftar_penyetor[idx]
        daftar_sampah = []
        try:
            for jenis, entry in self.entry_berat.items():
                berat = float(entry.get().strip().replace(",", ".") or "0")
                if berat < 0:
                    raise ValueError
                if berat > 0:
                    daftar_sampah.append(JENIS_SAMPAH[jenis](berat))
        except ValueError:
            messagebox.showerror("Error", "Berat harus angka positif, contoh: 2 atau 1.5")
            return
        try:
            setoran = self.layanan.catat_setoran(penyetor.nim, daftar_sampah)
            self.db.simpan_setoran(setoran)
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return
        messagebox.showinfo("Berhasil",
            f"Setoran #{setoran.nomor} tersimpan ✔\n{format_poin(setoran.total_poin())}")
        for e in self.entry_berat.values():
            e.delete(0, tk.END)
            e.insert(0, "0")
        self.refresh()

    def refresh(self):
        penyetor = self.bank.daftar_penyetor
        self.combo_penyetor["values"] = [f"{p.nim} — {p.nama}" for p in penyetor]

        self.tabel_penyetor.delete(*self.tabel_penyetor.get_children())
        for p in penyetor:
            self.tabel_penyetor.insert("", tk.END,
                values=(p.nim, p.nama, getattr(p,"fakultas","Umum"), format_poin(p.total_poin)))

        self.tabel_riwayat.delete(*self.tabel_riwayat.get_children())
        for s in reversed(self.bank.daftar_setoran):
            isi = ", ".join(f"{i.sampah.jenis} {i.sampah.berat} kg" for i in s.items)
            self.tabel_riwayat.insert("", tk.END,
                values=(s.nomor, s.penyetor.nama, isi, format_poin(s.total_poin())))

        total = sum(p.total_poin for p in penyetor)
        self.status.config(
            text=f"  ♻  Penyetor: {len(penyetor)}   |   "
                 f"Setoran: {len(self.bank.daftar_setoran)}   |   "
                 f"Total Poin: {format_poin(total)}  "
        )


if __name__ == "__main__":
    AplikasiBankSampah().mainloop()
