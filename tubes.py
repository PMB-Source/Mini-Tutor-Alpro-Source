#pengguna aplikasi ini adalah seorang petugas
from datetime import datetime

# konst index kolom
ID = 0
NAMA = 1
NIM = 2
JUDUL = 3
STATUS = 4
WAKTU = 5

def main():
    data = [
        [1, "Anin", 11251017, "Komputer tidak bisa nyala", "OPEN", "2025-11-10 09:15:00"], 
        [2, "Rizky", 11251005, "Layar biru saat booting di komputer", "CLOSED", "2025-11-11 10:20:00"],
        [3, "Aprian", 11251023, "Koneksi internet lambat", "ON HOLD", "2025-11-12 11:25:00"]
    ]

    while True: 
        pilihan = menuUtama()

        if pilihan == 1:
            data = create(data)
        elif pilihan == 2:
            read(data)
            input("\nENTER untuk lanjut..")
        elif pilihan == 3:
            data = update(data)
            input("\nENTER untuk lanjut..")
        elif pilihan == 4:
            data = delete(data)
            input("\nENTER untuk lanjut..")
        elif pilihan == 5:
            sort_ticket(data)
            input("\nENTER untuk lanjut..")
        elif pilihan == 6:
            search_ticket(data)
            input("\nENTER untuk lanjut..")
        elif pilihan == 7:
            print("Goodbye!")
            break

def menuUtama():
    while True:
        print("\n" + "="*40)
        print(" APLIKASI IT HELPDESK TICKETING SYSTEM")
        print("="*40)
        print("1. Buat Ticket Baru")
        print("2. Lihat Semua Ticket")
        print("3. Update Ticket")
        print("4. Hapus Ticket")
        print("5. Urutkan Ticket (by ID)")
        print("6. Cari Ticket (by ID)")
        print("7. Keluar")
        print("-"*40)
        try:    
            pilihan = int(input("Masukkan pilihan [1-7]: "))
            if 1 <= pilihan <= 7:
                return pilihan
            print("Pilihan hanya 1-7.")
        except ValueError:
            print("Input harus angka.")

def showtable(data): 
    if not data:
        print("\nBelum ada ticket.")
        return

    print("\n{:<5} {:<15} {:<12} {:<25} {:<10} {:<20}".format(
        "ID", "Nama", "NIM", "Judul", "Status", "Waktu Buat"
    ))
    print("-" * 100)

    for i in data:
        print("{:<5} {:<15} {:<12} {:<25} {:<10} {:<20}".format(
            i[ID], i[NAMA], i[NIM], i[JUDUL][:25], i[STATUS], i[WAKTU]
        ))

def linear_search_by_id(data, id_cari): 
    i = 0
    while i < len(data):
        if data[i][ID] == id_cari:
            return i
        i += 1
    return -1

def create(data):
    print("\nBuat Ticket Baru")
    nama = input("Pola desain yang diinginkan: ")
    try:
        nim = int(input("Masukkan NIM: "))
    except ValueError:
        print("NIM harus berupa angka.")
        return data

    masalah = input("Masukkan deskripsi masalah: ")
    status = "OPEN"

    if data:
        ticket_id = max(item[ID] for item in data) + 1
    else:
        ticket_id = 1
    waktu_buat = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data.append([ticket_id, nama, nim, masalah, status, waktu_buat])
    print(f"\nTicket berhasil dibuat dengan ID: {ticket_id}!")
    print("Waktu dibuat:", waktu_buat)
    input("Klik enter untuk kembali ke menu!")
    return data

def read(data): 
    print("\nDaftar Ticket")
    showtable(data)

def update(data):
    print("\nUpdate Ticket")
    print("Daftar Ticket:")
    showtable(data)
    if not data:
        print("Belum ada ticket.")
        return data
    try:
        id_cari = int(input("Masukkan ID ticket yang akan diupdate: "))
    except ValueError:
        print("ID harus berupa angka.")
        return data

    idx = linear_search_by_id(data, id_cari)
    if idx == -1:
        print("Ticket tidak ditemukan.")
        return data
    t = data[idx]
    print("\nData saat ini:")
    showtable([t])

    print("\nKosongkan input jika tidak ingin mengubah field!")
    nama_baru = input("Nama baru   : ")
    nim_baru = input("NIM baru    : ")
    judul_baru = input("Judul baru  : ")
    status_baru = input("Status baru (OPEN / CLOSED / ON HOLD): ")

    if nama_baru:
        t[NAMA] = nama_baru
    if nim_baru:
        t[NIM] = nim_baru
    if judul_baru:
        t[JUDUL] = judul_baru
    if status_baru:
        t[STATUS] = status_baru.upper()

    print("Ticket berhasil diupdate.")
    return data

def delete(data):
    print("\nHapus Ticket")
    showtable(data)

    try:
        id_cari = int(input("Masukkan ID ticket yang ingin dihapus: "))
    except ValueError:
        print("Input harus berupa angka.")
        return data

    idx = linear_search_by_id(data, id_cari)
    if idx == -1:
        print("Ticket tidak ditemukan.")
        return data
    print("\nTicket yang akan dihapus:")

    showtable([data[idx]])
    konfirmasi = input("Yakin ingin menghapus? (y/n): ").lower()
    if konfirmasi != "y":
        print("Penghapusan dibatalkan.")
        return data
    del data[idx]
    print("Ticket berhasil dihapus.")
    return data

def sort_ticket(data): # bubble sort
    print("\nUrutkan Ticket berdasarkan ID")
    if not data:
        print("Belum ada ticket.")
        return data

    print("1. Ascending (id kecil ke besar)")
    print("2. Descending (id besar ke kecil)")

    try:
        pilihan = int(input("Pilih metode sorting [1-2]: "))
    except ValueError:
        print("Input harus angka.")
        return data

    n = len(data)

    # ASCENDING
    if pilihan == 1:
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if data[j][ID] > data[j + 1][ID]:
                    data[j], data[j + 1] = data[j + 1], data[j]
        print("\nTicket berhasil diurutkan ASCENDING!\n")

    # DESCENDING
    elif pilihan == 2:
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if data[j][ID] < data[j + 1][ID]:
                    data[j], data[j + 1] = data[j + 1], data[j]
        print("\nTicket berhasil diurutkan DESCENDING!\n")

    else:
        print("Pilihan tidak valid.")
        return data

    showtable(data)
    return data


def search_ticket(data): # linear search
    print("\nCari Ticket berdasarkan ID")
    if not data:
        print("Belum ada ticket.")
        return
    try:
        id_cari = int(input("Masukkan ID ticket yang ingin dicari: "))
    except ValueError:
        print("Input harus berupa angka.")
        return
    idx = linear_search_by_id(data, id_cari) 

    if idx != -1: 
        print("\nTicket ditemukan!")
        showtable([data[idx]]) 
    else:
        print("\nTicket dengan ID tersebut tidak ditemukan.")

main() 