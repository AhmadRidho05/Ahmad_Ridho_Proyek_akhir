# ============================================================
#  ui.py  —  Komponen & tema UI modern (rounded card, pill, dll)
#  Tkinter tidak mendukung sudut membulat secara bawaan, sehingga
#  di sini dibuat komponen kustom berbasis Canvas agar tampilan
#  terlihat modern, bersih, dan elegan (light theme).
# ============================================================
import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk

# ---------- Palet warna elegan ----------
COL = {
    "page":      "#EEF2FA",   # latar halaman (biru-abu sangat lembut)
    "card":      "#FFFFFF",
    "ink":       "#0F172A",   # teks utama
    "sub":       "#64748B",   # teks sekunder
    "line":      "#E2E8F0",   # garis pemisah
    "field":     "#F1F5F9",   # latar input

    "primary":   "#4F46E5",   # indigo (aksi utama)
    "primary_h": "#4338CA",
    "indigo_bg": "#E0E7FF",

    "green":     "#059669",   # emerald (pemasukan)
    "green_bg":  "#ECFDF5",
    "green_pill":"#A7F3D0",
    "green_ink": "#065F46",

    "red":       "#E11D48",   # rose (pengeluaran)
    "red_bg":    "#FFF1F2",
    "red_pill":  "#FECDD3",
    "red_ink":   "#9F1239",

    "amber":     "#D97706",   # saldo / aksen hangat
    "violet":    "#7C3AED",   # aksen hutang/piutang
    "violet_h":  "#6D28D9",
    "slate":     "#334155",   # tombol netral gelap lembut
    "slate_h":   "#1E293B",
}

FONT = "Segoe UI"


def _round(cv, x1, y1, x2, y2, r, **kw):
    """Gambar persegi-panjang bersudut membulat pada canvas."""
    r = min(r, (x2 - x1) / 2, (y2 - y1) / 2)
    pts = [
        x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
        x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
        x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
    ]
    return cv.create_polygon(pts, smooth=True, **kw)


# ============================================================
#  Kartu rounded (putih) — konten diletakkan di .body
# ============================================================
class Card(tk.Canvas):
    def __init__(self, parent, radius=20, card=None, page=None,
                 padx=20, pady=18, width=None):
        page = page or parent.cget("bg")
        super().__init__(parent, bg=page, highlightthickness=0, bd=0)
        self.radius, self.card_col = radius, card or COL["card"]
        self.padx, self.pady = padx, pady
        if width:
            self.configure(width=width)
        self.body = tk.Frame(self, bg=self.card_col)
        self._win = self.create_window(padx, pady, anchor="nw", window=self.body)
        self.bind("<Configure>", self._redraw)
        self.body.bind("<Configure>", self._fit)

    def _fit(self, _=None):
        h = self.body.winfo_reqheight() + 2 * self.pady
        if abs(h - self.winfo_height()) > 1:
            self.configure(height=h)

    def _redraw(self, e):
        self.delete("bg")
        _round(self, 1, 1, e.width - 1, e.height - 1, self.radius,
               fill=self.card_col, outline="", tags="bg")
        self.tag_lower("bg")
        self.itemconfigure(self._win, width=e.width - 2 * self.padx)


# ============================================================
#  Tombol rounded dengan efek hover
# ============================================================
class Button(tk.Canvas):
    def __init__(self, parent, text, command=None, *, bg, fg="#FFFFFF",
                 hover=None, radius=12, height=42, padx=20,
                 font=(FONT, 11, "bold"), page=None):
        page = page or parent.cget("bg")
        super().__init__(parent, height=height, bg=page, highlightthickness=0, bd=0)
        self.text, self.command = text, command
        self.bg, self.fg = bg, fg
        self.hover = hover or bg
        self.radius, self.font = radius, font
        self._hovered = False
        f = tkfont.Font(family=font[0], size=font[1],
                        weight=font[2] if len(font) > 2 else "normal")
        self._minw = f.measure(text) + 2 * padx
        self.configure(width=self._minw)
        self.bind("<Configure>", self._draw)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _on_enter(self, _): self._hovered = True; self._draw()
    def _on_leave(self, _): self._hovered = False; self._draw()
    def _on_click(self, _):
        if self.command:
            self.command()

    def _draw(self, _=None):
        self.delete("all")
        w = max(self.winfo_width(), self._minw)
        h = self.winfo_height() or int(self["height"])
        col = self.hover if self._hovered else self.bg
        _round(self, 1, 1, w - 1, h - 1, self.radius, fill=col, outline="")
        self.create_text(w / 2, h / 2, text=self.text, fill=self.fg, font=self.font)
        self.configure(cursor="hand2")


# ============================================================
#  Pill toggle (pengganti radiobutton yang lebih modern)
# ============================================================
class PillToggle(tk.Frame):
    def __init__(self, parent, options, var, on_change=None, page=None):
        # options: list of dict {value, abg, afg, ibg, ifg}
        page = page or parent.cget("bg")
        super().__init__(parent, bg=page)
        self.var, self.on_change, self._pills = var, on_change, []
        for spec in options:
            c = tk.Canvas(self, height=36, bg=page, highlightthickness=0, bd=0)
            c._spec = spec
            c._font = tkfont.Font(family=FONT, size=10, weight="bold")
            c.configure(width=c._font.measure(spec["value"]) + 40)
            c.pack(side="left", padx=(0, 8))
            c.bind("<Button-1>", lambda e, v=spec["value"]: self._select(v))
            self._pills.append(c)
        self._render()

    def _select(self, v):
        self.var.set(v)
        self._render()
        if self.on_change:
            self.on_change()

    def _render(self):
        cur = self.var.get()
        for c in self._pills:
            s = c._spec
            active = s["value"] == cur
            c.delete("all")
            w = c.winfo_reqwidth()
            h = 36
            fill = s["abg"] if active else s["ibg"]
            fg = s["afg"] if active else s["ifg"]
            _round(c, 1, 1, w - 1, h - 1, h / 2 - 1, fill=fill, outline="")
            c.create_text(w / 2, h / 2, text=s["value"], fill=fg, font=c._font)
            c.configure(cursor="hand2")


# Pill terpilih = warna SOLID + teks putih (jelas terlihat aktif),
# pill tidak terpilih = latar pucat + teks berwarna.
PILL_JENIS_TRANSAKSI = [
    {"value": "Pemasukan",   "abg": COL["green"], "afg": "#FFFFFF",
     "ibg": COL["green_bg"], "ifg": COL["green"]},
    {"value": "Pengeluaran", "abg": COL["red"],   "afg": "#FFFFFF",
     "ibg": COL["red_bg"],   "ifg": COL["red"]},
]
PILL_JENIS_HUTANG = [
    {"value": "Hutang",  "abg": COL["red"],   "afg": "#FFFFFF",
     "ibg": COL["red_bg"],   "ifg": COL["red"]},
    {"value": "Piutang", "abg": COL["green"], "afg": "#FFFFFF",
     "ibg": COL["green_bg"], "ifg": COL["green"]},
]


# ============================================================
#  Input field bergaya modern (latar lembut, tanpa border kaku)
# ============================================================
def field(parent, show=""):
    wrap = tk.Frame(parent, bg=COL["field"])
    e = tk.Entry(wrap, font=(FONT, 11), relief="flat", bd=0,
                 bg=COL["field"], fg=COL["ink"], show=show,
                 insertbackground=COL["primary"])
    e.pack(fill="x", padx=12, pady=9)
    return wrap, e


def label(parent, text, color=None, size=10, bold=False, bg=None):
    return tk.Label(parent, text=text, bg=bg or parent.cget("bg"),
                    fg=color or COL["sub"],
                    font=(FONT, size, "bold" if bold else "normal"))


# ============================================================
#  Styling ttk (Treeview & Combobox) agar modern
# ============================================================
def apply_styles():
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure("Modern.Treeview",
                    background=COL["card"], fieldbackground=COL["card"],
                    foreground=COL["ink"], rowheight=40, borderwidth=0,
                    font=(FONT, 10))
    style.configure("Modern.Treeview.Heading",
                    background=COL["card"], foreground=COL["sub"],
                    relief="flat", borderwidth=0, font=(FONT, 10, "bold"))
    style.map("Modern.Treeview.Heading", background=[("active", COL["card"])])
    style.map("Modern.Treeview",
              background=[("selected", COL["indigo_bg"])],
              foreground=[("selected", COL["ink"])])
    # Hilangkan border kotak di sekeliling Treeview
    style.layout("Modern.Treeview", [
        ("Modern.Treeview.treearea", {"sticky": "nswe"})
    ])

    style.configure("Modern.TCombobox",
                    fieldbackground=COL["field"], background=COL["field"],
                    foreground=COL["ink"], arrowcolor=COL["sub"],
                    bordercolor=COL["field"], borderwidth=0, relief="flat",
                    padding=8)
    style.map("Modern.TCombobox",
              fieldbackground=[("readonly", COL["field"])],
              selectbackground=[("readonly", COL["field"])],
              selectforeground=[("readonly", COL["ink"])])

    style.configure("Modern.Vertical.TScrollbar",
                    background=COL["line"], troughcolor=COL["card"],
                    bordercolor=COL["card"], arrowcolor=COL["sub"], relief="flat")
