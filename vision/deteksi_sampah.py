import glob
import os
from collections import Counter, deque
import cv2
import numpy as np

from vision.kamera import buka_kamera

DAFTAR_KELAS = ("Plastik", "Logam", "Kertas")
FOLDER_DATASET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dataset")
FORMAT_GAMBAR = ("*.jpg", "*.jpeg", "*.png")

def potong_tengah(gambar):
    tinggi, lebar = gambar.shape[:2]
    return gambar[tinggi // 5: tinggi * 4 // 5, lebar // 5 : lebar * 4 // 5]

def ekstrak_warna(gambar):
    area_tengah = potong_tengah(gambar)
    hsv = cv2.cvtColor(area_tengah, cv2.COLOR_BGR2HSV)
    hist = cv2.calcHist([hsv], [0, 1, 2], None, [8, 4, 4], [0, 180, 0, 256, 0, 256])
    return cv2.normalize(hist, None, 1, 0, cv2.NORM_L1).flatten()

def muat_dataset():
    data_latih = []
    kelas_terbaca = set()

    for kelas in DAFTAR_KELAS:
        for eksistensi in FORMAT_GAMBAR:
            lokasi_foto = os.path.join(FOLDER_DATASET, kelas, eksistensi)
            for path in glob.glob(lokasi_foto):
                gambar = cv2.imread(path)
                if gambar is not None:
                    data_latih.append((ekstrak_warna(gambar), kelas))
                    kelas_terbaca.add(kelas)

    if kelas_terbaca != set(DAFTAR_KELAS):
        raise ValueError("Silakan tambahkan foto")