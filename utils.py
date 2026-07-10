# ============================================================
#  utils.py  —  Fungsi bantu umum
# ============================================================


def format_rupiah(angka):
    """Ubah angka menjadi format 'Rp 1.500.000'."""
    return "Rp " + f"{angka:,.0f}".replace(",", ".")
