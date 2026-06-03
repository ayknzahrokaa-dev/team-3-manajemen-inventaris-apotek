from pengguna import Pengguna
from transaksi import Transaksi

class Kasir(Pengguna):
    def __init__(self, id_user, nama, no_hp, alamat, username, password, kode_kasir):
        super().__init__(id_user, nama, no_hp, alamat, username, password, "Kasir")
        self.__kode_kasir = kode_kasir

    @property
    def kode_kasir(self):
        return self.__kode_kasir

    def proses_pembayaran(self, transaksi):
        if transaksi.total_harga == 0:
            print("Belum ada transaksi")
            return

        try:
            bayar = int(input(f"Total Rp{transaksi.total_harga}\nBayar : "))

            if bayar < transaksi.total_harga:
                print("Uang tidak cukup")
                return
            kembalian = bayar - transaksi.total_harga

            print("\n===== PEMBAYARAN =====")
            print(f"Total     : Rp{transaksi.total_harga}")
            print(f"Bayar     : Rp{bayar}")
            print(f"Kembalian : Rp{kembalian}")

        except ValueError:
            print("Input harus angka")

    def cetak_struk(self, transaksi):
        
        print("\n")
        print("=" * 40)
        print("          APOTEK RZMAF FARMA ")
        print("=" * 40)

        for produk, jumlah in transaksi.daftar_produk:

            subtotal = produk.harga * jumlah

            print(
                f"{produk.nama:<20}"
                f"{jumlah} x "
                f"{produk.harga:<8}"
                f"= Rp{subtotal}"
            )

        print("-" * 40)

        print(
            f"TOTAL : Rp{transaksi.total_harga}"
        )
        print("=" * 40)

    def transaksi_baru(self, daftar_produk):
        
        transaksi = Transaksi("TRX001")
        
        while True:
            nama_produk = input(
                "Nama produk (ketik selesai untuk keluar) : "
            )
            if nama_produk.lower() == "selesai":
                break

            try:
                jumlah = int(input("Jumlah : "))

            except ValueError:
                print("Jumlah harus angka")
                continue
            ditemukan = False
            
            for produk in daftar_produk:
                if produk.nama.lower() == nama_produk.lower():
                    transaksi.tambah_item(
                        produk,
                        jumlah
                    )
                    
                    ditemukan = True
                    break
                
            if not ditemukan:
                print("Produk tidak ditemukan")
                
        return transaksi

    def akses_menu(self):
        while True:
            print("\n===== MENU KASIR =====")
            print("1. Transaksi")
            print("2. Pembayaran")
            print("3. Cetak Struk")
            print("4. Logout")

            pilihan = input("Pilih menu: ")
            if pilihan == "1":
                self.transaksi_baru()
            elif pilihan == "2":
                self.proses_pembayaran()
            elif pilihan == "3":
                self.cetak_struk()
            elif pilihan == "4":
                self.logout()
                break
            else:
                print("Menu tidak tersedia")
