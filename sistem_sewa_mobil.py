
import csv
from collections import deque

# File CSV
MOBIL_FILE = "mobil.csv"
TRANSAKSI_FILE = "transaksi.csv"

# Queue untuk antrian
antrian = deque()

# ================= CRUD MOBIL =================
def tambah_mobil():
    id_mobil = input("ID Mobil: ")
    nama = input("Nama Mobil: ")
    harga = input("Harga per hari: ")
    status = "tersedia"

    with open(MOBIL_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([id_mobil, nama, harga, status])

def lihat_mobil():
    with open(MOBIL_FILE, mode="r") as file:
        reader = csv.reader(file)
        data = list(reader)

    # Sorting berdasarkan harga
    data.sort(key=lambda x: int(x[2]))

    for row in data:
        print(row)

def cari_mobil(id_mobil):
    with open(MOBIL_FILE, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == id_mobil:
                return row
    return None

def update_mobil():
    id_mobil = input("Masukkan ID Mobil: ")
    rows = []

    with open(MOBIL_FILE, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == id_mobil:
                row[1] = input("Nama baru: ")
                row[2] = input("Harga baru: ")
            rows.append(row)

    with open(MOBIL_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

def hapus_mobil():
    id_mobil = input("Masukkan ID Mobil: ")
    rows = []

    with open(MOBIL_FILE, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] != id_mobil:
                rows.append(row)

    with open(MOBIL_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

# ================= TRANSAKSI =================
def sewa_mobil():
    nama = input("Nama Penyewa: ")
    id_mobil = input("ID Mobil: ")
    hari = int(input("Lama sewa (hari): "))

    mobil = cari_mobil(id_mobil)
    if mobil and mobil[3] == "tersedia":
        antrian.append((nama, id_mobil, hari))

        with open(TRANSAKSI_FILE, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([nama, id_mobil, hari, "dipinjam"])

        print("Mobil berhasil disewa!")
    else:
        print("Mobil tidak tersedia!")

def kembalikan_mobil():
    if not antrian:
        print("Tidak ada antrian!")
        return

    data = antrian.popleft()
    nama, id_mobil, hari = data

    lama = int(input("Masukkan lama pemakaian aktual: "))
    denda = 0

    if lama > hari:
        denda = (lama - hari) * 50000

    print(f"Denda: {denda}")

# ================= MENU =================
def menu():
    while True:
        print("\n=== SISTEM SEWA MOBIL ===")
        print("1. Tambah Mobil")
        print("2. Lihat Mobil")
        print("3. Update Mobil")
        print("4. Hapus Mobil")
        print("5. Sewa Mobil")
        print("6. Kembalikan Mobil")
        print("7. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_mobil()
        elif pilih == "2":
            lihat_mobil()
        elif pilih == "3":
            update_mobil()
        elif pilih == "4":
            hapus_mobil()
        elif pilih == "5":
            sewa_mobil()
        elif pilih == "6":
            kembalikan_mobil()
        elif pilih == "7":
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    menu()
