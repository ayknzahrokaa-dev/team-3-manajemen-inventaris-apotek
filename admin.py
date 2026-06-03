from pengguna import Pengguna
from kasir import Kasir
from apoteker import Apoteker
from obat_bebas import ObatBebas
from datetime import date
from obat_resep import ObatResep
from vaksin import Vaksin
from psikotropika import Psikotropika
from alat_kesehatan import AlatKesehatan
from datetime import date

class Admin(Pengguna):
    def __init__(self, id_user, nama, no_hp, alamat, username, password):
        super().__init__(id_user, nama, no_hp, alamat, username, password, "Admin")

    def tambah_user(self, daftar_user):

        try:

            role = input(
                "Role (kasir/apoteker): "
            ).lower()

            id_user = input("ID User : ")
            nama = input("Nama : ")
            no_hp = input("No HP : ")
            alamat = input("Alamat : ")
            username = input("Username : ")
            password = input("Password : ")

            if role == "kasir":

                kode_kasir = input("Kode Kasir : ")

                user = Kasir(
                    id_user,
                    nama,
                    no_hp,
                    alamat,
                    username,
                    password,
                    kode_kasir
                )

            elif role == "apoteker":

                nomor_sip = input("Nomor SIP : ")

                user = Apoteker(
                    id_user,
                    nama,
                    no_hp,
                    alamat,
                    username,
                    password,
                    nomor_sip
                )

            else:

                print("Role tidak valid")
                return

            daftar_user.append(user)

            print(f"User {nama} berhasil ditambahkan")

        except Exception as e:

            print("Error :", e)

    def lihat_user(self, daftar_user):
        print("\n===== DAFTAR USER =====")

        for user in daftar_user:

            print(
                f"{user.id_user} | "
                f"{user.nama} | "
                f"{user.role}"
            )

    def hapus_user(self, daftar_user):

        username = input("Masukkan username yang akan dihapus : ")

        for user in daftar_user:

            if user.username == username:

                daftar_user.remove(user)

                print(f"User {user.nama} berhasil dihapus" )

                return

        print("User tidak ditemukan")

    def tambah_produk(self, daftar_produk):
        try:

            print("\n===== TAMBAH PRODUK =====")
            print("1. Obat Bebas")
            print("2. Obat Resep")
            print("3. Vaksin")
            print("4. Psikotropika")
            print("5. Alat Kesehatan")

            pilihan = input("Pilih jenis produk : ")

            id_produk = input("ID Produk : ")
            nama = input("Nama Produk : ")

            harga = int(input("Harga : "))
            stok = int(input("Stok : "))

            supplier = input("Supplier : ")
            lokasi_rak = input("Lokasi Rak : ")

        # ==================
        # OBAT BEBAS
        # ==================

            if pilihan == "1":

                nomor_batch = input("Nomor Batch : ")

                tahun = int(input("Tahun Exp : "))
                bulan = int(input("Bulan Exp : "))
                hari = int(input("Hari Exp : "))

                dosis = input("Dosis : ")
                bentuk = input("Bentuk Sediaan : ")
                kategori = input("Kategori Obat : ")

                produk = ObatBebas(
                    id_produk,
                    nama,
                    harga,
                    stok,
                    supplier,
                    lokasi_rak,
                    nomor_batch,
                    date(tahun, bulan, hari),
                    dosis,
                    bentuk,
                    kategori
                )

        # ==================
        # OBAT RESEP
        # ==================

            elif pilihan == "2":
                nomor_batch = input("Nomor Batch : ")
                tahun = int(input("Tahun Exp : "))
                bulan = int(input("Bulan Exp : "))
                hari = int(input("Hari Exp : "))
                dosis = input("Dosis : ")
                bentuk = input("Bentuk Sediaan : ")

                nomor_resep = input("Nomor Resep : ")

                produk = ObatResep(id_produk,nama,harga,stok,supplier,lokasi_rak,nomor_batch,date(tahun, bulan, hari),dosis,bentuk,nomor_resep)

        # ==================
        # VAKSIN
        # ==================

            elif pilihan == "3":
                nomor_batch = input("Nomor Batch : ")

                tahun = int(input("Tahun Exp : "))
                bulan = int(input("Bulan Exp : "))
                hari = int(input("Hari Exp : "))

                dosis = input("Dosis : ")
                bentuk = input("Bentuk Sediaan : ")

                suhu_min = float(input("Suhu Minimum : "))
                suhu_max = float(input("Suhu Maksimum : "))
                suhu_saat_ini = float(input("Suhu Saat Ini : "))

                produk = Vaksin(id_produk,nama,harga,stok,supplier,lokasi_rak,nomor_batch,date(tahun, bulan, hari),dosis,bentuk,suhu_min,suhu_max,suhu_saat_ini)

        # ==================
        # PSIKOTROPIKA
        # ==================

            elif pilihan == "4":

                nomor_batch = input("Nomor Batch : ")

                tahun = int(input("Tahun Exp : "))
                bulan = int(input("Bulan Exp : "))
                hari = int(input("Hari Exp : "))

                dosis = input("Dosis : ")
                bentuk = input("Bentuk Sediaan : ")

                nomor_resep = input("Nomor Resep : ")

                level_bahaya = input("Level Bahaya : ")

                produk = Psikotropika(id_produk,nama,harga,stok,supplier,lokasi_rak,nomor_batch,date(tahun, bulan, hari),dosis,bentuk,nomor_resep,level_bahaya)

        # ==================
        # ALAT KESEHATAN
        # ==================

            elif pilihan == "5":
                nomor_seri = input("Nomor Seri : ")

                tahun = int(input("Tahun Kalibrasi : "))
                bulan = int(input("Bulan Kalibrasi : "))

                hari = int(input("Hari Kalibrasi : "))
                kondisi = input("Kondisi : ")
                
                produk = AlatKesehatan(id_produk,nama,harga,stok,supplier,lokasi_rak,nomor_seri,date(tahun,bulan,hari),kondisi)

            else:
                print("Pilihan tidak valid")
                return
            daftar_produk.append(produk)

            print(f"\n{nama} berhasil ditambahkan")

        except ValueError:
            print("Input angka tidak valid")
            
        except Exception as e:
            print(f"Error : {e}")

    def hapus_produk(self, daftar_produk):
        print("\n===== DAFTAR PRODUK =====")
        if len(daftar_produk) == 0:
            print("Tidak ada produk")
            return
        for i, produk in enumerate(daftar_produk, start=1):
            print(
                f"{i}. {produk.id_produk} | "
                f"{produk.nama} | "
                f"Stok: {produk.stok}"
            )

        try:
            pilihan = int(
                input(
                    "\nPilih nomor produk yang akan dihapus : "
                )
            )

            if pilihan < 1 or pilihan > len(daftar_produk):

                print("Nomor tidak valid")
                return

            produk = daftar_produk[pilihan - 1]

            konfirmasi = input(
                f"Yakin ingin menghapus {produk.nama}? (y/n): "
            ).lower()

            if konfirmasi == "y":

                daftar_produk.remove(produk)

                print(f"{produk.nama} berhasil dihapus")

            else:
                print("Penghapusan dibatalkan")

        except ValueError:
            print("Input harus berupa angka")

    def lihat_laporan(self, daftar_produk):
        print("\n===== LAPORAN STOK =====")
        total = 0
        
        for produk in daftar_produk:
            print(f"{produk.nama:<20}"f"Stok : {produk.stok}")
            
            total += produk.stok
        print("-" * 30)
        print(f"Total Seluruh Stok : {total}")

    def akses_menu(self):
        while True:
            print("\n===== MENU ADMIN =====")
            print("1. Tambah User")
            print("2. Hapus User")
            print("3. Lihat User")
            print("4. Tambah Produk")
            print("5. Hapus Produk")
            print("6. Lihat Laporan")
            print("7. Logout")

            pilihan = input("Pilih menu: ")
            if pilihan == "1":
                self.tambah_user()
            elif pilihan == "":
                self.hapus_user
            elif pilihan == "":
                self.lihat_user
            elif pilihan == "4":
                print("Admin menambahkan produk")
            elif pilihan == "5":
                print("Admin menghapus produk")
            elif pilihan == "6":
                self.lihat_laporan()
            elif pilihan == "7":
                self.logout()
                break
            else:
                print("Menu tidak tersedia")
