from models.penyetor import Penyetor
from models.jenis_sampah import SampahPlastik, SampahLogam
from models.item_setoran import ItemSetoran
from models.setoran import Setoran
from database.db_postgres import DatabasePostgres

db = DatabasePostgres()

mhs = Penyetor("24051204001", "Budi Santoso")
db.simpan_penyetor(mhs)

setoran = Setoran(1, mhs)
setoran.tambah_item(SampahPlastik(2.0))
setoran.tambah_item(SampahLogam(1.0))
mhs.tambah_poin(setoran.total_poin())
db.simpan_setoran(setoran)

print("Berhasil! Cek data di pgAdmin sekarang.")
db.tutup_koneksi()
