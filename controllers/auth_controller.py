# ============================================================
#  auth_controller.py  —  CONTROLLER login & pendaftaran
#  Menghubungkan LoginView dengan AuthModel.
# ============================================================
from models.auth_model import AuthModel
from views.login_view import LoginView


class AuthController:
    def __init__(self, app):
        self.app = app
        self.model = AuthModel()
        self.view = LoginView(app, self)

    def login(self):
        username, password = self.view.ambil_kredensial()
        if not username or not password:
            self.view.tampilkan_peringatan("Username dan password wajib diisi.")
            return

        user_id = self.model.login(username, password)
        if user_id:
            self.view.destroy()
            self.app.tampilkan_dashboard(username, user_id)   # bawa identitas user
        else:
            self.view.tampilkan_error("Username atau password salah!")

    def daftar(self):
        username, password = self.view.ambil_kredensial()
        konfirmasi = self.view.ambil_konfirmasi()

        if not username or not password:
            self.view.tampilkan_peringatan("Username dan password wajib diisi.")
            return
        if len(password) < 4:
            self.view.tampilkan_peringatan("Password minimal 4 karakter.")
            return
        if password != konfirmasi:
            self.view.tampilkan_peringatan("Konfirmasi password tidak cocok.")
            return

        sukses, pesan = self.model.daftar(username, password)
        if sukses:
            self.view.tampilkan_info(pesan)
            self.view.set_mode_login()          # balik ke layar login
        else:
            self.view.tampilkan_peringatan(pesan)
