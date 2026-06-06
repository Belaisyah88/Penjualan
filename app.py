import tkinter as tk
from tkinter import ttk, messagebox
from db_config import get_connection

# ==================================================
# WINDOW UTAMA
# ==================================================
root = tk.Tk()
root.title("Sistem Informasi Barang")
root.geometry("1100x650")
root.configure(bg="#f2f2f2")

# ==================================================
# HEADER
# ==================================================
judul = tk.Label(
    root,
    text="SISTEM INFORMASI PENGELOLAAN BARANG",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2",
    fg="#2c3e50"
)
judul.pack(pady=10)

# ==================================================
# CLEAR FRAME
# ==================================================
def clear_frame():
    for w in root.winfo_children():
        if w != judul:
            w.destroy()

# ==================================================
# BACK BUTTON
# ==================================================
def back_button():
    tk.Button(
        root,
        text="⬅ Kembali ke Menu",
        bg="#e74c3c",
        fg="white",
        font=("Arial", 10, "bold"),
        command=show_menu,
        padx=10
    ).pack(pady=5)

# ==================================================
# MENU UTAMA
# ==================================================
def show_menu():
    clear_frame()

    menu_frame = tk.Frame(root, bg="#f2f2f2")
    menu_frame.pack(pady=50)

    tk.Label(menu_frame,
             text="MENU UTAMA",
             font=("Arial", 16, "bold"),
             bg="#f2f2f2").pack(pady=20)

    tk.Button(menu_frame, text="Master Barang",
              width=25, bg="#3498db", fg="white",
              command=form_barang).pack(pady=5)

    tk.Button(menu_frame, text="Barang Masuk",
              width=25, bg="#27ae60", fg="white",
              command=barang_masuk).pack(pady=5)

    tk.Button(menu_frame, text="Barang Keluar",
              width=25, bg="#f39c12", fg="white",
              command=barang_keluar).pack(pady=5)

    tk.Button(menu_frame, text="Keluar",
              width=25, bg="#c0392b", fg="white",
              command=root.quit).pack(pady=5)

# ==================================================
# ================= MASTER BARANG ==================
# ==================================================
def form_barang():
    clear_frame()

    frame = tk.Frame(root, bg="white", padx=10, pady=10)
    frame.pack(pady=10)

    tk.Label(frame, text="FORM BARANG",
             font=("Arial", 14, "bold"),
             bg="white").grid(row=0, column=0, columnspan=2, pady=10)

    tk.Label(frame, text="Kode Barang", bg="white").grid(row=1, column=0, sticky="w")
    tk.Label(frame, text="Nama Barang", bg="white").grid(row=2, column=0, sticky="w")
    tk.Label(frame, text="Kategori", bg="white").grid(row=3, column=0, sticky="w")
    tk.Label(frame, text="Stok", bg="white").grid(row=4, column=0, sticky="w")
    tk.Label(frame, text="Harga Beli", bg="white").grid(row=5, column=0, sticky="w")
    tk.Label(frame, text="Harga Jual", bg="white").grid(row=6, column=0, sticky="w")

    kode = tk.Entry(frame, width=30)
    nama = tk.Entry(frame, width=30)
    kat = tk.Entry(frame, width=30)
    stok = tk.Entry(frame, width=30)
    beli = tk.Entry(frame, width=30)
    jual = tk.Entry(frame, width=30)

    kode.grid(row=1, column=1, pady=2)
    nama.grid(row=2, column=1, pady=2)
    kat.grid(row=3, column=1, pady=2)
    stok.grid(row=4, column=1, pady=2)
    beli.grid(row=5, column=1, pady=2)
    jual.grid(row=6, column=1, pady=2)

    tree = ttk.Treeview(
        root,
        columns=("kode", "nama", "kategori", "stok", "beli", "jual"),
        show="headings"
    )

    tree.heading("kode", text="Kode Barang")
    tree.heading("nama", text="Nama Barang")
    tree.heading("kategori", text="Kategori")
    tree.heading("stok", text="Stok")
    tree.heading("beli", text="Harga Beli")
    tree.heading("jual", text="Harga Jual")

    tree.column("kode", width=100)
    tree.column("nama", width=220)
    tree.column("kategori", width=120)
    tree.column("stok", width=80)
    tree.column("beli", width=120)
    tree.column("jual", width=120)

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def clear_entry():
        kode.delete(0, tk.END)
        nama.delete(0, tk.END)
        kat.delete(0, tk.END)
        stok.delete(0, tk.END)
        beli.delete(0, tk.END)
        jual.delete(0, tk.END)

    def load():
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT kode_barang,
                   nama_barang,
                   kategori,
                   stok,
                   harga_beli,
                   harga_jual
            FROM tbbarang
        """)

        tree.delete(*tree.get_children())

        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)

        conn.close()

    def pilih_data(event):
        selected = tree.focus()

        if not selected:
            return

        data = tree.item(selected)["values"]

        clear_entry()

        kode.insert(0, data[0])
        nama.insert(0, data[1])
        kat.insert(0, data[2])
        stok.insert(0, data[3])
        beli.insert(0, data[4])
        jual.insert(0, data[5])

    tree.bind("<<TreeviewSelect>>", pilih_data)

    def simpan():
        if kode.get() == "" or nama.get() == "":
            messagebox.showwarning("Peringatan", "Data belum lengkap")
            return

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                INSERT INTO tbbarang
                (kode_barang,nama_barang,kategori,stok,harga_beli,harga_jual)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (
                kode.get(),
                nama.get(),
                kat.get(),
                stok.get(),
                beli.get(),
                jual.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo("Sukses", "Data berhasil disimpan")

            clear_entry()
            load()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update():
        if kode.get() == "":
            messagebox.showwarning("Peringatan", "Pilih data terlebih dahulu")
            return

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                UPDATE tbbarang
                SET nama_barang=%s,
                    kategori=%s,
                    stok=%s,
                    harga_beli=%s,
                    harga_jual=%s
                WHERE kode_barang=%s
            """, (
                nama.get(),
                kat.get(),
                stok.get(),
                beli.get(),
                jual.get(),
                kode.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo("Sukses", "Data berhasil diupdate")

            clear_entry()
            load()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def hapus():
        selected = tree.focus()

        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus")
            return

        data = tree.item(selected)["values"]

        jawab = messagebox.askyesno(
            "Konfirmasi",
            f"Hapus barang {data[1]} ?"
        )

        if not jawab:
            return

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute(
                "DELETE FROM tbbarang WHERE kode_barang=%s",
                (data[0],)
            )

            conn.commit()
            conn.close()

            messagebox.showinfo("Sukses", "Data berhasil dihapus")

            clear_entry()
            load()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    btn = tk.Frame(root, bg="#f2f2f2")
    btn.pack(pady=5)

    tk.Button(btn, text="Simpan",
              bg="#2ecc71",
              fg="white",
              width=12,
              command=simpan).grid(row=0, column=0, padx=5)

    tk.Button(btn, text="Update",
              bg="#f39c12",
              fg="white",
              width=12,
              command=update).grid(row=0, column=1, padx=5)

    tk.Button(btn, text="Hapus",
              bg="#e74c3c",
              fg="white",
              width=12,
              command=hapus).grid(row=0, column=2, padx=5)

    load()
    back_button()

    # ==================================================
# BARANG MASUK
# ==================================================
def barang_masuk():
    clear_frame()

    frame = tk.Frame(root, bg="white", padx=10, pady=10)
    frame.pack(pady=10)

    tk.Label(frame, text="BARANG MASUK",
             font=("Arial", 14, "bold"),
             bg="white").grid(row=0, column=0, columnspan=2)

    tk.Label(frame, text="Kode Barang").grid(row=1, column=0)
    tk.Label(frame, text="Tanggal").grid(row=2, column=0)
    tk.Label(frame, text="Jumlah").grid(row=3, column=0)

    kode = tk.Entry(frame)
    kode.grid(row=1, column=1)

    tgl = tk.Entry(frame)
    tgl.grid(row=2, column=1)

    jml = tk.Entry(frame)
    jml.grid(row=3, column=1)

    tree = ttk.Treeview(
        root,
        columns=("id", "kode", "tanggal", "jumlah"),
        show="headings"
    )

    tree.heading("id", text="ID")
    tree.heading("kode", text="Kode Barang")
    tree.heading("tanggal", text="Tanggal")
    tree.heading("jumlah", text="Jumlah")

    tree.pack(fill="both", expand=True)

    def load():
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT id_masuk,kode_barang,tanggal,jumlah
            FROM tbbarangmasuk
        """)

        tree.delete(*tree.get_children())

        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)

        conn.close()

    def simpan():
        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                INSERT INTO tbbarangmasuk
                (kode_barang,tanggal,jumlah)
                VALUES (%s,%s,%s)
            """, (
                kode.get(),
                tgl.get(),
                jml.get()
            ))

            cur.execute("""
                UPDATE tbbarang
                SET stok = stok + %s
                WHERE kode_barang=%s
            """, (
                jml.get(),
                kode.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Sukses",
                "Barang masuk berhasil disimpan"
            )

            load()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(
        frame,
        text="Simpan",
        bg="#27ae60",
        fg="white",
        command=simpan
    ).grid(row=4, column=0, columnspan=2, pady=5)

    load()
    back_button()


# ==================================================
# BARANG KELUAR
# ==================================================
def barang_keluar():
    clear_frame()

    frame = tk.Frame(root, bg="white", padx=10, pady=10)
    frame.pack(pady=10)

    tk.Label(frame, text="BARANG KELUAR",
             font=("Arial", 14, "bold"),
             bg="white").grid(row=0, column=0, columnspan=2)

    tk.Label(frame, text="Kode Barang").grid(row=1, column=0)
    tk.Label(frame, text="Tanggal").grid(row=2, column=0)
    tk.Label(frame, text="Jumlah").grid(row=3, column=0)

    kode = tk.Entry(frame)
    kode.grid(row=1, column=1)

    tgl = tk.Entry(frame)
    tgl.grid(row=2, column=1)

    jml = tk.Entry(frame)
    jml.grid(row=3, column=1)

    tree = ttk.Treeview(
        root,
        columns=("id", "kode", "tanggal", "jumlah"),
        show="headings"
    )

    tree.heading("id", text="ID")
    tree.heading("kode", text="Kode Barang")
    tree.heading("tanggal", text="Tanggal")
    tree.heading("jumlah", text="Jumlah")

    tree.pack(fill="both", expand=True)

    def load():
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT id_keluar,kode_barang,tanggal,jumlah
            FROM tbbarangkeluar
        """)

        tree.delete(*tree.get_children())

        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)

        conn.close()

    def simpan():
        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute(
                "SELECT stok FROM tbbarang WHERE kode_barang=%s",
                (kode.get(),)
            )

            hasil = cur.fetchone()

            if not hasil:
                messagebox.showerror(
                    "Error",
                    "Kode barang tidak ditemukan"
                )
                conn.close()
                return

            stok = int(hasil[0])

            if int(jml.get()) > stok:
                messagebox.showerror(
                    "Error",
                    "Stok tidak mencukupi"
                )
                conn.close()
                return

            cur.execute("""
                INSERT INTO tbbarangkeluar
                (kode_barang,tanggal,jumlah)
                VALUES (%s,%s,%s)
            """, (
                kode.get(),
                tgl.get(),
                jml.get()
            ))

            cur.execute("""
                UPDATE tbbarang
                SET stok = stok - %s
                WHERE kode_barang=%s
            """, (
                jml.get(),
                kode.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo(
                "Sukses",
                "Barang keluar berhasil disimpan"
            )

            load()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(
        frame,
        text="Simpan",
        bg="#f39c12",
        fg="white",
        command=simpan
    ).grid(row=4, column=0, columnspan=2, pady=5)

    load()
    back_button()

    # ==================================================
# LOGIN
# ==================================================
USERNAME = "admin"
PASSWORD = "12345"

def login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == USERNAME and password == PASSWORD:
        login_frame.destroy()
        show_menu()
    else:
        messagebox.showerror(
            "Login Gagal",
            "Username atau Password Salah!"
        )

# ==================================================
# HALAMAN LOGIN
# ==================================================
login_frame = tk.Frame(root, bg="#f2f2f2")
login_frame.pack(pady=80)

tk.Label(
    login_frame,
    text="LOGIN SISTEM INFORMASI BARANG",
    font=("Arial", 16, "bold"),
    bg="#f2f2f2",
    fg="#2c3e50"
).grid(row=0, column=0, columnspan=2, pady=15)

tk.Label(
    login_frame,
    text="Username",
    bg="#f2f2f2",
    font=("Arial", 11)
).grid(row=1, column=0, padx=10, pady=5, sticky="w")

entry_user = tk.Entry(login_frame, width=25)
entry_user.grid(row=1, column=1, pady=5)

tk.Label(
    login_frame,
    text="Password",
    bg="#f2f2f2",
    font=("Arial", 11)
).grid(row=2, column=0, padx=10, pady=5, sticky="w")

entry_pass = tk.Entry(
    login_frame,
    width=25,
    show="*"
)
entry_pass.grid(row=2, column=1, pady=5)

tk.Button(
    login_frame,
    text="LOGIN",
    bg="#3498db",
    fg="white",
    width=20,
    font=("Arial", 10, "bold"),
    command=login
).grid(row=3, column=0, columnspan=2, pady=15)

root.mainloop()