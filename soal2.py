# NIM  : 22615074
# Nama : Ghaizani Nur Afifah
# soal 2 - nota pembelian paket praktikum

def cetak_nota(produk, jumlah):
    nama, harga = produk
    subtotal = harga * jumlah
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0
    bayar = subtotal - diskon

    print(f"{'Paket':<10}: {nama}")
    print(f"{'Jumlah':<10}: {jumlah:>15}")
    print(f"{'Harga':<10}: {harga:>15,.2f}")
    print(f"{'Subtotal':<10}: {subtotal:>15,.2f}")
    print(f"{'Diskon':<10}: {diskon:>15,.2f}")
    print(f"{'Bayar':<10}: {bayar:>15,.2f}")

for produk, jumlah in [(("Paket Kabel", 25000), 5),
                       (("Paket Kabel", 25000), 6),
                       (("Paket Sensor", 37500.50), 4)]:
    print("-" * 28)
    cetak_nota(produk, jumlah)