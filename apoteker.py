from pengguna import Pengguna
from resep import Resep

class Apoteker(Pengguna):
    def __init__(self, id_user, nama, no_hp, alamat, username, password, nomor_sip):
        super().__init__(id_user, nama, no_hp, alamat, username, password, "Apoteker")
        self.__nomor_sip = nomor_sip

    @property
    def nomor_sip(self):
        return self.__nomor_sip

    @nomor_sip.setter
    def nomor_sip(self, value):
        if value.strip():
            self.__nomor_sip = value


    def validasi_resep(self, daftar_produk):

        print("\n===== INPUT RESEP =====")
        id_resep = input("ID Resep : ")
        nama_dokter = input("Nama Dokter : ")
        nama_pasien = input("Nama Pasien : ")

        resep = Resep(
            id_resep,
            nama_dokter,
            nama_pasien
        )

        while True:
            print("\nDaftar Obat Yang Tersedia:")
            for produk in daftar_produk:
                if hasattr(produk, "nomor_resep"):
                    print(f"- {produk.nama}")

            nama_obat = input(
                "\nNama obat (ketik selesai untuk selesai): "
            )

            if nama_obat.lower() == "selesai":
                break

            ditemukan = False

            for produk in daftar_produk:
                if produk.nama.lower() == nama_obat.lower():

                    resep.tambah_obat(produk)

                    print(f"{produk.nama} berhasil ditambahkan ke resep")

                    ditemukan = True
                    break

            if not ditemukan:
                print("Obat tidak ditemukan")
                
        print("\n===== VALIDASI RESEP =====")
        resep.tampilkan_resep()

        print("\n===== HASIL VALIDASI =====")
        if len(resep.daftar_obat) == 0:
            print("✗ Resep tidak valid")
            print("Tidak ada obat dalam resep")

            return False

        for obat in resep.daftar_obat:
            if obat.stok <= 0:
                print(f"✗ {obat.nama} stok habis")
                return False

        print("✓ Resep valid")
        print("✓ Semua obat tersedia")
        print("✓ Resep dapat diproses")

        return True

    def cek_obat(self, daftar_produk):

        print("\n===== CEK OBAT =====")

        for produk in daftar_produk:

            print(
                f"""
    Nama          : {produk.nama}
    Harga         : {produk.harga}
    Stok          : {produk.stok}
    Supplier      : {produk.supplier}
    Lokasi Rak    : {produk.lokasi_rak}
    Status        : {produk.cek_kelayakan_jual()}
    """
            )

    def tambah_stok_produk(self, daftar_produk):

        nama_produk = input("Nama produk : ")
        try:

            jumlah = int(input("Jumlah tambahan : "))

        except ValueError:
            
            print("Jumlah harus angka")
            return
        for produk in daftar_produk:
            if produk.nama.lower() == nama_produk.lower():
                stok_lama = produk.stok
                produk.tambah_stok(jumlah)

                print("\n===== STOK BERHASIL =====")
                print(f"Produk : {produk.nama}")
                print(f"Stok Lama : {stok_lama}")
                print(f"Stok Baru : {produk.stok}")

                return

        print("Produk tidak ditemukan")

    def monitoring_suhu(self, daftar_produk):

        print("\n===== MONITORING SUHU =====")

        for produk in daftar_produk:

            if hasattr(produk, "cek_suhu_aman"):

                print(
                    f"""
    Nama Vaksin : {produk.nama}
    Suhu Saat Ini : {produk.suhu_saat_ini}
    Suhu Minimum : {produk.suhu_minimum}
    Suhu Maksimum : {produk.suhu_maksimum}
    """
                )

                if produk.cek_suhu_aman():

                    print("STATUS : AMAN")

                else:
                    print("STATUS : TIDAK AMAN")
   
    def update_suhu_vaksin(self, daftar_produk):
        
        print("\n===== DAFTAR VAKSIN =====")
        daftar_vaksin = []
        for produk in daftar_produk:
            if hasattr(produk, "update_suhu"):
                daftar_vaksin.append(produk)
                print(
                    f"{len(daftar_vaksin)}. {produk.nama}"
                )

        try:
            pilihan = int(
                input("Pilih vaksin : ")
            )
            vaksin = daftar_vaksin[pilihan - 1]
            suhu = float(
                input(
                    "Masukkan suhu baru : "
                )
            )

            vaksin.update_suhu(suhu)

            print(
                f"Suhu {vaksin.nama} berhasil diperbarui"
            )

            if vaksin.alarm_aktif:
                print("⚠️ ALARM AKTIF")
            else:
                print("Suhu aman")
        except (ValueError, IndexError):
            print("Input tidak valid")

    def monitoring_psikotropika(self,daftar_produk):
        print("\n===== MONITORING PSIKOTROPIKA =====")
        ditemukan = False
        for produk in daftar_produk:

            if hasattr(produk, "level_bahaya"):
                ditemukan = True
                print(f"\nNama : {produk.nama}")
                print(f"Level Bahaya : {produk.level_bahaya}")

                if len(produk.catatan_penggunaan) == 0:
                    print("Belum ada riwayat pengeluaran")

                else:
                    print("Riwayat Pengeluaran:")

                    for i, data in enumerate(produk.catatan_penggunaan,start=1):
                        print(f"{i}. {data}")

        if not ditemukan:
            print("Tidak ada produk psikotropika")

    def catat_pengeluaran_psikotropika(self, daftar_produk):

        print("\n===== PENGELUARAN PSIKOTROPIKA =====")

        for produk in daftar_produk:
            if hasattr(produk, "catat_pengeluaran"):
                print(f"- {produk.nama}")
        nama_produk = input(
            "\nNama psikotropika : "
        )
        for produk in daftar_produk:
            if (
                hasattr(produk, "catat_pengeluaran")
                and
                produk.nama.lower() == nama_produk.lower()
            ):
                try:
                    jumlah = int(
                        input("Jumlah keluar : ")
                    )
                    produk.catat_pengeluaran(
                        jumlah
                    )
                    print(
                        f"{jumlah} unit {produk.nama} berhasil dicatat"
                    )
                    return
                except ValueError:
                    print(
                        "Jumlah harus angka"
                    )
                    return
        print("Produk tidak ditemukan")
        

    def akses_menu(self):
        while True:
            print("\n===== MENU APOTEKER =====")
            print("1. Validasi Resep")
            print("2. Cek Obat")
            print("3. Tambah Stok")
            print("4. Monitoring Suhu")
            print("5. Update suhu vaksin")
            print("6. Monitoring psikotropika")
            print("7. Catat pengeluaran psikotropika")
            print("8. Logout")

            pilihan = input("Pilih menu: ")
            if pilihan == "1":
                self.validasi_resep()
            elif pilihan == "2":
                self.cek_obat()
            elif pilihan == "3":
                self.tambah_stok_produk()
            elif pilihan == "4":
                self.monitoring_suhu()
            elif pilihan == "5":
                self.update_suhu_vaksin()
            elif pilihan == "6":
                self.monitoring_psikotropika()
            elif pilihan == "7":
                self.catat_pengeluaran_psikotropika()
            elif pilihan == "8":
                self.logout()
                break
            else:
                print("Menu tidak tersedia")
