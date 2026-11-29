# ♻️ Campus Cycle — Bank Sampah Kampus

A **Professional Python OOP project** for managing a campus waste bank system. Built with Python, PostgreSQL, and Tkinter GUI — supporting waste collection, point rewards, carbon tracking, and faculty leaderboards.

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

## ⚡ Key Features

| Feature | Detail |
|---|---|
| ♻️ Waste Types | Plastik (10 poin/kg), Kertas (5 poin/kg), Logam (20 poin/kg) |
| 🏆 Leaderboard | Peringkat poin per fakultas secara real-time |
| 🌱 Carbon Tracker | Kalkulasi CO₂ yang berhasil dicegah + setara pohon |
| 💾 Database | PostgreSQL untuk menyimpan data penyetor & setoran |
| 🖥️ GUI | Antarmuka Tkinter yang interaktif |
| 📄 Export | Ekspor laporan ke PDF menggunakan FPDF |

---

## 📌 Project Overview

**Campus Cycle** adalah sistem manajemen bank sampah berbasis kampus yang dirancang dengan prinsip **Object-Oriented Programming (OOP)** menggunakan Python. Mahasiswa dapat menyetorkan sampah (plastik, kertas, logam) dan mendapatkan poin reward yang dapat diredeem.

Proyek ini bertujuan untuk:
- Mendorong budaya daur ulang di lingkungan kampus
- Memberikan insentif berbasis poin kepada mahasiswa
- Menampilkan kontribusi lingkungan secara nyata (pengurangan CO₂)
- Memvisualisasikan kompetisi antar-fakultas lewat leaderboard

---

## 🌍 Real-World Impact

Sistem ini dapat mendukung:
- 🏫 **Kampus ramah lingkungan** melalui pengelolaan sampah terstruktur
- 📊 **Transparansi data** setoran dan poin mahasiswa
- 🌿 **Kesadaran lingkungan** lewat kalkulasi CO₂ yang dicegah
- 🏆 **Gamifikasi daur ulang** lewat sistem poin dan leaderboard antarfakultas

---

## 📂 Project Structure

```
Campus-Cycle/
│
├── assets/
│   ├── bank_sampah.jpg          ← Foto bank sampah kampus
│   ├── tempat_sampah_kampus.jpg ← Foto tempat sampah kampus
│   └── logo_unesa.png           ← Logo universitas
│
├── database/
│   ├── __init__.py
│   └── db_postgres.py           ← Koneksi & operasi PostgreSQL
│
├── models/
│   ├── __init__.py
│   ├── bank_sampah.py           ← Kelas utama BankSampah
│   ├── item_setoran.py          ← Item dalam satu setoran
│   ├── jenis_sampah.py          ← Plastik, Kertas, Logam + Kalkulator CO₂
│   ├── penyetor.py              ← Data mahasiswa penyetor
│   ├── sampah.py                ← Base class Sampah
│   └── setoran.py               ← Transaksi setoran
│
├── services/
│   ├── __init__.py
│   ├── analytics.py             ← Analitik data setoran
│   ├── layanan_setoran.py       ← Logika bisnis setoran
│   ├── leaderboard.py           ← Peringkat per fakultas
│   └── redeem.py                ← Penukaran poin
│
├── ui/
│   ├── __init__.py
│   ├── cli.py                   ← Menu CLI interaktif
│   ├── exporter.py              ← Ekspor laporan PDF
│   └── gui.py                   ← GUI Tkinter (alternatif)
│
├── tests/
│   ├── __init__.py
│   ├── test_bank_sampah.py      ← Unit test bank sampah
│   └── test_raffi.py            ← Unit test tambahan
│
├── gui.py                       ← Entry point GUI utama
├── main.py                      ← Entry point CLI
├── test_koneksi.py              ← Tes koneksi database
├── requirements.txt             ← Dependensi Python
└── README.md                    ← Dokumentasi proyek (kamu di sini!)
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

## ⚙️ Setup & Installation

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

> Default koneksi: `host=127.0.0.1`, `user=postgres`, `password=081207`, `port=5432`

---

## 🚀 How to Run

### Option A — GUI (Tkinter)

```bash
python gui.py
```

### Option B — CLI Interaktif

```bash
python main.py
```

### Option C — Tes Koneksi Database

```bash
python test_koneksi.py
```

### Option D — Unit Testing

```bash
python -m pytest tests/
```

---

## 🛠️ Technologies Used

| Tool | Kegunaan |
|---|---|
| Python 3 | Bahasa pemrograman utama |
| Tkinter | GUI antarmuka grafis |
| PostgreSQL | Database penyimpanan data |
| psycopg2 | Koneksi Python ke PostgreSQL |
| FPDF | Ekspor laporan ke PDF |
| Pillow | Pemrosesan gambar di GUI |
| unittest | Unit testing |

---

## 📄 License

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
