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

**Catatan akademik/keamanan:** implementasi ini dibuat untuk demonstrasi konsep Stream XOR, bukan pengganti algoritma kriptografi teruji untuk produksi. Jangan gunakan rancangan kriptografi buatan sendiri untuk melindungi data penting. Untuk aplikasi nyata, gunakan library/algoritma AEAD yang teruji seperti AES-GCM atau ChaCha20-Poly1305. Jangan pernah menggunakan ulang nonce dengan key yang sama pada stream cipher.

## 3. Struktur proyek
```text
crud_stream_xor/
├── app.py
├── schema.sql
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## 4. Persiapan database
Jalankan MySQL, lalu import file SQL:

```bash
mysql -u root -p < schema.sql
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
2. **Read:** data tampil kembali setelah aplikasi mengambil ciphertext dari MySQL dan mendekripsinya.
3. **Update:** ubah nilai pada kolom di tabel, lalu klik Update. Nilai baru dienkripsi dengan nonce baru.
4. **Delete:** klik Delete dan konfirmasi penghapusan.

## 7. Membuktikan data tersimpan terenkripsi
Jalankan query berikut di MySQL:
```sql
USE crud_stream_xor;
SELECT id, HEX(name_nonce), HEX(name_cipher), HEX(name_tag)
FROM contacts;
```
Kolom `name_cipher` akan terlihat sebagai byte ciphertext, bukan teks nama asli. Aplikasi hanya menampilkan plaintext setelah tag valid dan proses dekripsi berhasil.

## 8. Membuat dump database
File `schema.sql` adalah dump struktur tabel untuk instalasi awal. Untuk membuat dump database beserta data yang sudah tersimpan:
```bash
mysqldump -u root -p crud_stream_xor > crud_stream_xor_dump.sql
```
Dump berisi ciphertext. Simpan backup key `XOR_KEY` secara aman dan terpisah. Jika key hilang, data tidak dapat didekripsi; jika key bocor, pihak lain dapat membaca data.

## 9. Mengunggah ke GitHub / GitLab
Buat repository kosong, lalu dari direktori proyek jalankan:
```bash
git init
git add .
git commit -m "Initial CRUD Stream XOR application"
git branch -M main
git remote add origin https://github.com/USERNAME/crud-stream-xor.git
git push -u origin main
```
Ganti URL remote sesuai repository GitHub/GitLab Anda. Jangan pernah mengunggah `.env`, password database, atau key asli. `.gitignore` sudah mengecualikan `.env`.

## 10. Batasan
- Ini simulasi pembelajaran, belum dilengkapi autentikasi pengguna, CSRF protection, rate limiting, dan deployment production.
- Jangan mengubah atau menghilangkan key setelah data tersimpan. Semua data lama membutuhkan key yang sama untuk didekripsi.
- Backup database dan backup key harus dikelola secara terpisah.
