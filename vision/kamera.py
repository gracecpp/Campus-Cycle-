import cv2

NOMOR_KAMERA = 1


def buka_kamera():
    kamera = cv2.VideoCapture(NOMOR_KAMERA)
    if not kamera.isOpened():
        raise ValueError("Kamera tidak bisa dibuka. Cek apakah dipakai aplikasi lain.")
    kamera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    kamera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    return kamera