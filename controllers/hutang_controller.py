# ============================================================
#  hutang_controller.py  —  CONTROLLER Hutang & Piutang
#  Menghubungkan HutangView dengan HutangModel.
# ============================================================
from datetime import datetime
from models.hutang_model import HutangModel
from views.hutang_view import HutangView


class HutangController:
    def __init__(self, app, username, user_id):
        self.app = app
        self.username = username
        self.user_id = user_id
        self.model = HutangModel()
        self.view = HutangView(app, self, username)
        self.muat_data()

    # ---------- Aksi dari View ----------
    def simpan(self):
        d = self.view.ambil_input()

        if not d["nama"]:
            self.view.peringatan("Nama pihak wajib diisi.")
            return

        # Validasi jumlah
        try:
            jumlah = float(d["jumlah"])
            if jumlah <= 0:
                raise ValueError
        except ValueError:
            self.view.peringatan("Jumlah harus berupa angka lebih dari 0.")
            return

        # Validasi tanggal
        try:
            datetime.strptime(d["tanggal"], "%Y-%m-%d")
        except ValueError:
            self.view.peringatan("Format tanggal harus YYYY-MM-DD.")
            return

        # Validasi jatuh tempo (kalau diisi)
        if d["jatuh_tempo"]:
            try:
                datetime.strptime(d["jatuh_tempo"], "%Y-%m-%d")
            except ValueError:
                self.view.peringatan("Format jatuh tempo harus YYYY-MM-DD.")
                return

        self.model.tambah(self.user_id, d["jenis"], d["nama"], jumlah,
                          d["tanggal"], d["jatuh_tempo"], d["keterangan"])
        self.view.info("Catatan berhasil disimpan!")
        self.view.reset_input()
        self.muat_data()

    def tandai_lunas(self):
        dipilih = self.view.item_terpilih()
        if not dipilih:
            self.view.peringatan("Pilih dulu catatan yang mau ditandai lunas.")
            return
        for iid in dipilih:
            self.model.set_status(int(iid), self.user_id, "Lunas")
        self.muat_data()

    def hapus(self):
        dipilih = self.view.item_terpilih()
        if not dipilih:
            self.view.peringatan("Pilih dulu catatan yang mau dihapus.")
            return
        if not self.view.konfirmasi("Hapus catatan terpilih?"):
            return
        for iid in dipilih:
            self.model.hapus(int(iid), self.user_id)
        self.muat_data()

    # ---------- Navigasi ----------
    def kembali(self):
        self.view.destroy()
        self.app.tampilkan_dashboard(self.username, self.user_id)

    def logout(self):
        if self.view.konfirmasi("Yakin ingin keluar dari aplikasi?"):
            self.view.destroy()
            self.app.tampilkan_login()

    # ---------- Sinkronisasi ----------
    def muat_data(self):
        self.view.isi_tabel(self.model.ambil_semua(self.user_id))
        hutang, piutang = self.model.ringkasan(self.user_id)
        self.view.set_ringkasan(hutang, piutang)
