# NIM  : 22615074
# Nama : Ghaizani Nur Afifah
# soal 1 - kartu peserta praktikum

def buat_kartu(nama, nim, kelas):
    nama = nama.strip().title()
    kelas = kelas.strip().upper()
    kode = kelas + "-" + nim[-3:]
    print(f"{'Nama':<6}: {nama}")
    print(f"{'NIM':<6}: {nim}")
    print(f"{'Kelas':<6}: {kelas}")
    print(f"{'Kode':<6}: {kode}")

print("=== Uji A ===")
buat_kartu("  ayu putri  ", "024005", " sti-a ")
print("\n=== Uji B ===")
buat_kartu(" bUDI santoso ", "024012", " sti-b ")