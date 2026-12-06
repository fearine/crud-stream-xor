import os
import hmac
import hashlib
import secrets
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-development-secret")

# Key harus berupa 64 karakter hex = 32 byte.
KEY_HEX = os.getenv("XOR_KEY", "")
try:
    MASTER_KEY = bytes.fromhex(KEY_HEX)
except ValueError:
    MASTER_KEY = b""

if len(MASTER_KEY) != 32:
    raise RuntimeError("XOR_KEY wajib diisi dengan 64 karakter hex (32 byte).")


def xor_bytes(data: bytes, key: bytes) -> bytes:
    """XOR dua byte string dengan panjang sama."""
    return bytes(a ^ b for a, b in zip(data, key))


def keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    """
    Membuat keystream dengan HMAC-SHA256.
    Setiap blok dihitung dari nonce dan counter agar tidak mengulang blok.
    """
    output = bytearray()
    counter = 0
    while len(output) < length:
        block = hmac.new(
            key, nonce + counter.to_bytes(8, "big"), hashlib.sha256
        ).digest()
        output.extend(block)
        counter += 1
    return bytes(output[:length])


def encrypt_text(plaintext: str):
    """Menghasilkan nonce, ciphertext, dan tag autentikasi."""
    nonce = secrets.token_bytes(16)  # nonce baru untuk setiap enkripsi
    raw = plaintext.encode("utf-8")
    stream = keystream(MASTER_KEY, nonce, len(raw))
    ciphertext = xor_bytes(raw, stream)
    tag = hmac.new(
        MASTER_KEY, b"auth" + nonce + ciphertext, hashlib.sha256
    ).digest()
    return nonce, ciphertext, tag


def decrypt_text(nonce: bytes, ciphertext: bytes, tag: bytes) -> str:
    """Validasi tag terlebih dahulu, lalu XOR untuk memperoleh plaintext."""
    expected_tag = hmac.new(
        MASTER_KEY, b"auth" + nonce + ciphertext, hashlib.sha256
    ).digest()
    if not hmac.compare_digest(expected_tag, tag):
        raise ValueError("Data gagal diverifikasi atau telah dimodifikasi.")
    stream = keystream(MASTER_KEY, nonce, len(ciphertext))
    plaintext = xor_bytes(ciphertext, stream)
    return plaintext.decode("utf-8")


def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "crud_stream_xor"),
    )


def row_to_dict(row):
    # row: id, name_nonce, name_cipher, name_tag, email_nonce, email_cipher,
    # email_tag, phone_nonce, phone_cipher, phone_tag
    # Nilai kriptografi disiapkan dalam format HEX agar mudah dibaca di halaman web.
    return {
        "id": row[0],
        "name": decrypt_text(row[1], row[2], row[3]),
        "email": decrypt_text(row[4], row[5], row[6]),
        "phone": decrypt_text(row[7], row[8], row[9]),
        "crypto": {
            "name": {
                "nonce": row[1].hex().upper(),
                "ciphertext": row[2].hex().upper(),
                "tag": row[3].hex().upper(),
            },
            "email": {
                "nonce": row[4].hex().upper(),
                "ciphertext": row[5].hex().upper(),
                "tag": row[6].hex().upper(),
            },
            "phone": {
                "nonce": row[7].hex().upper(),
                "ciphertext": row[8].hex().upper(),
                "tag": row[9].hex().upper(),
            },
        },
    }


@app.route("/")
def index():
    conn = None
    records = []
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            SELECT id,
                   name_nonce, name_cipher, name_tag,
                   email_nonce, email_cipher, email_tag,
                   phone_nonce, phone_cipher, phone_tag
            FROM contacts ORDER BY id DESC
        """)
        for row in cur.fetchall():
            records.append(row_to_dict(row))
        cur.close()
    except (Error, ValueError, UnicodeDecodeError) as exc:
        flash(f"Gagal membaca data: {exc}", "error")
    finally:
        if conn and conn.is_connected():
            conn.close()
    return render_template("index.html", records=records)


@app.route("/create", methods=["POST"])
def create():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    if not all([name, email, phone]):
        flash("Semua kolom wajib diisi.", "error")
        return redirect(url_for("index"))

    values = []
    for value in (name, email, phone):
        values.extend(encrypt_text(value))

    conn = None
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO contacts
            (name_nonce, name_cipher, name_tag,
             email_nonce, email_cipher, email_tag,
             phone_nonce, phone_cipher, phone_tag)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, values)
        conn.commit()
        cur.close()
        flash("Data berhasil ditambahkan dan dienkripsi.", "success")
    except Error as exc:
        flash(f"Gagal menambahkan data: {exc}", "error")
    finally:
        if conn and conn.is_connected():
            conn.close()
    return redirect(url_for("index"))


@app.route("/update/<int:record_id>", methods=["POST"])
def update(record_id):
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    if not all([name, email, phone]):
        flash("Semua kolom wajib diisi.", "error")
        return redirect(url_for("index"))

    values = []
    for value in (name, email, phone):
        values.extend(encrypt_text(value))
    values.append(record_id)

    conn = None
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            UPDATE contacts SET
              name_nonce=%s, name_cipher=%s, name_tag=%s,
              email_nonce=%s, email_cipher=%s, email_tag=%s,
              phone_nonce=%s, phone_cipher=%s, phone_tag=%s
            WHERE id=%s
        """, values)
        conn.commit()
        if cur.rowcount == 0:
            flash("Data tidak ditemukan atau tidak ada perubahan.", "error")
        else:
            flash("Data berhasil diperbarui dan dienkripsi ulang.", "success")
        cur.close()
    except Error as exc:
        flash(f"Gagal memperbarui data: {exc}", "error")
    finally:
        if conn and conn.is_connected():
            conn.close()
    return redirect(url_for("index"))


@app.route("/delete/<int:record_id>", methods=["POST"])
def delete(record_id):
    conn = None
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM contacts WHERE id=%s", (record_id,))
        conn.commit()
        flash("Data berhasil dihapus." if cur.rowcount else "Data tidak ditemukan.", "success")
        cur.close()
    except Error as exc:
        flash(f"Gagal menghapus data: {exc}", "error")
    finally:
        if conn and conn.is_connected():
            conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
