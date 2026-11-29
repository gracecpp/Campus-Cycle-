from dataclasses import dataclass


@dataclass
class Reward:
    kode: str
    nama: str
    poin: int
    stok: int

    def kurangi_stok(self, jumlah=1):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari nol.")
        if jumlah > self.stok:
            raise ValueError("Stok reward tidak mencukupi.")
        self.stok -= jumlah

    def __str__(self):
        return f"{self.kode} - {self.nama} | {self.poin} poin | Stok: {self.stok}"


class LayananRedeem:
    def __init__(self):
        self.daftar_reward = {}
        self.riwayat = []

        self.tambah_reward(Reward("RW001", "Voucher Kantin Rp10.000", 100, 20))
        self.tambah_reward(Reward("RW002", "Totebag Kampus", 200, 15))
        self.tambah_reward(Reward("RW003", "Tumbler Campus Cycle", 350, 10))

    def tambah_reward(self, reward):
        if reward.kode in self.daftar_reward:
            raise ValueError("Kode reward sudah digunakan.")
        self.daftar_reward[reward.kode] = reward

    def cari_reward(self, kode):
        return self.daftar_reward.get(kode)

    def tampilkan_katalog(self):
        return list(self.daftar_reward.values())

    def tukar_poin(self, penyetor, kode_reward):
        reward = self.cari_reward(kode_reward)
        if reward is None:
            raise ValueError("Kode reward tidak ditemukan.")
        if penyetor.total_poin < reward.poin:
            raise ValueError("Poin tidak mencukupi.")

        reward.kurangi_stok(1)
        penyetor.total_poin -= reward.poin

        catatan = f"{penyetor.nama} menukar {reward.nama} (-{reward.poin} poin)"
        self.riwayat.append(catatan)
        return catatan


if __name__ == "__main__":
    class PenyetorDummy:
        def __init__(self, nama, total_poin):
            self.nama = nama
            self.total_poin = total_poin

    layanan = LayananRedeem()
    mhs = PenyetorDummy("Dimas", 250)

    print("Katalog Reward")
    for item in layanan.tampilkan_katalog():
        print(item)

    try:
        hasil = layanan.tukar_poin(mhs, "RW001")
        print("\nBerhasil:", hasil)
        print("Sisa poin:", mhs.total_poin)
    except ValueError as error:
        print("\nGagal:", error)
