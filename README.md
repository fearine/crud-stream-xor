# Aplikasi CRUD MySQL dengan Kriptografi Simetris Stream XOR

Aplikasi web sederhana berbasis Python Flask dan MySQL untuk simulasi Create, Read, Update, Delete (CRUD). Kolom nama, email, dan nomor telepon dienkripsi sebelum disimpan ke database.

## 1. Teknologi
- Python 3.10+
- Flask
- MySQL 8.x / MariaDB
- mysql-connector-python

## 2. Konsep Stream XOR
Aplikasi membuat keystream menggunakan HMAC-SHA256 dari gabungan `nonce` dan counter. Plaintext diubah menjadi byte UTF-8, lalu setiap byte di-XOR dengan byte keystream:

`ciphertext = plaintext XOR keystream`

Dekripsi menggunakan operasi yang sama:

`plaintext = ciphertext XOR keystream`

Karena XOR merupakan operasi invers dirinya sendiri, XOR dua kali dengan keystream yang sama akan mengembalikan plaintext. Nonce acak 16 byte dibuat baru untuk setiap nilai yang dienkripsi. Tag HMAC-SHA256 juga disimpan untuk memeriksa integritas ciphertext sebelum dekripsi.

## 3. Struktur proyek
```text
crud_stream_xor/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── database/
│   └── crud_stream_xor_dump.sql
├── templates/
│   └── index.html
└── static/
    └── style.css
└── screenshot/
    ├── hapus_data.jpg
    ├── tambah_data.jpg
    ├── tampil_chipertext1.jpg
    └── update_data.jpg

```

## 4. Persiapan database
Jalankan MySQL, lalu import file SQL:

```bash
mysql -u root -p < crud_stream_xor_dump.sql
```

Jika memakai user database selain `root`, buat database user dan berikan hak akses yang sesuai.

## 5. Menjalankan aplikasi

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Buat key acak 32 byte (64 karakter hex):
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Salin hasilnya ke nilai `XOR_KEY` di file `.env`. Isi `DB_USER`, `DB_PASSWORD`, dan konfigurasi database sesuai MySQL lokal.

Jalankan:
```bash
python app.py
```

Buka browser ke http://127.0.0.1:5000.

### Windows PowerShell
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py -c "import secrets; print(secrets.token_hex(32))"
```
Masukkan hasil key ke `.env`, sesuaikan kredensial MySQL, kemudian:
```powershell
py app.py
```

## 6. Cara menguji CRUD
1. **Create:** isi nama, email, dan nomor telepon lalu klik Simpan.
![CREATE](screenshot/tambah_data.jpg)
2. **Read:** data tampil kembali setelah aplikasi mengambil ciphertext dari MySQL dan mendekripsinya.
![Ciphertext](./screenshot/tampil_ciphertext1.jpg)
3. **Update:** ubah nilai pada kolom di tabel, lalu klik Update. Nilai baru dienkripsi dengan nonce baru.
![UPDATE](screenshot/update_data.jpg)
4. **Delete:** klik Delete dan konfirmasi penghapusan.
![DELETE](screenshot/hapus_data.jpg)

Pada halaman aplikasi, klik tombol **Lihat Ciphertext** pada baris kontak untuk menampilkan nilai `nonce`, `ciphertext`, dan `HMAC tag` dari masing-masing kolom nama, email, dan telepon dalam format hexadecimal (HEX). Tombol **Sembunyikan Ciphertext** akan menutup kembali detail tersebut.
