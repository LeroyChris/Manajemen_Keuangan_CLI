# --- 1. SET: Menyimpan kategori unik (otomatis hapus duplikat) ---
# Method: .add(), .discard()
list_kategori = {"Makanan", "Transportasi", "Hiburan"}

# --- 2. LIST: Database utama riwayat transaksi ---
# Method: .append(), .pop(), .sort()
riwayat = []

def format_rupiah(angka):
    return f"Rp {angka:,}".replace(',', '.')

def tambah_data():
    print("\n--- Tambah Pengeluaran ---")
    print(f"Kategori Tersedia: {', '.join(list_kategori)}")
    
    nama = input("Nama barang : ").title()
    
    while True: # Loop terus sampai input benar
        try:
            biaya = int(input("Harga/Biaya : ")) 
            break # Keluar dari loop jika input berhasil diubah ke integer
        except ValueError:
            print("(!) Mohon masukkan angka yang valid.")
    
    kategori = input("Kategori    : ").capitalize()

    # [SET] Method .add() -> Tambah kategori baru jika belum ada
    list_kategori.add(kategori)

    # [TUPLE] Data dipacking jadi satu (Immutable/Tak bisa diubah)
    # Format: (nama, biaya, kategori)
    transaksi_baru = (nama, biaya, kategori)

    # [LIST] Method .append() -> Masukkan ke database
    riwayat.append(transaksi_baru)
    print("Data berhasil disimpan!")

def hapus_terakhir():
    # [LIST] Method .pop() -> Menghapus data paling akhir masuk
    if len(riwayat) > 0:
        data = riwayat.pop()
        print(f"Transaksi '{data[0]}' berhasil dihapus (Undo).")
    else:
        print("Riwayat masih kosong!")

def hapus_kategori():
    # [SET] Method .discard() -> Hapus item di set (aman tidak error jika data tidak ada)
    print(f"\nKategori saat ini: {list_kategori}")
    hapus = input("Nama kategori yang mau dihapus: ").capitalize()
    
    list_kategori.discard(hapus) 
    print(f"Kategori '{hapus}' sudah dibuang dari daftar saran.")

def lihat_riwayat():
    print("\n--- Riwayat Pengeluaran (LIST & TUPLE) ---")
    if len(riwayat) == 0:
        print("Belum ada data.")
    else:
        # [LIST] Method .sort() -> Urutkan berdasarkan harga (termahal ke termurah)
        # key=lambda x: x[1] artinya kita urutkan berdasarkan elemen ke-2 (harga)
        riwayat.sort(key=lambda x: x[1], reverse=True)

        for i, data in enumerate(riwayat, 1):
            # data adalah TUPLE (nama, biaya, kategori)
            print(f"{i}. {data[0]} | {format_rupiah(data[1])} | {data[2]}")

def cek_duplikat():
    # [TUPLE] Method .count() -> Hitung berapa kali data yang SAMA PERSIS muncul
    # Fitur ini untuk mengecek apakah kamu tidak sengaja input 2 kali
    nama_cari = input("\nMasukkan nama barang untuk cek duplikat: ")
    
    ada_duplikat = False
    for data in riwayat:
        if data[0].lower() == nama_cari.lower():
            jumlah = riwayat.count(data) # Method bawaan list/tuple
            if jumlah > 1:
                print(f"(!) Perhatian: '{data[0]}' terinput sebanyak {jumlah} kali.")
                ada_duplikat = True
                break
    
    if not ada_duplikat:
        print("Aman. Tidak ada duplikat persis untuk barang tersebut.")

def laporan_total():
    print("\n--- Laporan Total (DICTIONARY) ---")
    # [DICTIONARY] Mapping Kategori -> Total Uang
    laporan = {}

    for data in riwayat:
        uang = data[1]
        kat = data[2]
        
        # Logika simpel mengisi dictionary
        if kat in laporan:
            laporan[kat] += uang
        else:
            laporan[kat] = uang

    # Menampilkan Dictionary dengan .items()
    for k, v in laporan.items():
        print(f"- {k} : {format_rupiah(v)}")

    # [DICTIONARY] Method .values() -> Ambil semua angka total saja
    total_semua = sum(laporan.values())
    print(f"--------------------------")
    print(f"TOTAL PENGELUARAN : {format_rupiah(total_semua)}")

def main():
    while True:
        print("\n=== APLIKASI MANAJEMEN KEUANGAN ===")
        print("1. Tambah Pengeluaran")
        print("2. Lihat Riwayat")
        print("3. Hapus Transaksi Terakhir (Undo)")
        print("4. Laporan Total per Kategori")
        print("5. Hapus Kategori dari Saran")
        print("6. Cek Duplikat Nama Barang") 
        print("7. Keluar")
        
        pilihan = input("Pilih menu (1-7): ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_riwayat()
        elif pilihan == "3":
            hapus_terakhir()
        elif pilihan == "4":
            laporan_total()
        elif pilihan == "5":
            hapus_kategori()
        elif pilihan == "6":
            cek_duplikat()
        elif pilihan == "7":
            print("Program selesai. Hemat pangkal kaya!")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()