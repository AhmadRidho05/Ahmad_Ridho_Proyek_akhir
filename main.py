# ============================================================
#  main.py  —  Entry point aplikasi DompetKu
#  Pola arsitektur: MVC (Model - View - Controller)
#
#    models/       -> akses data & database (SQLite)
#    views/        -> tampilan Tkinter murni
#    controllers/  -> logika penghubung View & Model
#
#  main.py hanya bertugas:
#    1. Membuat window utama
#    2. Mengatur perpindahan antar halaman (login <-> dashboard)
# ============================================================
import tkinter as tk

import ui
from controllers.auth_controller import AuthController
from controllers.dashboard_controller import DashboardController
from controllers.hutang_controller import HutangController


class Aplikasi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("DompetKu - Pencatat Keuangan Pribadi")
        self.geometry("1040x710")
        self.minsize(1000, 680)
        self.configure(bg=ui.COL["page"])

        ui.apply_styles()          # terapkan tema modern (Treeview, Combobox, dll)
        self.tampilkan_login()

    # --- Navigasi antar halaman ---
    def tampilkan_login(self):
        AuthController(self)

    def tampilkan_dashboard(self, username, user_id):
        DashboardController(self, username, user_id)

    def tampilkan_hutang(self, username, user_id):
        HutangController(self, username, user_id)


if __name__ == "__main__":
    Aplikasi().mainloop()
