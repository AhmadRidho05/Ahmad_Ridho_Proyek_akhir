# ============================================================
#  transaksi_model.py  —  MODEL transaksi
#  Setiap transaksi terikat pada user_id agar data antar-pengguna
#  TIDAK bercampur. View & Controller tidak menyentuh SQL langsung.
# ============================================================
import sqlite3
from config import DB_PATH


class TransaksiModel:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _konek(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        """Buat tabel transaksi jika belum ada + migrasi kolom user_id."""
        with self._konek() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS transaksi (
                    id         INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id    INTEGER NOT NULL,
                    tanggal    TEXT NOT NULL,
                    jenis      TEXT NOT NULL,
                    kategori   TEXT NOT NULL,
                    jumlah     REAL NOT NULL,
                    keterangan TEXT
                )
                """
            )
            # Migrasi: kalau database lama belum punya kolom user_id, tambahkan.
            kolom = [r[1] for r in conn.execute(
                "PRAGMA table_info(transaksi)").fetchall()]
            if "user_id" not in kolom:
                conn.execute(
                    "ALTER TABLE transaksi ADD COLUMN user_id INTEGER NOT NULL DEFAULT 0")

    # ---------- CRUD (selalu dibatasi user_id) ----------
    def tambah(self, user_id, tanggal, jenis, kategori, jumlah, keterangan):
        with self._konek() as conn:
            conn.execute(
                "INSERT INTO transaksi (user_id, tanggal, jenis, kategori, jumlah, keterangan) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (user_id, tanggal, jenis, kategori, jumlah, keterangan),
            )

    def ambil_semua(self, user_id):
        with self._konek() as conn:
            return conn.execute(
                "SELECT id, tanggal, jenis, kategori, jumlah, keterangan "
                "FROM transaksi WHERE user_id = ? "
                "ORDER BY date(tanggal) DESC, id DESC",
                (user_id,),
            ).fetchall()

    def hapus(self, id_, user_id):
        # user_id ikut difilter agar user tak bisa menghapus data milik orang lain
        with self._konek() as conn:
            conn.execute(
                "DELETE FROM transaksi WHERE id = ? AND user_id = ?", (id_, user_id))

    # ---------- Ringkasan / laporan ----------
    def total_per_jenis(self, user_id):
        """Kembalikan (total_pemasukan, total_pengeluaran) milik user ini."""
        with self._konek() as conn:
            masuk = conn.execute(
                "SELECT COALESCE(SUM(jumlah),0) FROM transaksi "
                "WHERE jenis='Pemasukan' AND user_id = ?", (user_id,)
            ).fetchone()[0]
            keluar = conn.execute(
                "SELECT COALESCE(SUM(jumlah),0) FROM transaksi "
                "WHERE jenis='Pengeluaran' AND user_id = ?", (user_id,)
            ).fetchone()[0]
        return masuk, keluar

    def pengeluaran_per_kategori(self, user_id):
        with self._konek() as conn:
            return conn.execute(
                "SELECT kategori, SUM(jumlah) FROM transaksi "
                "WHERE jenis='Pengeluaran' AND user_id = ? "
                "GROUP BY kategori ORDER BY SUM(jumlah) DESC",
                (user_id,),
            ).fetchall()
