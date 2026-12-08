# NIM  : 22615074
# Nama : Ghaizani Nur Afifah
# soal 5 - arsip peserta praktikum

def arsip(peserta_awal, peserta_baru):
    nama_file = "peserta_praktikum.txt"
    teks_awal = "\n".join(peserta_awal) + "\n"

    with open(nama_file, "w", encoding="utf-8") as f:
        f.write(teks_awal)

    with open(nama_file, "a", encoding="utf-8") as f:
        f.write(peserta_baru + "\n")

    with open(nama_file, "r", encoding="utf-8") as f:
        isi = f.read()
    print(isi, end="")

print("=== Uji A ===")
arsip(["Ayu", "Budi", "Citra"], "Dinda")
print("\n=== Uji B ===")
arsip(["Eko", "Fani", "Gilang"], "Hana")