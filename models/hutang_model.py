# ============================================================
#  hutang_model.py  —  MODEL hutang & piutang
#  Mengelola tabel `hutang`. Seperti transaksi, setiap catatan
#  terikat user_id agar data antar-pengguna tidak bercampur.
# ============================================================
import sqlite3
from config import DB_PATH


class HutangModel:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _konek(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        """Buat tabel hutang jika belum ada."""
        with self._konek() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS hutang (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id     INTEGER NOT NULL,
                    jenis       TEXT NOT NULL,      -- 'Hutang' / 'Piutang'
                    nama        TEXT NOT NULL,      -- nama pihak terkait
                    jumlah      REAL NOT NULL,
                    tanggal     TEXT NOT NULL,      -- tanggal pencatatan
                    jatuh_tempo TEXT,               -- boleh kosong
                    keterangan  TEXT,
                    status      TEXT NOT NULL DEFAULT 'Belum Lunas'
                )
                """
            )

    # ---------- CRUD (selalu dibatasi user_id) ----------
    def tambah(self, user_id, jenis, nama, jumlah, tanggal, jatuh_tempo, keterangan):
        with self._konek() as conn:
            conn.execute(
                "INSERT INTO hutang (user_id, jenis, nama, jumlah, tanggal, "
                "jatuh_tempo, keterangan, status) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, 'Belum Lunas')",
                (user_id, jenis, nama, jumlah, tanggal, jatuh_tempo, keterangan),
            )

    def ambil_semua(self, user_id):
        with self._konek() as conn:
            return conn.execute(
                "SELECT id, tanggal, jenis, nama, jumlah, jatuh_tempo, status, keterangan "
                "FROM hutang WHERE user_id = ? "
                "ORDER BY (status='Lunas'), date(tanggal) DESC, id DESC",
                (user_id,),
            ).fetchall()

    def hapus(self, id_, user_id):
        with self._konek() as conn:
            conn.execute(
                "DELETE FROM hutang WHERE id = ? AND user_id = ?", (id_, user_id))

    def set_status(self, id_, user_id, status):
        with self._konek() as conn:
            conn.execute(
                "UPDATE hutang SET status = ? WHERE id = ? AND user_id = ?",
                (status, id_, user_id))

    # ---------- Ringkasan ----------
    def ringkasan(self, user_id):
        """
        Kembalikan (total_hutang, total_piutang) yang BELUM lunas.
        - total_hutang : yang masih harus kita bayar
        - total_piutang: yang masih akan kita terima
        """
        with self._konek() as conn:
            hutang = conn.execute(
                "SELECT COALESCE(SUM(jumlah),0) FROM hutang "
                "WHERE jenis='Hutang' AND status='Belum Lunas' AND user_id = ?",
                (user_id,)).fetchone()[0]
            piutang = conn.execute(
                "SELECT COALESCE(SUM(jumlah),0) FROM hutang "
                "WHERE jenis='Piutang' AND status='Belum Lunas' AND user_id = ?",
                (user_id,)).fetchone()[0]
        return hutang, piutang
