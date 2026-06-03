from datetime import date

from obat_bebas import ObatBebas
from obat_resep import ObatResep
from vaksin import Vaksin
from psikotropika import Psikotropika
from alat_kesehatan import AlatKesehatan

from admin import Admin
from apoteker import Apoteker
from kasir import Kasir

from resep import Resep
from transaksi import Transaksi

from auth_service import AuthService
from inventory_service import InventoryService
from laporan_service import LaporanService

# ==========================
# OBJECT PRODUK
# ==========================
paracetamol = ObatBebas(
    id_produk="OB001",
    nama="Paracetamol",
    harga=5000,
    stok=50,
    supplier="PT Sehat",
    lokasi_rak="A1",
    nomor_batch="BATCH01",
    tanggal_kedaluwarsa=date(2026, 5, 20),
    dosis="500mg",
    bentuk_sediaan="Tablet",
    kategori_obat="Obat Bebas"
)

amoxicillin = ObatResep(
    id_produk="OB002",
    nama="Amoxicillin",
    harga=15000,
    stok=20,
    supplier="PT Farma",
    lokasi_rak="B1",
    nomor_batch="BATCH02",
    tanggal_kedaluwarsa=date(2025, 12, 20),
    dosis="250mg",
    bentuk_sediaan="Kapsul",
    nomor_resep="RSP001"
)

vaksin = Vaksin(
    id_produk="OB003",
    nama="Vaksin COVID",
    harga=100000,
    stok=10,
    supplier="PT Bio",
    lokasi_rak="FREEZER",
    nomor_batch="BATCH03",
    tanggal_kedaluwarsa=date(2027, 1, 1),
    dosis="1ml",
    bentuk_sediaan="Injeksi",
    suhu_minimum=2,
    suhu_maksimum=8,
    suhu_saat_ini=5
)

psikotropika = Psikotropika(
    id_produk="OB004",
    nama="Diazepam",
    harga=25000,
    stok=5,
    supplier="PT Medika",
    lokasi_rak="LEMARI KHUSUS",
    nomor_batch="BATCH04",
    tanggal_kedaluwarsa=date(2025, 11, 10),
    dosis="10mg",
    bentuk_sediaan="Tablet",
    nomor_resep="RSP002",
    level_bahaya="Tinggi"
)

thermometer = AlatKesehatan(
    id_produk="ALK001",
    nama="Thermometer Digital",
    harga=75000,
    stok=15,
    supplier="PT Alkes",
    lokasi_rak="C1",
    nomor_seri="SR001",
    tanggal_kalibrasi=date(2026, 1, 1),
    kondisi="Baik"
)

semua_produk = [paracetamol, amoxicillin, vaksin, psikotropika, thermometer]

# ==========================
# USER
# ==========================
admin = Admin(
    id_user="USR01",
    nama="Bintang",
    no_hp="082247497172",
    alamat="Riau",
    username="admin",
    password="admin123"
)

apoteker = Apoteker(
    id_user="USR02",
    nama="Rian, S.Farm",
    no_hp="08123456789",
    alamat="Pekanbaru",
    username="apoteker",
    password="apoteker123",
    nomor_sip="SIP001"
)

kasir = Kasir(
    id_user="USR03",
    nama="Siti",
    no_hp="08987654321",
    alamat="Padang",
    username="kasir",
    password="kasir123",
    kode_kasir="KSR001"
)

semua_user = [admin, apoteker, kasir]

# ==========================
# RESEP CONTOH
# ==========================

resep = Resep(
    "R001",
    "Dr. Andi",
    "Budi"
)

resep.tambah_obat(amoxicillin)

# ==========================
# MENU ADMIN
# ==========================

def menu_admin(admin_login):

    while True:

        print("\n===== MENU ADMIN =====")
        print("1. Tambah User")
        print("2. Hapus User")
        print("3. Lihat User")
        print("4. Tambah Produk")
        print("5. Hapus Produk")
        print("6. Laporan Stok")
        print("7. Logout")

        pilihan = input("Pilih menu : ")

        if pilihan == "1":

            admin_login.tambah_user(
                semua_user
            )

        elif pilihan == "2":

            admin_login.hapus_user(
                semua_user
            )

        elif pilihan == "3":

            admin_login.lihat_user(
                semua_user
            )

        elif pilihan == "4":

            admin_login.tambah_produk(
                semua_produk
            )

        elif pilihan == "5":

            admin_login.hapus_produk(
                semua_produk
            )

        elif pilihan == "6":

            admin_login.lihat_laporan(
                semua_produk
            )

        elif pilihan == "7":

            admin_login.logout()
            break

        else:

            print("Menu tidak tersedia")

# ==========================
# MENU APOTEKER
# ==========================

def menu_apoteker(apoteker_login):

    while True:

        print("\n===== MENU APOTEKER =====")
        print("1. Validasi Resep")
        print("2. Cek Obat")
        print("3. Tambah Stok")
        print("4. Monitoring Suhu")
        print("5. Update Suhu Vaksin")
        print("6. Monitoring Psikotropika")
        print("7. Catat pengeluaran Psikotropika")
        print("8. Logout")

        pilihan = input("Pilih menu : ")

        if pilihan == "1":

            apoteker_login.validasi_resep(semua_produk)

        elif pilihan == "2":

            apoteker_login.cek_obat(semua_produk)

        elif pilihan == "3":

            apoteker_login.tambah_stok_produk(semua_produk)

        elif pilihan == "4":

            apoteker_login.monitoring_suhu(semua_produk)

        elif pilihan == "5":

            apoteker_login.update_suhu_vaksin(semua_produk)

        elif pilihan == "6":

            apoteker_login.monitoring_psikotropika(semua_produk)
        
        elif pilihan == "7":
            apoteker_login.catat_pengeluaran_psikotropika(semua_produk)
        
        elif pilihan == "8":

            apoteker_login.logout()
            break

        else:

            print("Menu tidak tersedia")

# ==========================
# MENU KASIR
# ==========================

def menu_kasir(kasir_login):

    transaksi_aktif = None

    while True:

        print("\n===== MENU KASIR =====")
        print("1. Transaksi Baru")
        print("2. Pembayaran")
        print("3. Cetak Struk")
        print("4. Logout")

        pilihan = input("Pilih menu : ")

        if pilihan == "1":

            transaksi_aktif = (
                kasir_login.transaksi_baru(
                    semua_produk
                )
            )

        elif pilihan == "2":

            if transaksi_aktif:

                kasir_login.proses_pembayaran(
                    transaksi_aktif
                )

            else:

                print("Belum ada transaksi")

        elif pilihan == "3":

            if transaksi_aktif:

                kasir_login.cetak_struk(
                    transaksi_aktif
                )

            else:

                print("Belum ada transaksi")

        elif pilihan == "4":

            kasir_login.logout()
            break

        else:

            print("Menu tidak tersedia")

# ==========================
# LOGIN SYSTEM
# ==========================

while True:

    print("\n")
    print("=" * 40)
    print("   SISTEM INVENTARIS APOTEK")
    print("=" * 40)

    try:

        username = input("Username : ")
        password = input("Password : ")

        user_login = AuthService.login(
            semua_user,
            username,
            password
        )

        if user_login:

            print(
                f"\nSelamat datang {user_login.nama}"
            )

            if isinstance(
                user_login,
                Admin
            ):

                menu_admin(user_login)

            elif isinstance(
                user_login,
                Apoteker
            ):

                menu_apoteker(user_login)

            elif isinstance(
                user_login,
                Kasir
            ):

                menu_kasir(user_login)

        else:

            print(
                "Username atau password salah"
            )

    except KeyboardInterrupt:

        print("\nProgram dihentikan")
        break

    except Exception as e:

        print(
            f"Terjadi error : {e}"
        )

    ulang = input(
        "\nLogin kembali? (y/n) : "
    ).lower()

    if ulang != "y":

        print(
            "\nTerima kasih telah menggunakan sistem."
        )
        break
