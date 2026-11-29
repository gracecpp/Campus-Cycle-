from dataclasses import dataclass
from .sampah import Sampah


@dataclass
class ItemSetoran:
    sampah: Sampah

    def poin(self):
        return self.sampah.hitung_poin()

    def __str__(self):
        return f"{self.sampah.jenis}: {self.sampah.berat} kg ({self.poin()} poin)"
