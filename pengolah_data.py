
import os
from datetime import datetime

# Program Pembayaran WiFi

def garis():
    print("=" * 45)

def menu():
    garis()
    print("       PROGRAM PEMBAYARAN WIFI")
    garis()
    print("1. Paket WiFi 10 Mbps - Rp150.000")
    print("2. Paket WiFi 20 Mbps - Rp200.000")
    print("3. Paket WiFi 30 Mbps - Rp250.000")
    print("4. Paket WiFi 50 Mbps - Rp350.000")
    garis()

def pembayaran():
    print("\n=== DATA PELANGGAN ===")

    nama = input("Nama pelanggan       : ")
    id_pelanggan = input("ID pelanggan         : ")
    alamat = input("Alamat               : ")
    no_hp = input("Nomor HP             : ")

    menu()

    try:
        pilihan = int(input("Pilih paket WiFi (1-4): "))

        if pilihan == 1:
            paket = "10 Mbps"
            harga = 150000
        elif pilihan == 2:
            paket = "20 Mbps"
            harga = 200000
        elif pilihan == 3:
            paket = "30 Mbps"
            harga = 250000
        elif pilihan == 4:
            paket = "50 Mbps"
            harga = 350000
        else:
            print("Pilihan paket tidak tersedia!")
            return

        biaya_admin = 5000
        total = harga + biaya_admin

        print("\n=== PEMBAYARAN ===")
        print("Nama pelanggan :", nama)
        print("ID pelanggan   :", id_pelanggan)
        print("Paket WiFi     :", paket)
        print("Harga paket    : Rp", format(harga, ","))
        print("Biaya admin    : Rp", format(biaya_admin, ","))
        print("-" * 35)
        print("Total bayar    : Rp", format(total, ","))

        bayar = int(input("\nMasukkan uang pembayaran: Rp "))

        if bayar >= total:
            kembalian = bayar - total
            status = "LUNAS"
        else:
            kembalian = 0
            status = "BELUM LUNAS"

        garis()
        print("          STRUK PEMBAYARAN WIFI")
        garis()
        print("Tanggal        :", datetime.now().strftime("%d-%m-%Y %H:%M"))
        print("Nama           :", nama)
        print("ID pelanggan  :", id_pelanggan)
        print("Alamat         :", alamat)
        print("No HP          :", no_hp)
        print("Paket          :", paket)
        print("Total          : Rp", format(total, ","))
        print("Dibayar        : Rp", format(bayar, ","))
        print("Kembalian      : Rp", format(kembalian, ","))
        print("Status         :", status)
        garis()
        print("       TERIMA KASIH TELAH MEMBAYAR")
        garis()

    except ValueError:
        print("Input harus berupa angka!")

# Program utama
while True:
    pembayaran()

    ulang = input("\nApakah ingin melakukan pembayaran lagi? (y/n): ")

    if ulang.lower() != "y":
        print("\nProgram pembayaran WiFi selesai.")
        break


import os
from datetime import datetime
import random

data_komplain = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM KOMPLAIN WIFI TROUBLE")
    garis()
    print("1. Buat Komplain WiFi")
    print("2. Lihat Data Komplain")
    print("3. Cek Status Komplain")
    print("4. Keluar")
    garis()

def buat_komplain():
    print("\n=== FORM KOMPLAIN PELANGGAN ===")

    nama = input("Nama pelanggan       : ")
    id_pelanggan = input("ID pelanggan         : ")
    no_hp = input("Nomor HP             : ")
    alamat = input("Alamat               : ")

    print("\nJenis Gangguan WiFi")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem/router bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("\nPilih jenis gangguan (1-6): "))

        jenis_gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem/router bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in jenis_gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        nomor_tiket = "TKT" + str(random.randint(10000, 99999))

        komplain = {
            "tiket": nomor_tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": jenis_gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        }

        data_komplain.append(komplain)

        print("\n=== LAPORAN KOMPLAIN BERHASIL DIBUAT ===")
        garis()
        print("Nomor Tiket  :", nomor_tiket)
        print("Nama         :", nama)
        print("ID Pelanggan :", id_pelanggan)
        print("Gangguan     :", jenis_gangguan[pilihan])
        print("Detail       :", detail)
        print("Tanggal      :", komplain["tanggal"])
        print("Status       :", komplain["status"])
        garis()
        print("Komplain berhasil dicatat!")
        print("Silakan tunggu tindak lanjut operator.")

    except ValueError:
        print("Input pilihan harus berupa angka!")

def lihat_komplain():
    print("\n=== DATA KOMPLAIN PELANGGAN ===")

    if not data_komplain:
        print("Belum ada data komplain.")
        return

    for data in data_komplain:
        garis()
        print("Nomor Tiket :", data["tiket"])
        print("Nama        :", data["nama"])
        print("ID          :", data["id"])
        print("Gangguan    :", data["gangguan"])
        print("Tanggal     :", data["tanggal"])
        print("Status      :", data["status"])

def cek_status():
    print("\n=== CEK STATUS KOMPLAIN ===")

    tiket = input("Masukkan nomor tiket: ")

    for data in data_komplain:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Gangguan    :", data["gangguan"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-4): "))

            if pilihan == 1:
                buat_komplain()
            elif pilihan == 2:
                lihat_komplain()
            elif pilihan == 3:
                cek_status()
            elif pilihan == 4:
                print("Terima kasih telah menggunakan sistem.")
                break
            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")

if __name__ == "__main__":
    main()


import os
import random
from datetime import datetime

data_komplain = []
data_pemasangan = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM LAYANAN INTERNET WIFI")
    garis()
    print("1. Komplain WiFi Trouble")
    print("2. Permintaan Pemasangan WiFi")
    print("3. Lihat Data Komplain")
    print("4. Lihat Data Pemasangan")
    print("5. Cek Status Layanan")
    print("6. Keluar")
    garis()

# ==============================
# FITUR KOMPLAIN WIFI
# ==============================

def buat_komplain():
    print("\n=== FORM KOMPLAIN WIFI ===")

    nama = input("Nama pelanggan : ")
    id_pelanggan = input("ID pelanggan   : ")
    no_hp = input("Nomor HP       : ")
    alamat = input("Alamat         : ")

    print("\nJenis Gangguan:")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("Pilih gangguan: "))

        gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        tiket = "KMP" + str(random.randint(10000, 99999))

        data_komplain.append({
            "tiket": tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        })

        print("\nKomplain berhasil dicatat!")
        print("Nomor tiket:", tiket)

    except ValueError:
        print("Masukkan angka yang benar!")

# ==============================
# FITUR PEMASANGAN WIFI
# ==============================

def pemasangan_wifi():
    print("\n=== FORM PERMINTAAN PEMASANGAN WIFI ===")

    nama = input("Nama pemohon       : ")
    no_hp = input("Nomor HP           : ")
    alamat = input("Alamat pemasangan  : ")
    patokan = input("Patokan lokasi     : ")

    print("\nPilih Paket WiFi:")
    print("1. Paket 10 Mbps - Rp150.000/bulan")
    print("2. Paket 20 Mbps - Rp200.000/bulan")
    print("3. Paket 30 Mbps - Rp250.000/bulan")
    print("4. Paket 50 Mbps - Rp350.000/bulan")

    try:
        pilihan = int(input("Pilih paket (1-4): "))

        paket_wifi = {
            1: ("10 Mbps", 150000),
            2: ("20 Mbps", 200000),
            3: ("30 Mbps", 250000),
            4: ("50 Mbps", 350000)
        }

        if pilihan not in paket_wifi:
            print("Paket tidak tersedia!")
            return

        paket, harga = paket_wifi[pilihan]

        tiket = "PSG" + str(random.randint(10000, 99999))

        data_pemasangan.append({
            "tiket": tiket,
            "nama": nama,
            "hp": no_hp,
            "alamat": alamat,
            "patokan": patokan,
            "paket": paket,
            "harga": harga,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu survei lokasi"
        })

        garis()
        print("PERMINTAAN PEMASANGAN BERHASIL!")
        garis()
        print("Nomor Tiket :", tiket)
        print("Nama        :", nama)
        print("No HP       :", no_hp)
        print("Alamat      :", alamat)
        print("Patokan     :", patokan)
        print("Paket       :", paket)
        print("Biaya       : Rp", format(harga, ","))
        print("Status      : Menunggu survei lokasi")
        garis()
        print("Operator akan menghubungi Anda.")

    except ValueError:
        print("Input harus berupa angka!")

# ==============================
# LIHAT DATA KOMPLAIN
# ==============================

def lihat_komplain():
    print("\n=== DATA KOMPLAIN ===")

    if not data_komplain:
        print("Belum ada komplain.")
        return

    for data in data_komplain:
        garis()
        print("Tiket    :", data["tiket"])
        print("Nama     :", data["nama"])
        print("Gangguan :", data["gangguan"])
        print("Status   :", data["status"])

# ==============================
# LIHAT DATA PEMASANGAN
# ==============================

def lihat_pemasangan():
    print("\n=== DATA PEMASANGAN WIFI ===")

    if not data_pemasangan:
        print("Belum ada permintaan pemasangan.")
        return

    for data in data_pemasangan:
        garis()
        print("Tiket  :", data["tiket"])
        print("Nama   :", data["nama"])
        print("Alamat :", data["alamat"])
        print("Paket  :", data["paket"])
        print("Status :", data["status"])

# ==============================
# CEK STATUS LAYANAN
# ==============================

def cek_status():
    print("\n=== CEK STATUS LAYANAN ===")

    tiket = input("Masukkan nomor tiket: ")

    semua_data = data_komplain + data_pemasangan

    for data in semua_data:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

# ==============================
# PROGRAM UTAMA
# ==============================

def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-6): "))

            if pilihan == 1:
                buat_komplain()

            elif pilihan == 2:
                pemasangan_wifi()

            elif pilihan == 3:
                lihat_komplain()

            elif pilihan == 4:
                lihat_pemasangan()

            elif pilihan == 5:
                cek_status()

            elif pilihan == 6:
                print("Terima kasih telah menggunakan layanan WiFi.")
                break

            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")


import os
import random
from datetime import datetime

data_komplain = []
data_pemasangan = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM LAYANAN INTERNET WIFI")
    garis()
    print("1. Komplain WiFi Trouble")
    print("2. Permintaan Pemasangan WiFi")
    print("3. Lihat Data Komplain")
    print("4. Lihat Data Pemasangan")
    print("5. Cek Status Layanan")
    print("6. Keluar")
    garis()

# ==============================
# FITUR KOMPLAIN WIFI
# ==============================

def buat_komplain():
    print("\n=== FORM KOMPLAIN WIFI ===")

    nama = input("Nama pelanggan : ")
    id_pelanggan = input("ID pelanggan   : ")
    no_hp = input("Nomor HP       : ")
    alamat = input("Alamat         : ")

    print("\nJenis Gangguan:")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("Pilih gangguan: "))

        gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        tiket = "KMP" + str(random.randint(10000, 99999))

        data_komplain.append({
            "tiket": tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        })

        print("\nKomplain berhasil dicatat!")
        print("Nomor tiket:", tiket)

    except ValueError:
        print("Masukkan angka yang benar!")

# ==============================
# FITUR PEMASANGAN WIFI
# ==============================

def pemasangan_wifi():
    print("\n=== FORM PERMINTAAN PEMASANGAN WIFI ===")

    nama = input("Nama pemohon       : ")
    no_hp = input("Nomor HP           : ")
    alamat = input("Alamat pemasangan  : ")
    patokan = input("Patokan lokasi     : ")

    print("\nPilih Paket WiFi:")
    print("1. Paket 10 Mbps - Rp150.000/bulan")
    print("2. Paket 20 Mbps - Rp200.000/bulan")
    print("3. Paket 30 Mbps - Rp250.000/bulan")
    print("4. Paket 50 Mbps - Rp350.000/bulan")

    try:
        pilihan = int(input("Pilih paket (1-4): "))

        paket_wifi = {
            1: ("10 Mbps", 150000),
            2: ("20 Mbps", 200000),
            3: ("30 Mbps", 250000),
            4: ("50 Mbps", 350000)
        }

        if pilihan not in paket_wifi:
            print("Paket tidak tersedia!")
            return

        paket, harga = paket_wifi[pilihan]

        tiket = "PSG" + str(random.randint(10000, 99999))

        data_pemasangan.append({
            "tiket": tiket,
            "nama": nama,
            "hp": no_hp,
            "alamat": alamat,
            "patokan": patokan,
            "paket": paket,
            "harga": harga,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu survei lokasi"
        })

        garis()
        print("PERMINTAAN PEMASANGAN BERHASIL!")
        garis()
        print("Nomor Tiket :", tiket)
        print("Nama        :", nama)
        print("No HP       :", no_hp)
        print("Alamat      :", alamat)
        print("Patokan     :", patokan)
        print("Paket       :", paket)
        print("Biaya       : Rp", format(harga, ","))
        print("Status      : Menunggu survei lokasi")
        garis()
        print("Operator akan menghubungi Anda.")

    except ValueError:
        print("Input harus berupa angka!")

# ==============================
# LIHAT DATA KOMPLAIN
# ==============================

def lihat_komplain():
    print("\n=== DATA KOMPLAIN ===")

    if not data_komplain:
        print("Belum ada komplain.")
        return

    for data in data_komplain:
        garis()
        print("Tiket    :", data["tiket"])
        print("Nama     :", data["nama"])
        print("Gangguan :", data["gangguan"])
        print("Status   :", data["status"])

# ==============================
# LIHAT DATA PEMASANGAN
# ==============================

def lihat_pemasangan():
    print("\n=== DATA PEMASANGAN WIFI ===")

    if not data_pemasangan:
        print("Belum ada permintaan pemasangan.")
        return

    for data in data_pemasangan:
        garis()
        print("Tiket  :", data["tiket"])
        print("Nama   :", data["nama"])
        print("Alamat :", data["alamat"])
        print("Paket  :", data["paket"])
        print("Status :", data["status"])

# ==============================
# CEK STATUS LAYANAN
# ==============================

def cek_status():
    print("\n=== CEK STATUS LAYANAN ===")

    tiket = input("Masukkan nomor tiket: ")

    semua_data = data_komplain + data_pemasangan

    for data in semua_data:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

# ==============================
# PROGRAM UTAMA
# ==============================

def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-6): "))

            if pilihan == 1:
                buat_komplain()

            elif pilihan == 2:
                pemasangan_wifi()

            elif pilihan == 3:
                lihat_komplain()

            elif pilihan == 4:
                lihat_pemasangan()

            elif pilihan == 5:
                cek_status()

            elif pilihan == 6:
                print("Terima kasih telah menggunakan layanan WiFi.")
                break

            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")

import os
import random
from datetime import datetime

data_komplain = []
data_pemasangan = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM LAYANAN INTERNET WIFI")
    garis()
    print("1. Komplain WiFi Trouble")
    print("2. Permintaan Pemasangan WiFi")
    print("3. Lihat Data Komplain")
    print("4. Lihat Data Pemasangan")
    print("5. Cek Status Layanan")
    print("6. Keluar")
    garis()

# ==============================
# FITUR KOMPLAIN WIFI
# ==============================

def buat_komplain():
    print("\n=== FORM KOMPLAIN WIFI ===")

    nama = input("Nama pelanggan : ")
    id_pelanggan = input("ID pelanggan   : ")
    no_hp = input("Nomor HP       : ")
    alamat = input("Alamat         : ")

    print("\nJenis Gangguan:")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("Pilih gangguan: "))

        gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        tiket = "KMP" + str(random.randint(10000, 99999))

        data_komplain.append({
            "tiket": tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        })

        print("\nKomplain berhasil dicatat!")
        print("Nomor tiket:", tiket)

    except ValueError:
        print("Masukkan angka yang benar!")

# ==============================
# FITUR PEMASANGAN WIFI
# ==============================

def pemasangan_wifi():
    print("\n=== FORM PERMINTAAN PEMASANGAN WIFI ===")

    nama = input("Nama pemohon       : ")
    no_hp = input("Nomor HP           : ")
    alamat = input("Alamat pemasangan  : ")
    patokan = input("Patokan lokasi     : ")

    print("\nPilih Paket WiFi:")
    print("1. Paket 10 Mbps - Rp150.000/bulan")
    print("2. Paket 20 Mbps - Rp200.000/bulan")
    print("3. Paket 30 Mbps - Rp250.000/bulan")
    print("4. Paket 50 Mbps - Rp350.000/bulan")

    try:
        pilihan = int(input("Pilih paket (1-4): "))

        paket_wifi = {
            1: ("10 Mbps", 150000),
            2: ("20 Mbps", 200000),
            3: ("30 Mbps", 250000),
            4: ("50 Mbps", 350000)
        }

        if pilihan not in paket_wifi:
            print("Paket tidak tersedia!")
            return

        paket, harga = paket_wifi[pilihan]

        tiket = "PSG" + str(random.randint(10000, 99999))

        data_pemasangan.append({
            "tiket": tiket,
            "nama": nama,
            "hp": no_hp,
            "alamat": alamat,
            "patokan": patokan,
            "paket": paket,
            "harga": harga,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu survei lokasi"
        })

        garis()
        print("PERMINTAAN PEMASANGAN BERHASIL!")
        garis()
        print("Nomor Tiket :", tiket)
        print("Nama        :", nama)
        print("No HP       :", no_hp)
        print("Alamat      :", alamat)
        print("Patokan     :", patokan)
        print("Paket       :", paket)
        print("Biaya       : Rp", format(harga, ","))
        print("Status      : Menunggu survei lokasi")
        garis()
        print("Operator akan menghubungi Anda.")

    except ValueError:
        print("Input harus berupa angka!")

# ==============================
# LIHAT DATA KOMPLAIN
# ==============================

def lihat_komplain():
    print("\n=== DATA KOMPLAIN ===")

    if not data_komplain:
        print("Belum ada komplain.")
        return

    for data in data_komplain:
        garis()
        print("Tiket    :", data["tiket"])
        print("Nama     :", data["nama"])
        print("Gangguan :", data["gangguan"])
        print("Status   :", data["status"])

# ==============================
# LIHAT DATA PEMASANGAN
# ==============================

def lihat_pemasangan():
    print("\n=== DATA PEMASANGAN WIFI ===")

    if not data_pemasangan:
        print("Belum ada permintaan pemasangan.")
        return

    for data in data_pemasangan:
        garis()
        print("Tiket  :", data["tiket"])
        print("Nama   :", data["nama"])
        print("Alamat :", data["alamat"])
        print("Paket  :", data["paket"])
        print("Status :", data["status"])

# ==============================
# CEK STATUS LAYANAN
# ==============================

def cek_status():
    print("\n=== CEK STATUS LAYANAN ===")

    tiket = input("Masukkan nomor tiket: ")

    semua_data = data_komplain + data_pemasangan

    for data in semua_data:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

# ==============================
# PROGRAM UTAMA
# ==============================

def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-6): "))

            if pilihan == 1:
                buat_komplain()

            elif pilihan == 2:
                pemasangan_wifi()

            elif pilihan == 3:
                lihat_komplain()

            elif pilihan == 4:
                lihat_pemasangan()

            elif pilihan == 5:
                cek_status()

            elif pilihan == 6:
                print("Terima kasih telah menggunakan layanan WiFi.")
                break

            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")

if __name__ == "__main__":
    main()

import os
import random
from datetime import datetime

data_komplain = []
data_pemasangan = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM LAYANAN INTERNET WIFI")
    garis()
    print("1. Komplain WiFi Trouble")
    print("2. Permintaan Pemasangan WiFi")
    print("3. Lihat Data Komplain")
    print("4. Lihat Data Pemasangan")
    print("5. Cek Status Layanan")
    print("6. Keluar")
    garis()

# ==============================
# FITUR KOMPLAIN WIFI
# ==============================

def buat_komplain():
    print("\n=== FORM KOMPLAIN WIFI ===")

    nama = input("Nama pelanggan : ")
    id_pelanggan = input("ID pelanggan   : ")
    no_hp = input("Nomor HP       : ")
    alamat = input("Alamat         : ")

    print("\nJenis Gangguan:")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("Pilih gangguan: "))

        gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        tiket = "KMP" + str(random.randint(10000, 99999))

        data_komplain.append({
            "tiket": tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        })

        print("\nKomplain berhasil dicatat!")
        print("Nomor tiket:", tiket)

    except ValueError:
        print("Masukkan angka yang benar!")

# ==============================
# FITUR PEMASANGAN WIFI
# ==============================

def pemasangan_wifi():
    print("\n=== FORM PERMINTAAN PEMASANGAN WIFI ===")

    nama = input("Nama pemohon       : ")
    no_hp = input("Nomor HP           : ")
    alamat = input("Alamat pemasangan  : ")
    patokan = input("Patokan lokasi     : ")

    print("\nPilih Paket WiFi:")
    print("1. Paket 10 Mbps - Rp150.000/bulan")
    print("2. Paket 20 Mbps - Rp200.000/bulan")
    print("3. Paket 30 Mbps - Rp250.000/bulan")
    print("4. Paket 50 Mbps - Rp350.000/bulan")

    try:
        pilihan = int(input("Pilih paket (1-4): "))

        paket_wifi = {
            1: ("10 Mbps", 150000),
            2: ("20 Mbps", 200000),
            3: ("30 Mbps", 250000),
            4: ("50 Mbps", 350000)
        }

        if pilihan not in paket_wifi:
            print("Paket tidak tersedia!")
            return

        paket, harga = paket_wifi[pilihan]

        tiket = "PSG" + str(random.randint(10000, 99999))

        data_pemasangan.append({
            "tiket": tiket,
            "nama": nama,
            "hp": no_hp,
            "alamat": alamat,
            "patokan": patokan,
            "paket": paket,
            "harga": harga,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu survei lokasi"
        })

        garis()
        print("PERMINTAAN PEMASANGAN BERHASIL!")
        garis()
        print("Nomor Tiket :", tiket)
        print("Nama        :", nama)
        print("No HP       :", no_hp)
        print("Alamat      :", alamat)
        print("Patokan     :", patokan)
        print("Paket       :", paket)
        print("Biaya       : Rp", format(harga, ","))
        print("Status      : Menunggu survei lokasi")
        garis()
        print("Operator akan menghubungi Anda.")

    except ValueError:
        print("Input harus berupa angka!")

# ==============================
# LIHAT DATA KOMPLAIN
# ==============================

def lihat_komplain():
    print("\n=== DATA KOMPLAIN ===")

    if not data_komplain:
        print("Belum ada komplain.")
        return

    for data in data_komplain:
        garis()
        print("Tiket    :", data["tiket"])
        print("Nama     :", data["nama"])
        print("Gangguan :", data["gangguan"])
        print("Status   :", data["status"])

# ==============================
# LIHAT DATA PEMASANGAN
# ==============================

def lihat_pemasangan():
    print("\n=== DATA PEMASANGAN WIFI ===")

    if not data_pemasangan:
        print("Belum ada permintaan pemasangan.")
        return

    for data in data_pemasangan:
        garis()
        print("Tiket  :", data["tiket"])
        print("Nama   :", data["nama"])
        print("Alamat :", data["alamat"])
        print("Paket  :", data["paket"])
        print("Status :", data["status"])

# ==============================
# CEK STATUS LAYANAN
# ==============================

def cek_status():
    print("\n=== CEK STATUS LAYANAN ===")

    tiket = input("Masukkan nomor tiket: ")

    semua_data = data_komplain + data_pemasangan

    for data in semua_data:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

# ==============================
# PROGRAM UTAMA
# ==============================

def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-6): "))

            if pilihan == 1:
                buat_komplain()

            elif pilihan == 2:
                pemasangan_wifi()

            elif pilihan == 3:
                lihat_komplain()

            elif pilihan == 4:
                lihat_pemasangan()

            elif pilihan == 5:
                cek_status()

            elif pilihan == 6:
                print("Terima kasih telah menggunakan layanan WiFi.")
                break

            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")

if __name__ == "__main__":
    main()

import os
import random
from datetime import datetime

data_komplain = []
data_pemasangan = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM LAYANAN INTERNET WIFI")
    garis()
    print("1. Komplain WiFi Trouble")
    print("2. Permintaan Pemasangan WiFi")
    print("3. Lihat Data Komplain")
    print("4. Lihat Data Pemasangan")
    print("5. Cek Status Layanan")
    print("6. Keluar")
    garis()

# ==============================
# FITUR KOMPLAIN WIFI
# ==============================

def buat_komplain():
    print("\n=== FORM KOMPLAIN WIFI ===")

    nama = input("Nama pelanggan : ")
    id_pelanggan = input("ID pelanggan   : ")
    no_hp = input("Nomor HP       : ")
    alamat = input("Alamat         : ")

    print("\nJenis Gangguan:")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("Pilih gangguan: "))

        gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        tiket = "KMP" + str(random.randint(10000, 99999))

        data_komplain.append({
            "tiket": tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        })

        print("\nKomplain berhasil dicatat!")
        print("Nomor tiket:", tiket)

    except ValueError:
        print("Masukkan angka yang benar!")

# ==============================
# FITUR PEMASANGAN WIFI
# ==============================

def pemasangan_wifi():
    print("\n=== FORM PERMINTAAN PEMASANGAN WIFI ===")

    nama = input("Nama pemohon       : ")
    no_hp = input("Nomor HP           : ")
    alamat = input("Alamat pemasangan  : ")
    patokan = input("Patokan lokasi     : ")

    print("\nPilih Paket WiFi:")
    print("1. Paket 10 Mbps - Rp150.000/bulan")
    print("2. Paket 20 Mbps - Rp200.000/bulan")
    print("3. Paket 30 Mbps - Rp250.000/bulan")
    print("4. Paket 50 Mbps - Rp350.000/bulan")

    try:
        pilihan = int(input("Pilih paket (1-4): "))

        paket_wifi = {
            1: ("10 Mbps", 150000),
            2: ("20 Mbps", 200000),
            3: ("30 Mbps", 250000),
            4: ("50 Mbps", 350000)
        }

        if pilihan not in paket_wifi:
            print("Paket tidak tersedia!")
            return

        paket, harga = paket_wifi[pilihan]

        tiket = "PSG" + str(random.randint(10000, 99999))

        data_pemasangan.append({
            "tiket": tiket,
            "nama": nama,
            "hp": no_hp,
            "alamat": alamat,
            "patokan": patokan,
            "paket": paket,
            "harga": harga,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu survei lokasi"
        })

        garis()
        print("PERMINTAAN PEMASANGAN BERHASIL!")
        garis()
        print("Nomor Tiket :", tiket)
        print("Nama        :", nama)
        print("No HP       :", no_hp)
        print("Alamat      :", alamat)
        print("Patokan     :", patokan)
        print("Paket       :", paket)
        print("Biaya       : Rp", format(harga, ","))
        print("Status      : Menunggu survei lokasi")
        garis()
        print("Operator akan menghubungi Anda.")

    except ValueError:
        print("Input harus berupa angka!")

# ==============================
# LIHAT DATA KOMPLAIN
# ==============================

def lihat_komplain():
    print("\n=== DATA KOMPLAIN ===")

    if not data_komplain:
        print("Belum ada komplain.")
        return

    for data in data_komplain:
        garis()
        print("Tiket    :", data["tiket"])
        print("Nama     :", data["nama"])
        print("Gangguan :", data["gangguan"])
        print("Status   :", data["status"])

# ==============================
# LIHAT DATA PEMASANGAN
# ==============================

def lihat_pemasangan():
    print("\n=== DATA PEMASANGAN WIFI ===")

    if not data_pemasangan:
        print("Belum ada permintaan pemasangan.")
        return

    for data in data_pemasangan:
        garis()
        print("Tiket  :", data["tiket"])
        print("Nama   :", data["nama"])
        print("Alamat :", data["alamat"])
        print("Paket  :", data["paket"])
        print("Status :", data["status"])

# ==============================
# CEK STATUS LAYANAN
# ==============================

def cek_status():
    print("\n=== CEK STATUS LAYANAN ===")

    tiket = input("Masukkan nomor tiket: ")

    semua_data = data_komplain + data_pemasangan

    for data in semua_data:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

# ==============================
# PROGRAM UTAMA
# ==============================

def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-6): "))

            if pilihan == 1:
                buat_komplain()

            elif pilihan == 2:
                pemasangan_wifi()

            elif pilihan == 3:
                lihat_komplain()

            elif pilihan == 4:
                lihat_pemasangan()

            elif pilihan == 5:
                cek_status()

            elif pilihan == 6:
                print("Terima kasih telah menggunakan layanan WiFi.")
                break

            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")


import os
import random
from datetime import datetime

data_komplain = []
data_pemasangan = []

def garis():
    print("=" * 50)

def menu():
    garis()
    print("       SISTEM LAYANAN INTERNET WIFI")
    garis()
    print("1. Komplain WiFi Trouble")
    print("2. Permintaan Pemasangan WiFi")
    print("3. Lihat Data Komplain")
    print("4. Lihat Data Pemasangan")
    print("5. Cek Status Layanan")
    print("6. Keluar")
    garis()

# ==============================
# FITUR KOMPLAIN WIFI
# ==============================

# Dikerjakan oleh: Faris
def buat_komplain():
    print("\n=== FORM KOMPLAIN WIFI ===")

    nama = input("Nama pelanggan : ")
    id_pelanggan = input("ID pelanggan   : ")
    no_hp = input("Nomor HP       : ")
    alamat = input("Alamat         : ")

    print("\nJenis Gangguan:")
    print("1. WiFi tidak ada koneksi")
    print("2. WiFi lambat")
    print("3. WiFi sering terputus")
    print("4. Lampu LOS merah")
    print("5. Modem bermasalah")
    print("6. Gangguan lainnya")

    try:
        pilihan = int(input("Pilih gangguan: "))

        gangguan = {
            1: "WiFi tidak ada koneksi",
            2: "WiFi lambat",
            3: "WiFi sering terputus",
            4: "Lampu LOS merah",
            5: "Modem bermasalah",
            6: "Gangguan lainnya"
        }

        if pilihan not in gangguan:
            print("Pilihan tidak tersedia!")
            return

        detail = input("Detail keluhan: ")

        tiket = "KMP" + str(random.randint(10000, 99999))

        data_komplain.append({
            "tiket": tiket,
            "nama": nama,
            "id": id_pelanggan,
            "hp": no_hp,
            "alamat": alamat,
            "gangguan": gangguan[pilihan],
            "detail": detail,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu penanganan operator"
        })

        print("\nKomplain berhasil dicatat!")
        print("Nomor tiket:", tiket)

    except ValueError:
        print("Masukkan angka yang benar!")

# ==============================
# FITUR PEMASANGAN WIFI
# ==============================

# Dikerjakan oleh: Faris
def pemasangan_wifi():
    print("\n=== FORM PERMINTAAN PEMASANGAN WIFI ===")

    nama = input("Nama pemohon       : ")
    no_hp = input("Nomor HP           : ")
    alamat = input("Alamat pemasangan  : ")
    patokan = input("Patokan lokasi     : ")

    print("\nPilih Paket WiFi:")
    print("1. Paket 10 Mbps - Rp150.000/bulan")
    print("2. Paket 20 Mbps - Rp200.000/bulan")
    print("3. Paket 30 Mbps - Rp250.000/bulan")
    print("4. Paket 50 Mbps - Rp350.000/bulan")

    try:
        pilihan = int(input("Pilih paket (1-4): "))

        paket_wifi = {
            1: ("10 Mbps", 150000),
            2: ("20 Mbps", 200000),
            3: ("30 Mbps", 250000),
            4: ("50 Mbps", 350000)
        }

        if pilihan not in paket_wifi:
            print("Paket tidak tersedia!")
            return

        paket, harga = paket_wifi[pilihan]

        tiket = "PSG" + str(random.randint(10000, 99999))

        data_pemasangan.append({
            "tiket": tiket,
            "nama": nama,
            "hp": no_hp,
            "alamat": alamat,
            "patokan": patokan,
            "paket": paket,
            "harga": harga,
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "status": "Menunggu survei lokasi"
        })

        garis()
        print("PERMINTAAN PEMASANGAN BERHASIL!")
        garis()
        print("Nomor Tiket :", tiket)
        print("Nama        :", nama)
        print("No HP       :", no_hp)
        print("Alamat      :", alamat)
        print("Patokan     :", patokan)
        print("Paket       :", paket)
        print("Biaya       : Rp", format(harga, ","))
        print("Status      : Menunggu survei lokasi")
        garis()
        print("Operator akan menghubungi Anda.")

    except ValueError:
        print("Input harus berupa angka!")

        

# ==============================
# LIHAT DATA KOMPLAIN
# ==============================

# Dikerjakan oleh: Nizam
def lihat_komplain():
    print("\n=== DATA KOMPLAIN ===")

    if not data_komplain:
        print("Belum ada komplain.")
        return

    for data in data_komplain:
        garis()
        print("Tiket    :", data["tiket"])
        print("Nama     :", data["nama"])
        print("Gangguan :", data["gangguan"])
        print("Status   :", data["status"])

# ==============================
# LIHAT DATA PEMASANGAN
# ==============================

# Dikerjakan oleh: Nizam
def lihat_pemasangan():
    print("\n=== DATA PEMASANGAN WIFI ===")

    if not data_pemasangan:
        print("Belum ada permintaan pemasangan.")
        return

    for data in data_pemasangan:
        garis()
        print("Tiket  :", data["tiket"])
        print("Nama   :", data["nama"])
        print("Alamat :", data["alamat"])
        print("Paket  :", data["paket"])
        print("Status :", data["status"])

        # ==============================
# CEK STATUS LAYANAN    
# ==============================

# Dikerjakan oleh: Ailen
def cek_status():
    print("\n=== CEK STATUS LAYANAN ===")

    tiket = input("Masukkan nomor tiket: ")

    semua_data = data_komplain + data_pemasangan

    for data in semua_data:
        if data["tiket"] == tiket:
            print("\nNomor Tiket :", data["tiket"])
            print("Nama        :", data["nama"])
            print("Status      :", data["status"])
            return

    print("Nomor tiket tidak ditemukan!")

# ==============================
# PROGRAM UTAMA
# ==============================

# Dikerjakan oleh: Ailen
def main():
    while True:
        menu()

        try:
            pilihan = int(input("Pilih menu (1-6): "))

            if pilihan == 1:
                buat_komplain()

            elif pilihan == 2:
                pemasangan_wifi()

            elif pilihan == 3:
                lihat_komplain()

            elif pilihan == 4:
                lihat_pemasangan()

            elif pilihan == 5:
                cek_status()

            elif pilihan == 6:
                print("Terima kasih telah menggunakan layanan WiFi.")
                break

            else:
                print("Menu tidak tersedia!")

        except ValueError:
            print("Masukkan angka yang benar!")