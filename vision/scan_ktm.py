import cv2
import numpy as np

try:
    from pyzbar.pyzbar import decode as _zbar
except Exception:
    _zbar = None

from vision.kamera import buka_kamera


def baca_kode(frame):
    if _zbar:
        kode = _zbar(frame)
        if kode:
            k = kode[0].rect
            return kode[0].data.decode("utf-8").strip(), (k.left, k.top, k.width, k.height)
        return "", None
    isi, titik, _ = cv2.QRCodeDetector().detectAndDecode(frame)
    if not isi:
        try:
            hasil = cv2.barcode.BarcodeDetector().detectAndDecode(frame)
            isi = next((x for x in hasil[1] if x), "") if hasil[0] else ""
            titik = hasil[-1] if isi else None
        except Exception:
            isi, titik = "", None
    if isi and titik is not None:
        x, y, w, h = cv2.boundingRect(np.array(titik).reshape(-1, 2).astype(np.int32))
        return isi.strip(), (x, y, w, h)
    return isi.strip(), None


JUMLAH_KONFIRMASI = 3


def scan_ktm():
    kamera = buka_kamera()
    terakhir, hitung = "", 0
    try:
        while True:
            ok, frame = kamera.read()
            if not ok:
                raise ValueError("Gagal membaca kamera.")
            isi, kotak = baca_kode(frame)
            hitung = hitung + 1 if isi and isi == terakhir else 1
            terakhir = isi

            if kotak:
                x, y, w, h = kotak
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 0), 3)
            if isi and hitung >= JUMLAH_KONFIRMASI:
                return isi

            pesan = "Terbaca..." if isi else "Arahkan barcode KTM ke kamera"
            cv2.putText(frame, pesan, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, "ESC = batal", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            cv2.imshow("Scan KTM", frame)
            if cv2.waitKey(1) & 0xFF == 27:
                return None
    finally:
        kamera.release()
        cv2.destroyAllWindows()