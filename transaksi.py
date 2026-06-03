class Transaksi:

    def __init__(self, id_transaksi):
        self.__id_transaksi = id_transaksi
        self.__daftar_produk = []
        self.__total_harga = 0

    @property
    def id_transaksi(self):
        return self.__id_transaksi

    @property
    def daftar_produk(self):
        return self.__daftar_produk

    @property
    def total_harga(self):
        return self.__total_harga

    def tambah_item(self, produk, jumlah):

        try:

            if jumlah <= 0:
                raise ValueError("Jumlah harus lebih dari 0")

            if jumlah > produk.stok:
                raise ValueError("Stok tidak mencukupi")

            produk.kurangi_stok(jumlah)

            self.__daftar_produk.append((produk, jumlah))

            self.__total_harga += produk.harga * jumlah

            print(f"{produk.nama} berhasil ditambahkan")

        except ValueError as e:
            print(f"Error : {e}")

    def cetak_invoice(self):

        print("\n===== INVOICE =====")

        for produk, jumlah in self.__daftar_produk:

            subtotal = produk.harga * jumlah

            print(
                f"{produk.nama} x{jumlah} = Rp{subtotal}"
            )

        print(f"Total = Rp{self.__total_harga}")