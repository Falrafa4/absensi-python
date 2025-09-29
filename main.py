from datetime import datetime
from tabulate import tabulate

siswa = {
    "250700": {"nama": "Muhammad Naufal Rafa Al As'ad", "kelas": "XI", "pin": "1234"},
    "250701": {"nama": "Muhamad Dafa Al Fahri", "kelas": "X", "pin": "0000"},
    "250702": {"nama": "Wahyudi Santoso", "kelas": "XII", "pin": "0909"},
    "250703": {"nama": "Eko Kurniawan", "kelas": "XI", "pin": "7890"},
    "250704": {"nama": "Rudi Setiawan", "kelas": "XI", "pin": "1470"},
    "250705": {"nama": "Didik Purnomo", "kelas": "X", "pin": "6565"},
}

absensi = []

headers = ["NIS", "Nama", "Kelas", "Tanggal", "Waktu"]

def sudah_absen(nis):
    for data in absensi:
        if data[0] == nis:
            return True
    return False

def absen():
    print("=" * 20)
    print("Waktunya Absen")
    print("=" * 20)
    nis = input("Masukkan NIS: ")

    if nis not in siswa:
        print("Siswa tidak ditemukan!")
        return
    
    pin = input("Masukkan PIN: ")
    
    if siswa[nis]['pin'] != pin:
        print("PIN salah! Coba lagi")
        return
    
    if sudah_absen(nis):
        print("Kamu sudah absen, gantian yang lain dong!")
        return
    else:
        tanggal = datetime.now().strftime("%d-%m-%Y")
        waktu = datetime.now().strftime("%H:%M:%S")
        
        absensi.append([nis, siswa[nis]['nama'], siswa[nis]['kelas'], tanggal, waktu])

        print("\nHalo,", siswa[nis]['nama'],"! Kamu sukses absen pada tanggal", tanggal, "dan pukul", waktu, "\n")

def main():
    print("=" * 40, "")
    print("SELAMAT DATANG DI SMK TELKOM SIDOARJO")
    print("=" * 40, "\n")
    print("1. Absen Siswa\n2. Lihat Data Absen\n3. Keluar")
    choice = input("Masukkan Pilihan > ")

    if choice == "1":
        absen()
    elif choice == "2":
        if len(absensi) == 0:
            print("\nBelum ada yang melakukan absen")
        else:
            print(tabulate(absensi, headers=headers, tablefmt="grid"))
    elif choice == "3":
        print("Bye...")
        quit()
    else:
        print("Pilihan tidak tersedia.")

while True:
    main()