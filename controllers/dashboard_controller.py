# ============================================================
#  dashboard_controller.py  —  CONTROLLER dashboard
#  Menghubungkan DashboardView dengan TransaksiModel.
#  Semua validasi & alur data diatur di sini.
# ============================================================
from datetime import datetime
from models.transaksi_model import TransaksiModel
from views.dashboard_view import DashboardView
from config import KATEGORI


class DashboardController:
    def __init__(self, app, username, user_id):
        self.app = app
        self.username = username
        self.user_id = user_id           # identitas pemilik data
        self.model = TransaksiModel()
        self.view = DashboardView(app, self, username)
        self.muat_data()

    # ---------- Aksi dari View ----------
    def ganti_kategori(self):
        jenis = self.view.var_jenis.get()
        self.view.set_pilihan_kategori(KATEGORI[jenis])

    def simpan(self):
        data = self.view.ambil_input()

        # Validasi tanggal
        try:
            datetime.strptime(data["tanggal"], "%Y-%m-%d")
        except ValueError:
            self.view.peringatan("Format tanggal harus YYYY-MM-DD.")
            return

        # Validasi jumlah
        try:
            jumlah = float(data["jumlah"])
            if jumlah <= 0:
                raise ValueError
        except ValueError:
            self.view.peringatan("Jumlah harus berupa angka lebih dari 0.")
            return

        self.model.tambah(self.user_id, data["tanggal"], data["jenis"],
                          data["kategori"], jumlah, data["keterangan"])
        self.view.info("Transaksi berhasil disimpan!")
        self.view.reset_input()
        self.muat_data()

    def hapus(self):
        dipilih = self.view.item_terpilih()
        if not dipilih:
            self.view.peringatan("Pilih dulu transaksi yang mau dihapus.")
            return
        if not self.view.konfirmasi("Hapus transaksi terpilih?"):
            return
        for iid in dipilih:            # iid Treeview = id database
            self.model.hapus(int(iid), self.user_id)
        self.muat_data()

    def tampilkan_grafik(self):
        data = self.model.pengeluaran_per_kategori(self.user_id)
        if not data:
            self.view.info("Belum ada data pengeluaran untuk ditampilkan.")
            return
        try:
            import matplotlib.pyplot as plt
        except ImportError:
            self.view.peringatan(
                "Fitur grafik butuh matplotlib.\n"
                "Install dulu:  pip install matplotlib")
            return

        kategori = [d[0] for d in data]
        nilai = [d[1] for d in data]
        plt.figure("Grafik Pengeluaran - DompetKu", figsize=(7, 5))
        plt.pie(nilai, labels=kategori, autopct="%1.1f%%", startangle=90)
        plt.title("Komposisi Pengeluaran per Kategori")
        plt.axis("equal")
        plt.tight_layout()
        plt.show()

    def buka_hutang(self):
        self.view.destroy()
        self.app.tampilkan_hutang(self.username, self.user_id)

    def logout(self):
        if self.view.konfirmasi("Yakin ingin keluar dari aplikasi?"):
            self.view.destroy()
            self.app.tampilkan_login()

    # ---------- Sinkronisasi View <- Model ----------
    def muat_data(self):
        self.view.isi_tabel(self.model.ambil_semua(self.user_id))
        masuk, keluar = self.model.total_per_jenis(self.user_id)
        self.view.set_ringkasan(masuk, keluar, masuk - keluar)
