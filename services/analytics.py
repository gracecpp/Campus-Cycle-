class KalkulatorKarbon:
    faktor_co2 = {
        "plastik": 1.5,
        "kertas": 0.9,
        "logam": 4.0,
        "kaca": 0.3,
        "organik": 0.5,
    }

    @classmethod
    def hitung_co2(cls, nama_jenis, berat_kg):
        if berat_kg < 0:
            raise ValueError("Berat sampah tidak boleh negatif.")

        kunci = str(nama_jenis).lower()
        faktor = cls.faktor_co2.get(kunci, 0.5)
        hasil = berat_kg * faktor
        return round(hasil, 2)

    @classmethod
    def hitung_total_co2(cls, daftar_item):
        total_berat = 0.0
        total_co2 = 0.0

        for item in daftar_item:
            nama_jenis = item.sampah.jenis
            berat = item.sampah.berat

            total_berat += berat
            total_co2 += cls.hitung_co2(nama_jenis, berat)

        return {
            "total_berat": round(total_berat, 2),
            "total_co2": round(total_co2, 2),
        }

    @staticmethod
    def setara_pohon(total_co2):
        if total_co2 < 0:
            raise ValueError("Total CO2 tidak boleh negatif.")
        return round(total_co2 / 21, 2)


if __name__ == "__main__":

    class SampahDummy:
        def __init__(self, jenis, berat):
            self.jenis = jenis
            self.berat = berat

    class ItemDummy:
        def __init__(self, sampah):
            self.sampah = sampah

    daftar_item = [
        ItemDummy(SampahDummy("Plastik", 2.0)),
        ItemDummy(SampahDummy("Kertas", 3.5)),
        ItemDummy(SampahDummy("Logam", 1.0)),
    ]

    try:
        hasil = KalkulatorKarbon.hitung_total_co2(daftar_item)
        pohon = KalkulatorKarbon.setara_pohon(hasil["total_co2"])

        print("Hasil Kalkulator Karbon")
        print(f"Total berat sampah : {hasil['total_berat']} kg")
        print(f"Total CO2 dicegah  : {hasil['total_co2']} kg CO2")
        print(f"Setara serapan     : {pohon} pohon/tahun")
    except ValueError as error:
        print("Terjadi kesalahan:", error)
