# ============================================================
#  hutang_view.py  —  VIEW Hutang & Piutang (tema modern light)
# ============================================================
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import ui
from ui import COL, FONT
from utils import format_rupiah


class HutangView(tk.Frame):
    def __init__(self, master, controller, username):
        super().__init__(master, bg=COL["page"])
        self.controller = controller
        self.username = username
        self.var_jenis = tk.StringVar(value="Hutang")
        ui.apply_styles()
        self.pack(fill="both", expand=True)
        self._bangun_ui()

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

        ui.Button(head, "←  Dashboard", command=self.controller.kembali,
                  bg=COL["primary"], hover=COL["primary_h"], height=34, radius=17,
                  padx=16, font=(FONT, 9, "bold"), page=COL["card"]).pack(side="left", padx=(24, 12), pady=16)
        tk.Label(head, text="💳  Hutang & Piutang", font=(FONT, 16, "bold"),
                 fg=COL["violet"], bg=COL["card"]).pack(side="left")

        ui.Button(head, "Keluar", command=self.controller.logout,
                  bg=COL["red"], hover=COL["red_ink"], height=34, radius=17,
                  padx=16, font=(FONT, 9, "bold"), page=COL["card"]).pack(side="right", padx=(6, 24), pady=16)
        tk.Label(head, text=f"👤 {self.username}", font=(FONT, 10, "bold"),
                 fg=COL["ink"], bg=COL["card"]).pack(side="right", padx=8)

        tk.Frame(self, bg=COL["line"], height=1).pack(fill="x")

    def _bangun_ringkasan(self):
        row = tk.Frame(self, bg=COL["page"])
        row.pack(fill="x", padx=24, pady=(18, 8))
        for i in range(2):
            row.columnconfigure(i, weight=1, uniform="sum")
        self.kartu_hutang = self._kartu(row, "🔻", "Total Hutang (belum lunas)", COL["red"], 0)
        self.kartu_piutang = self._kartu(row, "🔺", "Total Piutang (belum lunas)", COL["green"], 1)

    def _kartu(self, parent, ikon, judul, warna, col):
        card = ui.Card(parent, radius=18, padx=20, pady=16)
        card.grid(row=0, column=col, sticky="ew", padx=6)
        head = tk.Frame(card.body, bg=COL["card"])
        head.pack(fill="x")
        tk.Label(head, text=ikon, font=(FONT, 12), bg=COL["card"]).pack(side="left")
        tk.Label(head, text="  " + judul, font=(FONT, 10, "bold"),
                 fg=COL["sub"], bg=COL["card"]).pack(side="left")
        val = tk.Label(card.body, text="Rp 0", font=(FONT, 21, "bold"),
                       fg=warna, bg=COL["card"])
        val.pack(anchor="w", pady=(8, 0))
        return val

    # ---------- Form ----------
    def _bangun_form(self, parent):
        card = ui.Card(parent, radius=20, padx=22, pady=18)
        card.pack(side="left", fill="y", padx=(0, 18))
        b = card.body
        b.columnconfigure(0, weight=1)

        tk.Label(b, text="➕  Tambah Catatan", font=(FONT, 13, "bold"),
                 fg=COL["ink"], bg=COL["card"]).grid(row=0, column=0, sticky="w", pady=(0, 14))

        ui.label(b, "Jenis", bg=COL["card"]).grid(row=1, column=0, sticky="w", pady=(0, 6))
        ui.PillToggle(b, ui.PILL_JENIS_HUTANG, self.var_jenis, page=COL["card"]).grid(
            row=2, column=0, sticky="w", pady=(0, 12))

        self.e_nama = self._field(b, "Nama Pihak", 3)
        self.e_jumlah = self._field(b, "Jumlah (Rp)", 5)
        self.e_tanggal = self._field(b, "Tanggal", 7)
        self.e_tanggal.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.e_tempo = self._field(b, "Jatuh Tempo (opsional)", 9)
        self.e_ket = self._field(b, "Keterangan", 11)

        ui.Button(b, "💾  Simpan", command=self.controller.simpan,
                  bg=COL["primary"], hover=COL["primary_h"], height=44, radius=14,
                  page=COL["card"]).grid(row=13, column=0, sticky="ew", pady=(6, 0))

    def _field(self, b, label, row):
        ui.label(b, label, bg=COL["card"]).grid(row=row, column=0, sticky="w", pady=(0, 4))
        wrap, e = ui.field(b)
        wrap.grid(row=row + 1, column=0, sticky="ew", pady=(0, 10))
        return e

    # ---------- Tabel ----------
    def _bangun_tabel(self, parent):
        card = ui.Card(parent, radius=20, padx=22, pady=18)
        card.pack(side="left", fill="both", expand=True)
        b = card.body

        atas = tk.Frame(b, bg=COL["card"])
        atas.pack(fill="x", pady=(0, 12))
        tk.Label(atas, text="💳  Daftar Hutang & Piutang", font=(FONT, 13, "bold"),
                 fg=COL["ink"], bg=COL["card"]).pack(side="left")
        ui.Button(atas, "🗑  Hapus", command=self.controller.hapus,
                  bg=COL["red_bg"], fg=COL["red"], hover=COL["red_pill"],
                  height=32, radius=16, padx=12, font=(FONT, 9, "bold"),
                  page=COL["card"]).pack(side="right", padx=(6, 0))
        ui.Button(atas, "✔  Tandai Lunas", command=self.controller.tandai_lunas,
                  bg=COL["green_bg"], fg=COL["green"], hover=COL["green_pill"],
                  height=32, radius=16, padx=12, font=(FONT, 9, "bold"),
                  page=COL["card"]).pack(side="right")

        tabel_wrap = tk.Frame(b, bg=COL["card"])
        tabel_wrap.pack(fill="both", expand=True)
        kolom = ("tanggal", "jenis", "nama", "jumlah", "tempo", "status", "keterangan")
        self.tabel = ttk.Treeview(tabel_wrap, columns=kolom, show="headings",
                                  height=9, style="Modern.Treeview")
        for kol, judul, lebar, anchor in [
            ("tanggal", "Tanggal", 85, "w"),
            ("jenis", "Jenis", 70, "w"),
            ("nama", "Nama", 90, "w"),
            ("jumlah", "Jumlah", 105, "e"),
            ("tempo", "Jatuh Tempo", 90, "center"),
            ("status", "Status", 95, "center"),
            ("keterangan", "Keterangan", 110, "w"),
        ]:
            self.tabel.heading(kol, text=judul)
            self.tabel.column(kol, width=lebar, anchor=anchor)

        self.tabel.tag_configure("hutang", background=COL["red_bg"], foreground=COL["red"])
        self.tabel.tag_configure("piutang", background=COL["green_bg"], foreground=COL["green"])
        self.tabel.tag_configure("lunas", background="#F1F5F9", foreground=COL["sub"])

        scroll = ttk.Scrollbar(tabel_wrap, orient="vertical", command=self.tabel.yview,
                               style="Modern.Vertical.TScrollbar")
        self.tabel.configure(yscrollcommand=scroll.set)
        self.tabel.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    # ============================================================
    #  Antarmuka controller
    # ============================================================
    def ambil_input(self):
        return {
            "jenis": self.var_jenis.get(),
            "nama": self.e_nama.get().strip(),
            "jumlah": self.e_jumlah.get().strip(),
            "tanggal": self.e_tanggal.get().strip(),
            "jatuh_tempo": self.e_tempo.get().strip(),
            "keterangan": self.e_ket.get().strip(),
        }

    def reset_input(self):
        for e in (self.e_nama, self.e_jumlah, self.e_tempo, self.e_ket):
            e.delete(0, "end")

    def isi_tabel(self, baris):
        for r in self.tabel.get_children():
            self.tabel.delete(r)
        for id_, tanggal, jenis, nama, jumlah, tempo, status, ket in baris:
            if status == "Lunas":
                tag = "lunas"
            else:
                tag = "hutang" if jenis == "Hutang" else "piutang"
            self.tabel.insert("", "end", iid=str(id_),
                              values=(tanggal, jenis, nama, format_rupiah(jumlah),
                                      tempo or "-", status, ket),
                              tags=(tag,))

    def set_ringkasan(self, hutang, piutang):
        self.kartu_hutang.config(text=format_rupiah(hutang))
        self.kartu_piutang.config(text=format_rupiah(piutang))

    def item_terpilih(self):
        return self.tabel.selection()

    def peringatan(self, pesan):
        messagebox.showwarning("Peringatan", pesan)

    def info(self, pesan):
        messagebox.showinfo("Info", pesan)

    def konfirmasi(self, pesan):
        return messagebox.askyesno("Konfirmasi", pesan)
