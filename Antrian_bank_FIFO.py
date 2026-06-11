antrean_bank = []
riwayat_pelayanan = []

def tambah_antrean(nama_nasabah):
    antrean_bank.append(nama_nasabah)  #fungsi untuk menambahkan antrian baru atau (konsep Enqueue pada Queue).
    nomor_antrean = len(antrean_bank)  # berfungsi untuk melihat panjang list sebagai nomor antrian
    print(f"Halo {nama_nasabah}, anda berhasil mengambil nomor antrian: [{nomor_antrean}]") #<---- jangnan lupa untuk menaruh list dlu di nomor antrian
    print(f"Silahkan tunggu, ada {nomor_antrean - 1} orang di depan anda")

def panggil_antrean():
    if not antrean_bank:
        print("Semua antrian sudah selesai dilayani, Teller bisa istirahat!")
    else:
        nasabah_panggil = antrean_bank.pop(0) # <--- fungsi .pop()  untuk menghapus (deque)
        print(f"Nomor antrian berikutnya, silahkan menuju ke Teller: {nasabah_panggil}") # <--- memanggil variabel (nasabah_panggil) yang sudah di pop
        # nasabah_panggil = riwayat_pelayanan.append(0) #salah 
        riwayat_pelayanan.append(nasabah_panggil)

# Membuat Main menu nya
while True:
    print("\n=== SISTEM ANTRIAN BANK ===")
    print("1. Ambil nomor Antrean (nasabah)")
    print("2. Panggil Antrean Berikutnya (Teller)")
    print("3. Lihat Sisa Antrean saat ini")
    print("4. Lihat Riwayat nasabah selesai dilayani")
    print("5. keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        nama = input("Masukan nama Anda: ").strip()
        if nama:
            tambah_antrean(nama)
        else:
            print("Nama tidak boleh kosong!")
    elif pilihan == "2":
        panggil_antrean()
    elif pilihan == "3":
        print(f"\nSisa antrean saat ini: {len(antrean_bank)} orang") # <-- menghitung sisa total jumlah orang yang mengantri
        print(f"Daftar tungggu: {antrean_bank}")
    elif pilihan == "4":
        print(f"Riwayat nasabah yang sudah selesai: {len(riwayat_pelayanan)} orang")
        print(f"Riwayat Nama nasabah yang sudah selesai: {riwayat_pelayanan}")
    elif pilihan == "5":
        print("Terimakasih!")
        break
    else:
        print("Pilihan tidak Valid!")
