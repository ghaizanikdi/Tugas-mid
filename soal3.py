# NIM  : 22615074
# Nama : Ghaizani Nur Afifah
# soal 3 - rekap nilai praktikum

def rekap(data):
    total = 0
    print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total += akhir
        print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")
    rata = total / len(data)
    print(f"Rata-rata nilai akhir kelas: {rata:.2f}")

print("=== Uji A ===")
rekap([("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)])
print("\n=== Uji B ===")
rekap([("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)])