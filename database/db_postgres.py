import psycopg2
from models.penyetor import Penyetor
from models.setoran import Setoran


class DatabasePostgres:
    def __init__(self):
        self.koneksi = psycopg2.connect(
            host="127.0.0.1",
            database="campuscycle",
            user="postgres",
            password="081207",
            port="5432",
            client_encoding="utf8",
        )
        self.cursor = self.koneksi.cursor()

    def simpan_penyetor(self, penyetor):
        fakultas = getattr(penyetor, "fakultas", "-")
        sql = """
            INSERT INTO penyetor (nim, nama, fakultas, total_point)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (nim) DO UPDATE
            SET nama = EXCLUDED.nama,
                fakultas = EXCLUDED.fakultas,
                total_point = EXCLUDED.total_point;
        """
        self.cursor.execute(
            sql,
            (penyetor.nim, penyetor.nama, fakultas, penyetor.total_poin),
        )
        self.koneksi.commit()

    def ambil_semua_penyetor(self):
        self.cursor.execute("SELECT nim, nama, fakultas, total_point FROM penyetor;")
        hasil = []
        for nim, nama, fakultas, total_point in self.cursor.fetchall():
            hasil.append(Penyetor(nim, nama, fakultas or "Umum", total_poin=total_point))
        return hasil

    def simpan_setoran(self, setoran):
        detail = ", ".join(f"{item.sampah.jenis} ({item.sampah.berat}kg)" for item in setoran.items)
        sql = """
            INSERT INTO setoran (nim, waktu, detail_sampah, total_berat, total_point)
            VALUES (%s, %s, %s, %s, %s);
        """
        self.cursor.execute(
            sql,
            (
                setoran.penyetor.nim,
                setoran.waktu,
                detail,
                setoran.total_berat(),
                setoran.total_poin(),
            ),
        )
        self.simpan_penyetor(setoran.penyetor)

    def tutup_koneksi(self):
        self.cursor.close()
        self.koneksi.close()
