from db_config import get_connection

try:
    conn = get_connection()

    if conn.is_connected():
        print("Koneksi database berhasil")

    conn.close()

except Exception as e:
    print("Koneksi gagal:", e)