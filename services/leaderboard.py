def ambil_total_poin(data):
    return data["total_poin"]


class LeaderboardFakultas:
    def __init__(self):
        self.daftar_peringkat = []

    def hitung_peringkat(self, daftar_penyetor):
        rekap = {}
        for penyetor in daftar_penyetor:
            if hasattr(penyetor, "fakultas"):
                fakultas = penyetor.fakultas
            else:
                fakultas = "Umum"

            if fakultas not in rekap:
                rekap[fakultas] = 0
            rekap[fakultas] += penyetor.total_poin

        hasil = []
        for fakultas, total_poin in rekap.items():
            hasil.append({
                "fakultas": fakultas,
                "total_poin": total_poin,
            })

        hasil.sort(key=ambil_total_poin, reverse=True)
        self.daftar_peringkat = hasil
        return self.daftar_peringkat

    def tampilkan_peringkat(self):
        nomor = 1
        for data in self.daftar_peringkat:
            print(f"{nomor}. {data['fakultas']} - {data['total_poin']} poin")
            nomor += 1

    def __len__(self):
        return len(self.daftar_peringkat)

    def __getitem__(self, index):
        return self.daftar_peringkat[index]


if __name__ == "__main__":
    class PenyetorDummy:
        def __init__(self, nama, fakultas, total_poin):
            self.nama = nama
            self.fakultas = fakultas
            self.total_poin = total_poin

    daftar_penyetor = [
        PenyetorDummy("Dimas", "FMIPA", 150),
        PenyetorDummy("Raffi", "FT", 220),
        PenyetorDummy("Budi", "FMIPA", 180),
        PenyetorDummy("Siti", "FEB", 120),
    ]

    papan = LeaderboardFakultas()
    papan.hitung_peringkat(daftar_penyetor)

    print("Leaderboard Antarfakultas")
    papan.tampilkan_peringkat()
    print(f"\nTotal fakultas: {len(papan)}")
    print(f"Juara 1: {papan[0]['fakultas']} ({papan[0]['total_poin']} poin)")
