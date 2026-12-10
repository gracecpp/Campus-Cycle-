import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BG = "#fbf7ee"
PUTIH = "#ffffff"
GELAP = "#1f2f5c"
ABU = "#6b7280"
SIDE = "#1f2f5c"

KARTU = "#ffffff"
GARIS = "#eadfc4"
EMAS = "#f2b33d"

UTAMA = "#35549b"
HOVER = "#2a447f"

UNGU = ("#16234a", "#3b5ba9")
HIJAU = ("#2f6b3a", "#7cb342")
BIRU = ("#1f3a78", "#4a78c9")
ORANYE = ("#b7791f", "#f2b33d")
PINK = ("#3f4a63", "#8793ad")


def huruf(ukuran, tebal=False):
    if tebal:
        daftar_font = ("segoeuib.ttf", "DejaVuSans-Bold.ttf")
    else:
        daftar_font = ("segoeui.ttf", "DejaVuSans.ttf")

    for nama_font in daftar_font:
        try:
            return ImageFont.truetype(nama_font, ukuran)
        except OSError:
            continue

    return ImageFont.load_default()


def gradien(induk, lebar, tinggi, pasangan_warna, baris_teks=(), radius=24):
    skala = 2
    lebar_hd = lebar * skala
    tinggi_hd = tinggi * skala

    warna_kiri, warna_kanan = pasangan_warna
    kanvas_kiri = Image.new("RGB", (lebar_hd, tinggi_hd), warna_kiri)
    kanvas_kanan = Image.new("RGB", (lebar_hd, tinggi_hd), warna_kanan)
    pola_gradien = Image.linear_gradient("L").rotate(90).resize((lebar_hd, tinggi_hd))

    gambar = Image.composite(kanvas_kanan, kanvas_kiri, pola_gradien).convert("RGBA")

    lapisan_cahaya = Image.new("RGBA", gambar.size, (255, 255, 255, 0))
    kuas_cahaya = ImageDraw.Draw(lapisan_cahaya)
    jari_jari = min(lebar, tinggi) * skala

    kuas_cahaya.ellipse(
        (lebar_hd - jari_jari, -jari_jari // 2, lebar_hd + jari_jari // 3, jari_jari * 3 // 4),
        fill=(255, 255, 255, 80),
    )
    kuas_cahaya.ellipse(
        (-jari_jari // 3, tinggi_hd - jari_jari // 2, jari_jari // 2, tinggi_hd + jari_jari // 3),
        fill=(255, 255, 255, 55),
    )

    cahaya_halus = lapisan_cahaya.filter(ImageFilter.GaussianBlur(jari_jari // 8))
    gambar.alpha_composite(cahaya_halus)

    kuas_teks = ImageDraw.Draw(gambar)
    for x, y, isi_teks, ukuran_font, apakah_tebal in baris_teks:
        font_teks = huruf(ukuran_font * skala, apakah_tebal)
        kuas_teks.text((x * skala, y * skala), isi_teks, font=font_teks, fill="white")

    cetakan_sudut = Image.new("L", gambar.size, 0)
    ImageDraw.Draw(cetakan_sudut).rounded_rectangle((0, 0, lebar_hd, tinggi_hd), radius * skala, fill=255)
    gambar.putalpha(cetakan_sudut)

    gambar_ctk = ctk.CTkImage(gambar, size=(lebar, tinggi))
    return ctk.CTkLabel(induk, text="", image=gambar_ctk)


def teks(induk, isi, ukuran=13, warna=GELAP, tebal=False, **opsi_tambahan):
    gaya_tebal = "bold" if tebal else "normal"
    font_label = ctk.CTkFont("Segoe UI", ukuran, gaya_tebal)
    return ctk.CTkLabel(induk, text=isi, font=font_label, text_color=warna, **opsi_tambahan)


def tombol(induk, isi, aksi, warna=UTAMA, **opsi_tambahan):
    font_tombol = ctk.CTkFont("Segoe UI", 14, "bold")
    return ctk.CTkButton(
        induk,
        text=isi,
        command=aksi,
        fg_color=warna,
        hover_color=HOVER,
        text_color=PUTIH,
        corner_radius=14,
        height=44,
        font=font_tombol,
        **opsi_tambahan,
    )


def kartu(induk):
    return ctk.CTkFrame(
        induk,
        fg_color=KARTU,
        corner_radius=22,
        border_width=1,
        border_color=GARIS,
    )


def baris(induk, judul, keterangan_bawah, teks_kanan):
    wadah_kartu = kartu(induk)
    wadah_kartu.pack(fill="x", pady=5)

    label_kanan = teks(wadah_kartu, teks_kanan, ukuran=17, warna="#b7791f", tebal=True)
    label_kanan.pack(side="right", padx=20)

    label_judul = teks(wadah_kartu, judul, ukuran=14, tebal=True)
    label_judul.pack(anchor="w", padx=18, pady=(12, 0))

    label_bawah = teks(wadah_kartu, keterangan_bawah, ukuran=12, warna=ABU)
    label_bawah.pack(anchor="w", padx=18, pady=(0, 12))

    return wadah_kartu