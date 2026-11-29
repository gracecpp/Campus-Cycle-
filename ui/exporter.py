import csv
import os
from utils.format import waktu_sekarang, waktu_untuk_nama_file


class ExporterLaporan:

    @staticmethod
    def ekspor_csv(daftar_setoran, filename="laporan_riwayat.csv"):
        with open(filename, mode="w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(["No", "Waktu", "NIM", "Nama", "Isi Setoran", "Total Berat (Kg)", "Poin"])

            for s in daftar_setoran:
                isi = ", ".join(f"{item.sampah.jenis} ({item.sampah.berat}kg)" for item in s.items)
                writer.writerow([
                    s.nomor,
                    s.waktu,
                    s.penyetor.nim,
                    s.penyetor.nama,
                    isi,
                    s.total_berat(),
                    s.total_poin(),
                ])

        return os.path.abspath(filename)

    @staticmethod
    def ekspor_audit_pdf(daftar_penyetor, daftar_setoran, nama_file=None):
        waktu_cetak = waktu_sekarang()
        if nama_file is None:
            nama_file = f"laporan_audit_{waktu_untuk_nama_file()}.pdf"

        total_poin = sum(s.total_poin() for s in daftar_setoran)
        total_berat = round(sum(s.total_berat() for s in daftar_setoran), 2)

        baris_laporan = [
            "LAPORAN AUDIT BANK SAMPAH KAMPUS",
            f"Dicetak pada: {waktu_cetak}",
            f"Total Penyetor: {len(daftar_penyetor)} mahasiswa",
            f"Total Setoran: {len(daftar_setoran)} kali",
            f"Total Berat Sampah: {total_berat} kg",
            f"Total Poin: {total_poin}",
            "--------------------------------------------------",
            "Daftar Riwayat Setoran:",
        ]

        for s in daftar_setoran:
            baris_laporan.append(
                f"{s.nomor}. {s.waktu} - {s.penyetor.nim} - {s.penyetor.nama} - "
                f"Total Berat: {s.total_berat()}kg --> poin: {s.total_poin()}"
            )

        try:
            from fpdf import FPDF

            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)

            for baris in baris_laporan:
                pdf.cell(200, 10, txt=baris, ln=True)

            pdf.output(nama_file)
            return os.path.abspath(nama_file)

        except ImportError:
            file_cadangan = nama_file.replace(".pdf", ".txt")
            with open(file_cadangan, mode="w", encoding="utf-8") as f:
                for baris in baris_laporan:
                    f.write(baris + "\n")
            return os.path.abspath(file_cadangan)
