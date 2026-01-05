import sys
sys.path.append('.')
from nama_barang import makanan, snack, minuman, barang_rumah_tangga, bahan_masakan,tampilkan_jenis_barang


def tampilkan_barang(kategori, items):
    print(f"\nBarang {kategori}:")
    for i, (nama, harga) in enumerate(items.items(), 1):
        print(f"{i}. {nama} - Rp{harga}")


def pilih_barang(items):
    while True:
        try:
            pilihan = int(input("Pilih nomor barang: "))
            if 1 <= pilihan <= len(items):
                nama_barang = list(items.keys())[pilihan - 1]
                harga = items[nama_barang]
                return nama_barang, harga
            else:
                print("Pilihan tidak valid. Coba lagi.")
        except ValueError:
            print("Masukkan angka yang valid.")


def pilih_metode_pembayaran(total_harga):
    print("\nMetode Pembayaran:")
    print("1. Tunai")
    print("2. Debit")
    print("3. Qris")
    while True:
        try:
            pilihan = int(input("Pilih metode pembayaran: "))
            if pilihan == 1:
                while True:
                    try:
                        nominal = int(input("Masukkan nominal uang tunai: Rp"))
                        if nominal >= total_harga:
                            return "Tunai", nominal
                        else:
                            print("Uang tunai tidak cukup. Pembayaran gagal.")
                            return None, None
                    except ValueError:
                        print("Masukkan angka yang valid.")
            elif pilihan == 2:
                return "Debit", None
            elif pilihan == 3:
                return "Qris", None
            else:
                print("Pilihan tidak valid. Coba lagi.")
        except ValueError:
            print("Masukkan angka yang valid.")


def tampilkan_struk(daftar_barang, total_harga, metode):
    print("Selamat Datang di Informart")
    print("\n" + "="*30)
    print("         STRUK PEMBELIAN")
    print("="*30)
    from collections import Counter
    item_counts = Counter(daftar_barang)
    for (nama_barang, harga), count in item_counts.items():
        subtotal = harga * count
        print(f"{nama_barang} - {count} - Rp{subtotal}")
    print(f"Total Harga: Rp{total_harga}")
    print(f"Metode Pembayaran: {metode}")
    print("="*30)
    print("Terima kasih telah berbelanja!")
    print("Selamat Belanja di Informart")
    print("alamat Jalan Borobudur Nomor 35, Mojolangu, Kecamatan Lowokwaru, Kota Malang, Jawa Timur 65142")

def main():
    print("Selamat datang di Informart!")

    daftar_barang = []
    total_harga = 0

    while True:
        tampilkan_jenis_barang()

        while True:
            try:
                kategori_pilihan = int(input("Pilih jenis barang (1-5): "))
                if kategori_pilihan == 1:
                    tampilkan_barang("Makanan", makanan)
                    nama_barang, harga = pilih_barang(makanan)
                    break
                elif kategori_pilihan == 2:
                    tampilkan_barang("Snack", snack)
                    nama_barang, harga = pilih_barang(snack)
                    break
                elif kategori_pilihan == 3:
                    tampilkan_barang("Minuman", minuman)
                    nama_barang, harga = pilih_barang(minuman)
                    break
                elif kategori_pilihan == 4:
                    tampilkan_barang("Bahan masakan", bahan_masakan)
                    nama_barang, harga = pilih_barang(bahan_masakan)
                    break
                elif kategori_pilihan == 5:
                    tampilkan_barang("Barang Rumah Tangga", barang_rumah_tangga)
                    nama_barang, harga = pilih_barang(barang_rumah_tangga)
                    break
                else:
                    print("Pilihan tidak valid. Coba lagi.")
            except ValueError:
                print("Masukkan angka yang valid.")

        while True:
            try:
                quantity = int(input(f"Masukkan jumlah {nama_barang} yang ingin dibeli: "))
                if quantity > 0:
                    break
                else:
                    print("Jumlah harus lebih dari 0.")
            except ValueError:
                print("Masukkan angka yang valid.")

        for _ in range(quantity):
            daftar_barang.append((nama_barang, harga))
            total_harga += harga

        print(f"\n{nama_barang} ({quantity} pcs) ditambahkan. Total sementara: Rp{total_harga}")

        tambah_lagi = input("Apakah ingin menambah barang lain? (y/n): ").lower()
        if tambah_lagi != 'y':
            break

    print(f"\nTotal harga yang harus dibayar: Rp{total_harga}")
    metode, nominal = pilih_metode_pembayaran(total_harga)

    if metode is not None:
        tampilkan_struk(daftar_barang, total_harga, metode)

if __name__ == "__main__":
    main()
