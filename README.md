# ♻️ Campus Cycle — Bank Sampah Kampus

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

Sistem manajemen **Bank Sampah Kampus** berbasis Python OOP. Mahasiswa menyetorkan sampah, mendapat poin, dan bisa melihat leaderboard antar-fakultas. Dilengkapi GUI Tkinter, database PostgreSQL, kalkulasi CO₂, dan ekspor laporan PDF.

---

## 🖼️ Preview

<p align="center">
  <img src="assets/bank_sampah.jpg" alt="Bank Sampah" width="45%"/>
  &nbsp;&nbsp;
  <img src="assets/tempat_sampah_kampus.jpg" alt="Tempat Sampah Kampus" width="45%"/>
</p>

<p align="center">
  <img src="assets/logo_unesa.png" alt="Logo UNESA" width="180px"/>
</p>

---

## ⚡ Fitur Utama

| Fitur | Detail |
|---|---|
| ♻️ Jenis Sampah | Plastik (10 poin/kg), Kertas (5 poin/kg), Logam (20 poin/kg) |
| 🏆 Leaderboard | Peringkat poin per fakultas secara real-time |
| 🌱 Carbon Tracker | Kalkulasi CO₂ yang berhasil dicegah + setara pohon |
| 💾 Database | PostgreSQL untuk menyimpan data penyetor & setoran |
| 🖥️ GUI | Antarmuka Tkinter bertema green campus |
| 📄 Export | Ekspor laporan ke PDF menggunakan FPDF |

---

## 📌 Deskripsi Proyek

**Campus Cycle** adalah sistem manajemen bank sampah berbasis kampus yang dirancang dengan prinsip **Object-Oriented Programming (OOP)** menggunakan Python. Mahasiswa dapat menyetorkan sampah (plastik, kertas, logam) dan mendapatkan poin reward.

Proyek ini bertujuan untuk:
- Mendorong budaya daur ulang di lingkungan kampus
- Memberikan insentif berbasis poin kepada mahasiswa
- Menampilkan kontribusi lingkungan secara nyata (pengurangan CO₂)
- Memvisualisasikan kompetisi antar-fakultas lewat leaderboard

> **Mata Kuliah:** Pemrograman Berorientasi Objek
> **Institusi:** Universitas Negeri Surabaya (UNESA)

---

## 📂 Struktur Proyek

```
Campus-Cycle/
│
├── assets/
│   ├── bank_sampah.jpg          <- Foto bank sampah kampus
│   ├── tempat_sampah_kampus.jpg <- Foto tempat sampah kampus
│   └── logo_unesa.png           <- Logo universitas
│
├── database/
│   ├── __init__.py
│   └── db_postgres.py           <- Koneksi & operasi PostgreSQL
│
├── models/
│   ├── __init__.py
│   ├── bank_sampah.py           <- Kelas utama BankSampah
│   ├── item_setoran.py          <- Item dalam satu setoran
│   ├── jenis_sampah.py          <- Plastik, Kertas, Logam + Kalkulator CO2
│   ├── penyetor.py              <- Data mahasiswa penyetor
│   ├── sampah.py                <- Base class Sampah
│   └── setoran.py               <- Transaksi setoran
│
├── services/
│   ├── __init__.py
│   ├── analytics.py             <- Analitik data setoran
│   ├── layanan_setoran.py       <- Logika bisnis setoran
│   ├── leaderboard.py           <- Peringkat per fakultas
│   └── redeem.py                <- Penukaran poin
│
├── ui/
│   ├── __init__.py
│   ├── cli.py                   <- Menu CLI interaktif
│   └── exporter.py              <- Ekspor laporan PDF
│
├── tests/
│   ├── __init__.py
│   ├── test_bank_sampah.py      <- Unit test bank sampah
│   └── test_raffi.py            <- Unit test tambahan
│
├── utils/
│   ├── __init__.py
│   ├── data_unesa.py            <- Daftar fakultas dan 110 prodi UNESA
│   └── format.py                <- Helper format poin & output
│
├── gui.py                       <- Entry point GUI utama
├── main.py                      <- Entry point CLI
├── requirements.txt             <- Dependensi Python
├── .gitignore                   <- File yang dikecualikan dari git
└── README.md                    <- Dokumentasi proyek (kamu di sini!)
```

---

## 🧩 Class Diagram

```mermaid
classDiagram
    class Sampah {
        <<abstract>>
        +jenis: str
        +berat: float
        +hitung_poin()*
    }

    class SampahPlastik {
        +POIN_PER_KG = 10
        +hitung_poin()
    }

    class SampahKertas {
        +POIN_PER_KG = 5
        +hitung_poin()
    }

    class SampahLogam {
        +POIN_PER_KG = 20
        +hitung_poin()
    }

    class Penyetor {
        +nim: str
        +nama: str
        +fakultas: str
        +total_poin: float
        +tambah_poin(poin)
    }

    class ItemSetoran {
        +sampah: Sampah
        +subtotal()
    }

    class Setoran {
        +nomor: int
        +penyetor: Penyetor
        +waktu: datetime
        +items: list
        +total_berat()
        +total_poin()
    }

    class BankSampah {
        +nama: str
        -__penyetor: list
        -__setoran: list
        +tambah_penyetor(penyetor)
        +simpan_setoran(setoran)
        +cari_penyetor(nim)
        +nomor_berikutnya()
    }

    class LayananSetoran {
        +bank: BankSampah
        +catat_setoran(nim, sampah)
    }

    class LeaderboardFakultas {
        +daftar_peringkat: list
        +hitung_peringkat(daftar_penyetor)
        +tampilkan_peringkat()
    }

    class KalkulatorKarbon {
        +faktor_co2: dict
        +hitung_co2(jenis, berat)
        +hitung_total_co2(items)
        +setara_pohon(total_co2)
    }

    class DatabasePostgres {
        +koneksi
        +simpan_penyetor(penyetor)
        +simpan_setoran(setoran)
        +ambil_semua_penyetor()
        +tutup_koneksi()
    }

    Sampah <|-- SampahPlastik
    Sampah <|-- SampahKertas
    Sampah <|-- SampahLogam

    ItemSetoran o-- Sampah
    Setoran "1" *-- "1..*" ItemSetoran
    Setoran o-- Penyetor

    BankSampah "1" o-- "*" Penyetor
    BankSampah "1" o-- "*" Setoran

    LayananSetoran --> BankSampah
    LayananSetoran --> Setoran

    LeaderboardFakultas --> Penyetor
    KalkulatorKarbon --> ItemSetoran

    DatabasePostgres --> Penyetor
    DatabasePostgres --> Setoran
```

---

## 🌱 Carbon Tracker — Faktor CO₂

| Jenis Sampah | Faktor CO₂ (kg CO₂/kg) |
|---|---|
| Logam | 4.0 |
| Plastik | 1.5 |
| Kertas | 0.9 |
| Organik | 0.5 |
| Kaca | 0.3 |

> 1 pohon menyerap rata-rata **21 kg CO₂/tahun** — digunakan sebagai dasar konversi.

---

## ⚙️ Setup & Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/gracecpp/Campus-Cycle-.git
cd Campus-Cycle-
```

### 2. Buat Virtual Environment (Disarankan)

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Database PostgreSQL

Pastikan PostgreSQL sudah berjalan, lalu buat database dan tabel:

```sql
CREATE DATABASE campuscycle;

\c campuscycle

CREATE TABLE penyetor (
    nim VARCHAR(20) PRIMARY KEY,
    nama VARCHAR(100),
    fakultas VARCHAR(100),
    total_point FLOAT DEFAULT 0
);

CREATE TABLE setoran (
    id SERIAL PRIMARY KEY,
    nim VARCHAR(20),
    waktu TIMESTAMP,
    detail_sampah TEXT,
    total_berat FLOAT,
    total_point FLOAT
);
```

> Sesuaikan `host`, `user`, `password`, dan `port` di `database/db_postgres.py` dengan konfigurasi PostgreSQL lokal kamu.

---

## 🚀 Cara Menjalankan

### GUI (Tkinter)

```bash
python gui.py
```

### CLI Interaktif

```bash
python main.py
```

### Unit Testing

```bash
python -m unittest discover tests/
```

---

## 🛠️ Teknologi yang Digunakan

| Tool | Kegunaan |
|---|---|
| Python 3 | Bahasa pemrograman utama |
| Tkinter | GUI antarmuka grafis |
| PostgreSQL | Database penyimpanan data |
| psycopg2-binary | Koneksi Python ke PostgreSQL |
| fpdf | Ekspor laporan ke PDF |
| Pillow | Pemrosesan gambar di GUI |
| unittest | Unit testing |

---

## 📄 Lisensi

This project is licensed under the **MIT License** — feel free to use, modify, and share.

---

## 👥 Tim Pengembang

| Nama | NIM | GitHub |
|---|---|---|
| Maria Bryghita Sora Gracya | 25032014044 | [@gracecpp](https://github.com/gracecpp) |
| Dimas Prabowo Adi Negoro | 25032014068 | [@dimasprabowoadi](https://github.com/dimasprabowoadi) |
| Raffi Khairan Hidayat | 25032014040 | [@rapfii](https://github.com/rapfii) |

---

> ⭐ Jika proyek ini bermanfaat, jangan lupa kasih bintang!
