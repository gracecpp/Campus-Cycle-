# Campus Cycle – Bank Sampah Kampus

> Sistem digitalisasi bank sampah kampus berbasis **Pemrograman Berorientasi Objek (OOP)** dengan Python.  
> Mata Kuliah: Pemrograman Berbasis Objek — UNESA, 2026

---

## 👥 Tim Pengembang

| No | Nama | NIM | Bagian |
|----|------|-----|--------|
| 1 | Maria Bryghita Sora Gracya | 25032014044 | Layanan setoran, utils, database, ekspor laporan |
| 2 | Dimas Prabowo Adi Negoro | 25032014068 | Model sampah inti, redeem, analytics, leaderboard |
| 3 | Raffi Khairan Hidayat | 25032014040 | Model akun & transaksi, GUI Tkinter, CLI, unit testing |

---

## 📋 Deskripsi Aplikasi

**Campus Cycle** adalah aplikasi pencatatan bank sampah kampus yang menggantikan sistem manual berbasis kertas. Mahasiswa dapat menyetorkan sampah terpilah (plastik, kertas, logam) dan mendapatkan poin yang bisa ditukarkan dengan reward kampus.

### Fitur Utama
- ✅ Pendaftaran penyetor berbasis validasi NIM unik
- ✅ Pencatatan setoran multi-kategori dengan konversi poin otomatis
- ✅ Antarmuka grafis (GUI Tkinter) tema hijau kampus + logo UNESA
- ✅ Antarmuka konsol (CLI) untuk operasional cepat
- ✅ Riwayat setoran bernomor urut secara real-time
- ✅ Sistem redeem poin & katalog reward kampus
- ✅ Kalkulator jejak karbon (CO₂)
- ✅ Papan peringkat (leaderboard) antarfakultas
- ✅ Ekspor laporan CSV & PDF
- ✅ Persistensi data ke PostgreSQL

---

## 📁 Struktur Project

```
Campus-Cycle/
├── main.py                  # Entry point (mode CLI)
├── gui.py                   # Entry point (mode GUI, root)
├── models/
│   ├── sampah.py            # Abstract class Sampah
│   ├── jenis_sampah.py      # SampahPlastik, Kertas, Logam
│   ├── item_setoran.py      # ItemSetoran (dataclass)
│   ├── penyetor.py          # Class Penyetor (Raffi)
│   ├── setoran.py           # Class Setoran (Raffi)
│   └── bank_sampah.py       # Class BankSampah (Raffi)
├── services/
│   ├── layanan_setoran.py   # Service layer transaksi
│   ├── redeem.py            # Sistem tukar poin
│   ├── analytics.py         # Kalkulator karbon CO₂
│   └── leaderboard.py       # Papan peringkat fakultas
├── database/
│   └── db_postgres.py       # Koneksi & persistensi PostgreSQL
├── ui/
│   ├── gui.py               # GUI Tkinter (Raffi)
│   ├── cli.py               # CLI menu konsol (Raffi)
│   └── exporter.py          # Ekspor CSV & PDF
├── utils/
│   └── format.py            # Format tampilan poin & waktu
└── tests/
    ├── test_bank_sampah.py  # Unit test umum
    └── test_raffi.py        # Unit test bagian Raffi (29 test)
```

---

## 🚀 Cara Menjalankan

### Kebutuhan
- Python 3.10 atau lebih baru
- Tkinter (sudah bawaan Python)
- PostgreSQL (opsional, untuk persistensi data)

### Instalasi dependensi opsional

```bash
# Untuk ekspor PDF
pip install fpdf

# Untuk koneksi PostgreSQL
pip install psycopg2-binary

# Untuk logo PNG (opsional)
pip install Pillow
```

### Jalankan GUI (Antarmuka Grafis)

```bash
python ui/gui.py
```

### Jalankan CLI (Antarmuka Konsol)

```bash
python main.py
```

### Jalankan Unit Test

```bash
# Test bagian Raffi (29 test)
python -m unittest tests.test_raffi -v

# Test umum
python -m unittest tests.test_bank_sampah -v

# Semua test
python -m unittest discover tests -v
```

---

## 🖥️ Tampilan GUI

GUI menggunakan tema **hijau kampus** dengan 4 tab operasional:

| Tab | Fungsi |
|-----|--------|
| **Daftar Penyetor** | Daftarkan mahasiswa baru (NIM, Nama, Fakultas) |
| **Catat Setoran** | Input berat sampah per kategori |
| **Penyetor & Poin** | Tabel seluruh penyetor dan saldo poin |
| **Riwayat Setoran** | Histori semua transaksi setoran |

---

## ⚙️ Konsep OOP yang Diterapkan

| Konsep | Implementasi |
|--------|-------------|
| **Encapsulation** | Atribut `__nim`, `__nama`, `__total_poin` pada `Penyetor`; `__items` pada `Setoran` |
| **Abstraction** | Abstract class `Sampah` dengan `@abstractmethod hitung_poin()` |
| **Inheritance** | `SampahPlastik`, `SampahKertas`, `SampahLogam` → inherit `Sampah` |
| **Polymorphism** | `hitung_poin()` berbeda-beda per jenis sampah |
| **Dataclass** | `ItemSetoran` menggunakan `@dataclass` |
| **Exception Handling** | `ValueError` di setiap validasi input |
| **Module/Package** | Struktur `models/`, `services/`, `ui/`, `utils/`, `tests/` |

---

## 📊 Konversi Poin

| Jenis Sampah | Poin per kg |
|-------------|-------------|
| Logam | 20 poin |
| Plastik | 10 poin |
| Kertas | 5 poin |

---

## 🤖 Penggunaan AI

Pengembangan proyek ini dibantu oleh **AI (Antigravity / Google DeepMind)** untuk:
- Pembuatan kerangka kode (scaffolding) `gui.py`, `cli.py`, `test_raffi.py`
- Debugging bug constructor `Setoran`
- Review struktur OOP dan saran penambahan `fakultas` pada `Penyetor`

Seluruh kode dipahami, diuji, dan dapat dijelaskan oleh anggota tim.

---

*Universitas Negeri Surabaya (UNESA) — Prodi S1 Kecerdasan Artifisial — 2026*
