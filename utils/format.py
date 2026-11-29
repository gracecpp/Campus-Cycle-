from datetime import datetime


def waktu_sekarang():
    return datetime.now().strftime("%d-%m-%Y %H:%M")


def waktu_untuk_nama_file():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def format_poin(poin):
    return f"{poin:,} poin".replace(",", ".")
