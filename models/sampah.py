from abc import ABC, abstractmethod


class Sampah(ABC):

    def __init__(self, jenis, berat):
        if berat <= 0:
            raise ValueError("Berat sampah harus lebih dari nol.")
        self._jenis = jenis
        self._berat = float(berat)

    @property
    def jenis(self):
        return self._jenis

    @property
    def berat(self):
        return self._berat

    @abstractmethod
    def hitung_poin(self):
        pass

    def __str__(self):
        return f"{self.jenis} ({self.berat} kg) - {self.hitung_poin()} poin"
