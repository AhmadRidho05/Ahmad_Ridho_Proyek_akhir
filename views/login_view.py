# ============================================================
#  login_view.py  —  VIEW login & pendaftaran (tema modern)
# ============================================================
import tkinter as tk
from tkinter import messagebox
import ui
from ui import COL, FONT


class LoginView(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master, bg=COL["page"])
        self.controller = controller
        self.mode = "login"
        ui.apply_styles()
        self.pack(fill="both", expand=True)
        self._bangun_ui()
        self._render_mode()

    def _bangun_ui(self):
        card = ui.Card(self, radius=26, padx=34, pady=30, width=400)
        card.place(relx=0.5, rely=0.5, anchor="center")
        b = card.body
        b.columnconfigure(0, weight=1)

        tk.Label(b, text="💰  DompetKu", font=(FONT, 24, "bold"),
                 fg=COL["primary"], bg=COL["card"]).grid(row=0, column=0, pady=(4, 2))
        self.lbl_sub = tk.Label(b, font=(FONT, 11), fg=COL["sub"], bg=COL["card"])
        self.lbl_sub.grid(row=1, column=0, pady=(0, 22))

        ui.label(b, "USERNAME", size=9, bold=True, bg=COL["card"]).grid(
            row=2, column=0, sticky="w", pady=(0, 4))
        wrap_u, self.e_user = ui.field(b)
        wrap_u.grid(row=3, column=0, sticky="ew", pady=(0, 14))

        ui.label(b, "PASSWORD", size=9, bold=True, bg=COL["card"]).grid(
            row=4, column=0, sticky="w", pady=(0, 4))
        wrap_p, self.e_pass = ui.field(b, show="•")
        wrap_p.grid(row=5, column=0, sticky="ew", pady=(0, 14))

        self.lbl_konfirm = ui.label(b, "KONFIRMASI PASSWORD", size=9, bold=True, bg=COL["card"])
        self.lbl_konfirm.grid(row=6, column=0, sticky="w", pady=(0, 4))
        self.wrap_k, self.e_konfirm = ui.field(b, show="•")
        self.wrap_k.grid(row=7, column=0, sticky="ew", pady=(0, 14))

        self.btn = ui.Button(b, "MASUK", bg=COL["primary"], hover=COL["primary_h"],
                             height=46, radius=14, page=COL["card"])
        self.btn.grid(row=8, column=0, sticky="ew", pady=(6, 0))

        self.lbl_toggle = tk.Label(b, font=(FONT, 9, "underline"),
                                   fg=COL["primary"], bg=COL["card"], cursor="hand2")
        self.lbl_toggle.grid(row=9, column=0, pady=(18, 2))
        self.lbl_toggle.bind("<Button-1>", lambda e: self._toggle())

        self.e_user.focus()

    def _render_mode(self):
        if self.mode == "login":
            self.lbl_sub.config(text="Masuk ke akunmu")
            self.lbl_konfirm.grid_remove()
            self.wrap_k.grid_remove()
            self.btn.text = "MASUK"; self.btn.command = self.controller.login; self.btn._draw()
            self.lbl_toggle.config(text="Belum punya akun?  Daftar di sini")
            self.e_pass.bind("<Return>", lambda e: self.controller.login())
        else:
            self.lbl_sub.config(text="Buat akun baru")
            self.lbl_konfirm.grid()
            self.wrap_k.grid()
            self.btn.text = "DAFTAR"; self.btn.command = self.controller.daftar; self.btn._draw()
            self.lbl_toggle.config(text="Sudah punya akun?  Masuk di sini")
            self.e_konfirm.bind("<Return>", lambda e: self.controller.daftar())

    def _toggle(self):
        self.mode = "daftar" if self.mode == "login" else "login"
        self._bersihkan()
        self._render_mode()

    def set_mode_login(self):
        self.mode = "login"
        self._bersihkan()
        self._render_mode()

    def _bersihkan(self):
        self.e_pass.delete(0, "end")
        self.e_konfirm.delete(0, "end")

    # ---------- Antarmuka controller ----------
    def ambil_kredensial(self):
        return self.e_user.get().strip(), self.e_pass.get().strip()

    def ambil_konfirmasi(self):
        return self.e_konfirm.get().strip()

    def tampilkan_peringatan(self, pesan):
        messagebox.showwarning("Peringatan", pesan)

    def tampilkan_info(self, pesan):
        messagebox.showinfo("Berhasil", pesan)

    def tampilkan_error(self, pesan):
        messagebox.showerror("Login Gagal", pesan)
        self.e_pass.delete(0, "end")
