# 💰 DompetKu — Aplikasi Pencatat Keuangan Pribadi

Aplikasi desktop sederhana untuk mencatat **pemasukan** dan **pengeluaran** pribadi,
dibuat dengan **Python + Tkinter** sebagai Proyek Akhir mata kuliah Pemrograman Desktop.

## ✨ Fitur
- 🔐 **Multi-akun**: daftar akun sendiri + login. Password disimpan ter-**hash** (aman)
- 👥 **Data terpisah per pengguna** — data tiap akun tidak bercampur walau 1 komputer
- 💳 **Hutang & Piutang** — catat hutang/piutang dengan jatuh tempo, status Lunas/Belum Lunas
- 🕐 **Jam digital** real-time di dashboard
- ➕ **Input transaksi**: Radiobutton (Pemasukan/Pengeluaran), Combobox kategori, validasi jumlah
- 📋 **Tabel riwayat** transaksi (Treeview) + hapus data
- 📊 **Ringkasan otomatis**: Total Pemasukan, Pengeluaran, dan Saldo
- 📈 **Grafik** komposisi pengeluaran per kategori (opsional, butuh matplotlib)
- 💾 **Penyimpanan permanen** memakai database SQLite (bawaan Python)

## 🖥️ Cara Menjalankan
1. Pastikan **Python 3.8+** sudah terpasang.
2. Buka terminal di folder ini, lalu jalankan:
   ```bash
   python main.py
   ```
3. Saat pertama kali, klik **"Belum punya akun? Daftar di sini"**, buat akunmu,
   lalu login. Setiap orang bisa membuat akun sendiri dan datanya terpisah.

> Fitur grafik memerlukan matplotlib. Jika ingin memakainya:
> ```bash
> pip install -r requirements.txt
> ```

## 📦 Membuat File .exe (opsional)
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name DompetKu main.py
```
File hasil ada di folder `dist/DompetKu.exe`. Database `keuangan.db` akan dibuat
otomatis **di sebelah file .exe** (permanen, tidak hilang saat aplikasi ditutup).

## 🗂️ Struktur File (Pola MVC)
Aplikasi ini memakai arsitektur **MVC (Model–View–Controller)** agar rapi & mudah dikembangkan:
```
Tkinterproject/
├── main.py                        # entry point + navigasi halaman
├── config.py                      # konstanta (akun, kategori, warna, path DB)
├── utils.py                       # fungsi bantu (format rupiah)
├── models/                        # 🗄️  MODEL — akses data & database
│   ├── auth_model.py              #     verifikasi login
│   ├── transaksi_model.py         #     CRUD SQLite
│   └── hutang_model.py            #     CRUD hutang & piutang
├── views/                         # 🎨  VIEW — tampilan Tkinter murni
│   ├── login_view.py
│   ├── dashboard_view.py
│   └── hutang_view.py
├── controllers/                   # 🎮  CONTROLLER — penghubung View & Model
│   ├── auth_controller.py
│   ├── dashboard_controller.py
│   └── hutang_controller.py
├── requirements.txt               # library tambahan (opsional)
├── README.md                      # dokumentasi ini
└── keuangan.db                    # database (otomatis dibuat saat dijalankan)
```

**Alur MVC:** View menampilkan UI dan meneruskan aksi user ke Controller → Controller
memvalidasi & memanggil Model → Model mengolah data di database → Controller
memperbarui kembali tampilan di View.

## 🛠️ Teknologi
- Python 3
- Tkinter & ttk (antarmuka)
- SQLite3 (database)
- Matplotlib (grafik, opsional)
