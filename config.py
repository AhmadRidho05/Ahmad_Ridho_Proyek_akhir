# ============================================================
#  config.py  —  Konfigurasi & konstanta aplikasi
# ============================================================
import os
import sys

# Path database.
# PENTING: saat aplikasi di-build jadi .exe (PyInstaller --onefile),
# file dijalankan dari folder sementara yang KEHAPUS tiap ditutup.
# Kalau database disimpan di situ, data keuangan akan hilang.
# Solusi: simpan database di sebelah file .exe (folder yang permanen).
if getattr(sys, "frozen", False):
    # Sedang berjalan sebagai .exe -> pakai lokasi file .exe
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # Sedang berjalan sebagai script .py biasa
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(BASE_DIR, "keuangan.db")

# Pilihan kategori untuk masing-masing jenis transaksi
KATEGORI = {
    "Pemasukan": ["Gaji", "Uang Saku", "Bonus", "Hadiah", "Lainnya"],
    "Pengeluaran": ["Makan", "Transport", "Belanja", "Hiburan",
                    "Kesehatan", "Pendidikan", "Tagihan", "Lainnya"],
}

# Jenis catatan hutang-piutang
#   Hutang  = uang yang HARUS kita bayar ke orang lain
#   Piutang = uang yang AKAN kita terima dari orang lain
HUTANG_JENIS = ["Hutang", "Piutang"]

# Palet warna (dipakai bersama oleh view)
WARNA = {
    "bg_gelap":  "#0f172a",
    "bg_kartu":  "#1e293b",
    "bg_terang": "#f1f5f9",
    "biru":      "#2563eb",
    "biru_muda": "#38bdf8",
    "hijau":     "#16a34a",
    "merah":     "#dc2626",
    "ungu":      "#7c3aed",
    "abu":       "#64748b",
}
