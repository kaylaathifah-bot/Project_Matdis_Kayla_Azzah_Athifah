
# SPELL CHECKER MENGGUNAKAN HASH TABLE

# 1. Kamus berisi 10 kata
kamus = [
    "komputer", "informasi", "program",
    "kampus", "algoritma", "database",
    "jaringan", "mahasiswa", "universitas",
    "pendidikan"
]

# 2. Membuat Hash Table dengan 20 slot
UKURAN = 20
hash_table = [None] * UKURAN

# 3. Fungsi Hash menggunakan nilai ASCII
def fungsi_hash(kata):
    nilai = sum(ord(huruf) for huruf in kata)
    return nilai % UKURAN

# 4. Menyimpan kata dengan Linear Probing
def tambah_kata(kata):
    indeks = fungsi_hash(kata)

    for i in range(UKURAN):
        posisi = (indeks + i) % UKURAN

        if hash_table[posisi] is None:
            hash_table[posisi] = kata
            return

        if hash_table[posisi] == kata:
            return

# 5. Mencari kata dalam Hash Table
def cari_kata(kata):
    indeks = fungsi_hash(kata)

    for i in range(UKURAN):
        posisi = (indeks + i) % UKURAN

        if hash_table[posisi] is None:
            return False

        if hash_table[posisi] == kata:
            return True

    return False

# 6. Memasukkan seluruh kata ke Hash Table
for kata in kamus:
    tambah_kata(kata)

# 7. Program utama
print("================================")
print("   HASIL PEMERIKSAAN EJAAN")
print("================================")
print("Jumlah kata dalam kamus =", len(kamus))
print("Ketik 'keluar' untuk mengakhiri.")

while True:
    kata = input("\nMasukkan kata: ").strip().lower()

    if kata == "keluar":
        print("Program selesai.")
        break

    elif kata == "":
        print("Masukkan kata terlebih dahulu.")

    elif cari_kata(kata):
        print(f"Kata '{kata}' ditemukan dalam kamus.")

    else:
        print(f"Kata '{kata}' tidak ditemukan dalam kamus.")
