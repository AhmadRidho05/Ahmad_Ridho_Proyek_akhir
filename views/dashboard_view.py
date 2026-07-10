# ============================================================
#  dashboard_view.py  —  VIEW dashboard (tema modern light)
# ============================================================
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import ui
from ui import COL, FONT
from config import KATEGORI
from utils import format_rupiah


class DashboardView(tk.Frame):
    def __init__(self, master, controller, username):
        super().__init__(master, bg=COL["page"])
        self.controller = controller
        self.username = username
        self.var_jenis = tk.StringVar(value="Pengeluaran")
        ui.apply_styles()
        self.pack(fill="both", expand=True)
        self._bangun_ui()
        self._perbarui_jam()

    # ---------- Susunan UI ----------
    def _bangun_ui(self):
        self._bangun_header()
        self._bangun_ringkasan()
        badan = tk.Frame(self, bg=COL["page"])
        badan.pack(fill="both", expand=True, padx=24, pady=(4, 18))
        self._bangun_form(badan)
        self._bangun_tabel(badan)

    def _bangun_header(self):
        head = tk.Frame(self, bg=COL["card"], height=66)
        head.pack(fill="x")
        head.pack_propagate(False)

        tk.Label(head, text="💰  DompetKu", font=(FONT, 17, "bold"),
                 fg=COL["primary"], bg=COL["card"]).pack(side="left", padx=(24, 14))
        ui.Button(head, "💳  Hutang & Piutang", command=self.controller.buka_hutang,
                  bg=COL["violet"], hover=COL["violet_h"], height=34, radius=17,
                  padx=16, font=(FONT, 9, "bold"), page=COL["card"]).pack(side="left", pady=16)

        ui.Button(head, "Keluar", command=self.controller.logout,
                  bg=COL["red"], hover=COL["red_ink"], height=34, radius=17,
                  padx=16, font=(FONT, 9, "bold"), page=COL["card"]).pack(side="right", padx=(6, 24), pady=16)
        tk.Label(head, text=f"👤 {self.username}", font=(FONT, 10, "bold"),
                 fg=COL["ink"], bg=COL["card"]).pack(side="right", padx=8)
        self.lbl_jam = tk.Label(head, font=(FONT, 10), fg=COL["sub"], bg=COL["card"])
        self.lbl_jam.pack(side="right", padx=8)

        tk.Frame(self, bg=COL["line"], height=1).pack(fill="x")

    def _bangun_ringkasan(self):
        row = tk.Frame(self, bg=COL["page"])
        row.pack(fill="x", padx=24, pady=(18, 8))
        for i in range(3):
            row.columnconfigure(i, weight=1, uniform="sum")
        self.kartu_masuk = self._kartu(row, "💰", "Total Pemasukan", COL["green"], 0)
        self.kartu_keluar = self._kartu(row, "💸", "Total Pengeluaran", COL["red"], 1)
        self.kartu_saldo = self._kartu(row, "🪙", "Saldo", COL["primary"], 2)

    def _kartu(self, parent, ikon, judul, warna, col):
        card = ui.Card(parent, radius=18, padx=20, pady=16)
        card.grid(row=0, column=col, sticky="ew", padx=6)
        head = tk.Frame(card.body, bg=COL["card"])
        head.pack(fill="x")
        tk.Label(head, text=ikon, font=(FONT, 13), bg=COL["card"]).pack(side="left")
        tk.Label(head, text="  " + judul, font=(FONT, 10, "bold"),
                 fg=COL["sub"], bg=COL["card"]).pack(side="left")
        val = tk.Label(card.body, text="Rp 0", font=(FONT, 21, "bold"),
                       fg=warna, bg=COL["card"])
        val.pack(anchor="w", pady=(8, 0))
        return val

    # ---------- Form ----------
    def _bangun_form(self, parent):
        card = ui.Card(parent, radius=20, padx=22, pady=20)
        card.pack(side="left", fill="y", padx=(0, 18))
        b = card.body
        b.columnconfigure(0, weight=1)

        tk.Label(b, text="➕  Tambah Transaksi", font=(FONT, 13, "bold"),
                 fg=COL["ink"], bg=COL["card"]).grid(row=0, column=0, sticky="w", pady=(0, 16))

        ui.label(b, "Jenis transaksi", bg=COL["card"]).grid(row=1, column=0, sticky="w", pady=(0, 6))
        ui.PillToggle(b, ui.PILL_JENIS_TRANSAKSI, self.var_jenis,
                      on_change=self.controller.ganti_kategori, page=COL["card"]).grid(
            row=2, column=0, sticky="w", pady=(0, 14))

        ui.label(b, "Tanggal", bg=COL["card"]).grid(row=3, column=0, sticky="w", pady=(0, 4))
        wrap_t, self.e_tanggal = ui.field(b)
        wrap_t.grid(row=4, column=0, sticky="ew", pady=(0, 12))
        self.e_tanggal.insert(0, datetime.now().strftime("%Y-%m-%d"))

        ui.label(b, "Kategori", bg=COL["card"]).grid(row=5, column=0, sticky="w", pady=(0, 4))
        self.cmb_kategori = ttk.Combobox(b, style="Modern.TCombobox", state="readonly",
                                         font=(FONT, 11), values=KATEGORI["Pengeluaran"])
        self.cmb_kategori.grid(row=6, column=0, sticky="ew", ipady=4, pady=(0, 12))
        self.cmb_kategori.current(0)

        ui.label(b, "Jumlah (Rp)", bg=COL["card"]).grid(row=7, column=0, sticky="w", pady=(0, 4))
        wrap_j, self.e_jumlah = ui.field(b)
        wrap_j.grid(row=8, column=0, sticky="ew", pady=(0, 12))

        ui.label(b, "Keterangan", bg=COL["card"]).grid(row=9, column=0, sticky="w", pady=(0, 4))
        wrap_k, self.e_ket = ui.field(b)
        wrap_k.grid(row=10, column=0, sticky="ew", pady=(0, 18))

        ui.Button(b, "💾  Simpan Transaksi", command=self.controller.simpan,
                  bg=COL["primary"], hover=COL["primary_h"], height=46, radius=14,
                  page=COL["card"]).grid(row=11, column=0, sticky="ew")

    # ---------- Tabel ----------
    def _bangun_tabel(self, parent):
        card = ui.Card(parent, radius=20, padx=22, pady=18)
        card.pack(side="left", fill="both", expand=True)
        b = card.body

        atas = tk.Frame(b, bg=COL["card"])
        atas.pack(fill="x", pady=(0, 12))
        tk.Label(atas, text="📋  Riwayat Transaksi", font=(FONT, 13, "bold"),
                 fg=COL["ink"], bg=COL["card"]).pack(side="left")
        ui.Button(atas, "🗑  Hapus", command=self.controller.hapus,
                  bg=COL["red_bg"], fg=COL["red"], hover=COL["red_pill"],
                  height=32, radius=16, padx=14, font=(FONT, 9, "bold"),
                  page=COL["card"]).pack(side="right")

        tabel_wrap = tk.Frame(b, bg=COL["card"])
        tabel_wrap.pack(fill="both", expand=True)
        kolom = ("tanggal", "kategori", "jenis", "jumlah", "keterangan")
        self.tabel = ttk.Treeview(tabel_wrap, columns=kolom, show="headings",
                                  height=9, style="Modern.Treeview")
        for kol, judul, lebar, anchor in [
            ("tanggal", "Tanggal", 95, "w"),
            ("kategori", "Kategori", 110, "w"),
            ("jenis", "Jenis", 95, "w"),
            ("jumlah", "Jumlah", 130, "e"),
            ("keterangan", "Keterangan", 130, "w"),
        ]:
            self.tabel.heading(kol, text=judul)
            self.tabel.column(kol, width=lebar, anchor=anchor)

        self.tabel.tag_configure("masuk", background=COL["green_bg"], foreground=COL["green"])
        self.tabel.tag_configure("keluar", background=COL["red_bg"], foreground=COL["red"])

        scroll = ttk.Scrollbar(tabel_wrap, orient="vertical", command=self.tabel.yview,
                               style="Modern.Vertical.TScrollbar")
        self.tabel.configure(yscrollcommand=scroll.set)
        self.tabel.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        ui.Button(b, "📊  Grafik pengeluaran per kategori", command=self.controller.tampilkan_grafik,
                  bg=COL["field"], fg=COL["slate"], hover=COL["indigo_bg"],
                  height=44, radius=12, font=(FONT, 10, "bold"),
                  page=COL["card"]).pack(fill="x", pady=(14, 0))

    # ---------- Jam ----------
    def _perbarui_jam(self):
        self.lbl_jam.config(text="🕐 " + datetime.now().strftime("%d %b %Y  %H:%M:%S"))
        self.after(1000, self._perbarui_jam)

    # ============================================================
    #  Antarmuka controller
    # ============================================================
    def ambil_input(self):
        return {
            "tanggal": self.e_tanggal.get().strip(),
            "jenis": self.var_jenis.get(),
            "kategori": self.cmb_kategori.get(),
            "jumlah": self.e_jumlah.get().strip(),
            "keterangan": self.e_ket.get().strip(),
        }

    def reset_input(self):
        self.e_jumlah.delete(0, "end")
        self.e_ket.delete(0, "end")

    def set_pilihan_kategori(self, daftar):
        self.cmb_kategori["values"] = daftar
        self.cmb_kategori.current(0)

    def isi_tabel(self, baris):
        for r in self.tabel.get_children():
            self.tabel.delete(r)
        for id_, tanggal, jenis, kategori, jumlah, ket in baris:
            tag = "masuk" if jenis == "Pemasukan" else "keluar"
            tanda = "＋ " if jenis == "Pemasukan" else "－ "
            self.tabel.insert("", "end", iid=str(id_),
                              values=(tanggal, kategori, jenis,
                                      tanda + format_rupiah(jumlah), ket),
                              tags=(tag,))

    def set_ringkasan(self, masuk, keluar, saldo):
        self.kartu_masuk.config(text=format_rupiah(masuk))
        self.kartu_keluar.config(text=format_rupiah(keluar))
        self.kartu_saldo.config(text=format_rupiah(saldo),
                                fg=COL["primary"] if saldo >= 0 else COL["red"])

    def item_terpilih(self):
        return self.tabel.selection()

    def peringatan(self, pesan):
        messagebox.showwarning("Peringatan", pesan)

    def info(self, pesan):
        messagebox.showinfo("Info", pesan)

    def konfirmasi(self, pesan):
        return messagebox.askyesno("Konfirmasi", pesan)
