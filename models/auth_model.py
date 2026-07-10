# ============================================================
#  auth_model.py  —  MODEL autentikasi & akun pengguna
#  Mengelola tabel `users`: pendaftaran akun dan verifikasi login.
#  Password TIDAK disimpan mentah, melainkan di-hash (PBKDF2-SHA256).
# ============================================================
import sqlite3
import hashlib
import os
from config import DB_PATH


class AuthModel:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _konek(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        """Buat tabel users jika belum ada."""
        with self._konek() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id       INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL
                )
                """
            )

    # ---------- Keamanan password ----------
    def _hash(self, password, salt=None):
        """Hash password memakai PBKDF2. Hasil: 'salt$hash'."""
        if salt is None:
            salt = os.urandom(16)          # garam acak per akun
        turunan = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"),
                                      salt, 100_000)
        return salt.hex() + "$" + turunan.hex()

    def _verifikasi(self, password, tersimpan):
        """Cek apakah password cocok dengan hash tersimpan."""
        try:
            salt_hex, _ = tersimpan.split("$")
        except ValueError:
            return False
        salt = bytes.fromhex(salt_hex)
        return self._hash(password, salt) == tersimpan

    # ---------- Operasi akun ----------
    def daftar(self, username, password):
        """
        Buat akun baru.
        Kembalikan (True, pesan) jika sukses, atau (False, pesan) jika gagal.
        """
        with self._konek() as conn:
            sudah_ada = conn.execute(
                "SELECT 1 FROM users WHERE username = ?", (username,)
            ).fetchone()
            if sudah_ada:
                return False, "Username sudah dipakai. Coba nama lain."
            conn.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, self._hash(password)),
            )
        return True, "Akun berhasil dibuat! Silakan login."

    def login(self, username, password):
        """Kembalikan user_id jika berhasil, atau None jika gagal."""
        with self._konek() as conn:
            row = conn.execute(
                "SELECT id, password FROM users WHERE username = ?", (username,)
            ).fetchone()
        if row and self._verifikasi(password, row[1]):
            return row[0]
        return None
