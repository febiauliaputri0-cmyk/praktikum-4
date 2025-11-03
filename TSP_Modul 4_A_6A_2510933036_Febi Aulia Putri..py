nama = ["one ok rock", "stray kids", "feast", "one direction", "kendrick lamar"]
agency = ["United Talent Agency (UTA)", "JYP Entertainment", "Rusa Record", "Syco Music", "Wasserman Music"]
asal = ["Jepang", "Korea Selatan", "Indonesia", "Inggris", "USA"]
fee = [150000, 400000, 10000, 1500000, 750000]
lagu = ["Stand Out Fit In", "Maniac", "Peradaban", "What Makes You Beautiful", "Humble"]
xy=36
durasi = [xy+1,xy+2,xy+3,xy+2,xy+1]

while True:
    print("\n=== MENU DATA ARTIS & BAND ===")
    print("1. Menampilkan daftar artis & band awal.")
    print("2. Tambah data artis/band baru")
    print("3. Hapus data artis/band")
    print("4. Ubah Fee atau Durasi kontrak")
    print("5. Hitung total estimasi biaya kontrak")
    print("6. Hitung rata-rata Fee seluruh artis")
    print("7. Hitung pendapatan bersih setelah pajak")
    print("8. Tampilkan daftar artis & band terbaru")
    print("9. Keluar")
    pilihan = input("Pilih menu (1-9): ")

    if pilihan == "1":
        print("\nMenampilkan daftar artis & band awal")
        print("Nama:", nama,"Agency:", agency,"Asal:", asal,"Fee:", fee,"Hit Single:", lagu,"Durasi Kontrak:", durasi)
    elif pilihan == "2":
        print("\n=== TAMBAH DATA ARTIS/BAND BARU ===")
        nama_baru = input("Masukkan Nama: ")
        agency_baru = input("Masukkan Agency: ")
        asal_baru = input("Masukkan Asal Negara: ")
        fee_baru = int(input("Masukkan Fee (USD): "))
        lagu_baru = input("Masukkan Hit Single: ")
        durasi_baru = int(input("Masukkan Durasi Kontrak (hari): "))
        nama.append(nama_baru)
        agency.append(agency_baru)
        asal.append(asal_baru)
        fee.append(fee_baru)
        lagu.append(lagu_baru)
        durasi.append(durasi_baru)
        print("\nData berhasil ditambahkan!")
        print("Nama:", nama,"Agency:", agency,"Asal:", asal,"Fee:", fee,"Hit Single:", lagu,"Durasi Kontrak:", durasi)
    elif pilihan == "3":
        print("\nMenghapus artis atau band dari daftar")
        nama_hapus = input("Masukkan nama artis/band yang ingin dihapus: ")
        if nama_hapus in nama:
            i = nama.index(nama_hapus)
            del nama[i]
            del agency[i]
            del asal[i]
            del fee[i]
            del lagu[i]
            del durasi[i]
            print("\nmenampilkan data terbaru")
            print("Nama:", nama,"Agency:", agency,"Asal:", asal,"Fee:", fee,"Hit Single:", lagu,"Durasi Kontrak:", durasi)       
    elif pilihan == "4":
        print("\nMengubah Fee (Biaya Tampil) atau durasi kontrak artis tertentu")
        nama_ubah = input("Masukkan nama artis/band yang ingin diubah: ")
        if nama_ubah in nama:
            i = nama.index(nama_ubah)
            print("1. Ubah Fee")
            print("2. Ubah Durasi Kontrak")
            ubah_opsi = input("Pilih (1/2): ")
            if ubah_opsi == "1":
                fee_baru = int(input("Masukkan Fee baru (USD): "))
                fee[i] = fee_baru
                print("Fee berhasil diubah.")
            elif ubah_opsi == "2":
                durasi_baru = int(input("Masukkan Durasi Kontrak baru (hari): "))
                durasi[i] = durasi_baru
                print("Durasi berhasil diubah.")
        else:
            print("Nama artis/band tidak ditemukan.")
    elif pilihan == "5":
        total = 0
        for i in range(len(fee)):
            total = sum(fee[i] * durasi[i] for i in range(len(fee)))
        print("\nTotal estimasi biaya kontrak seluruh artis: $", total)
    elif pilihan == "6":
      total_fee = sum(fee)
      jumlah_artis = len(fee)
      rata_fee = total_fee / jumlah_artis
      print("Rata-rata Fee (biaya tampil) seluruh artis adalah: $",rata_fee)
    elif pilihan == "7":
      total_bersih = 0  
      for i in range(len(nama)):
        if asal[i].lower() == "indonesia":
            pajak = 8 / 100
        else:
            pajak = 18 / 100
            bersih = (fee[i] * durasi[i]) * (1 - pajak)
            total_bersih += bersih
            print(nama[i],"Pendapatan Bersih:$",bersih)
            print("Total keseluruhan pendapatan bersih seluruh artis: $",total_bersih)
    elif pilihan == "8":
        print("\nMenampilkan daftar artis & band setelah dilakukan perubahan")
        print("Nama:", nama,"Agency:", agency,"Asal:", asal,"Fee:", fee,"Hit Single:", lagu,"Durasi Kontrak:", durasi)
    elif pilihan == "9":
        print("\nProgram selesai.Terima kasih.")
        break