from datetime import datetime
from models.item_setoran import ItemSetoran


class Setoran:
    def __init__(self, nomor, penyetor, waktu=None):
        self.nomor = nomor
        self.penyetor = penyetor
        self.__items = []
        self.waktu = waktu or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def items(self):
        return tuple(self.__items)

    def tambah_item(self, sampah):
        self.__items.append(ItemSetoran(sampah))

    def total_poin(self):
        return sum(item.poin() for item in self.__items)

    def total_berat(self):
        return sum(item.sampah.berat for item in self.__items)

    def __str__(self):
        return f"Setoran #{self.nomor} oleh {self.penyetor.nama} | Poin: {self.total_poin()}"
