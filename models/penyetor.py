class Penyetor:
    def __init__(self, nim, nama, fakultas="Umum", total_poin=0):
        self.__nim = nim
        self.__nama = nama
        self.fakultas = fakultas
        self.__total_poin = int(total_poin)

    @property
    def nim(self):
        return self.__nim

    @property
    def nama(self):
        return self.__nama

    @property
    def total_poin(self):
        return self.__total_poin

    @total_poin.setter
    def total_poin(self, nilai):
        if nilai < 0:
            raise ValueError("Total poin tidak boleh negatif.")
        self.__total_poin = nilai

    def tambah_poin(self, poin):
        if poin < 0:
            raise ValueError("Poin tidak boleh negatif.")
        self.__total_poin += poin

    def __str__(self):
        return f"{self.__nim} - {self.__nama} | Fakultas: {self.fakultas} | Poin: {self.__total_poin}"
