
# ============================================================
#       PROGRAM PENGOLAHAN NILAI AKHIR SISWA
#                  BAGIAN KURIKULUM
# ============================================================

# 1. Fungsi menghitung nilai akhir
def hitung_nilai_akhir(koding, logika, sikap):
    nilai_akhir = (koding * 0.50) + (logika * 0.30) + (sikap * 0.20)
    return nilai_akhir


# 2. Fungsi menentukan predikat
def tentukan_predikat(nilai_akhir, sikap):
    if sikap < 70:
        return "Tidak Lulus (Kendala Kehadiran/Sikap)"
    elif nilai_akhir >= 85:
        return "Sangat Kompeten"
    elif nilai_akhir >= 75:
        return "Kompeten"
    else:
        return "Belum Kompeten (Remedial)"


# 3. Program utama
print("=" * 60)
print("       PROGRAM PENGOLAHAN NILAI AKHIR SISWA")
print("                  BAGIAN KURIKULUM")
print("=" * 60)

jumlah_siswa = int(input("Masukkan jumlah siswa: "))

# Menyiapkan tempat penyimpanan data
data_siswa = []

# Perulangan input data siswa
for i in range(jumlah_siswa):
    print(f"\n--- INPUT DATA SISWA KE-{i + 1} ---")

    nama = input("Nama siswa             : ")
    koding = float(input("Nilai Praktik Koding   : "))
    logika = float(input("Nilai Logika AI        : "))
    sikap = float(input("Nilai Sikap/Kehadiran  : "))

    # Menghitung nilai akhir
    nilai_akhir = hitung_nilai_akhir(koding, logika, sikap)

    # Menentukan predikat
    predikat = tentukan_predikat(nilai_akhir, sikap)

    # Menyimpan data siswa
    data_siswa.append({
        "nama": nama,
        "koding": koding,
        "logika": logika,
        "sikap": sikap,
        "nilai_akhir": nilai_akhir,
        "predikat": predikat
    })


# 4. Menampilkan hasil rekapitulasi
print("\n" + "=" * 60)
print("          LAPORAN HASIL EVALUASI SISWA")
print("               BAGIAN KURIKULUM")
print("=" * 60)

print(f"\nJumlah siswa yang dievaluasi : {jumlah_siswa} siswa")

print("\n" + "-" * 60)
print("                  DETAIL HASIL SISWA")
print("-" * 60)

# Variabel penghitung predikat
sangat_kompeten = 0
kompeten = 0
belum_kompeten = 0
tidak_lulus = 0

# Menampilkan detail setiap siswa
for i, siswa in enumerate(data_siswa, start=1):

    print(f"\n[{i}] NAMA SISWA : {siswa['nama'].upper()}")
    print(f"    Nilai Praktik Koding  : {siswa['koding']}")
    print(f"    Nilai Logika AI       : {siswa['logika']}")
    print(f"    Nilai Sikap/Kehadiran : {siswa['sikap']}")

    print("    " + "-" * 35)
    print(f"    Nilai Akhir           : {siswa['nilai_akhir']:.2f}")
    print(f"    Status                : {siswa['predikat']}")

    # Menghitung jumlah setiap predikat
    if siswa["predikat"] == "Sangat Kompeten":
        sangat_kompeten += 1

    elif siswa["predikat"] == "Kompeten":
        kompeten += 1

    elif siswa["predikat"] == "Belum Kompeten (Remedial)":
        belum_kompeten += 1

    else:
        tidak_lulus += 1


# Menghitung total siswa lulus
jumlah_lulus = sangat_kompeten + kompeten


# 5. Menampilkan ringkasan kelulusan
print("\n" + "=" * 60)
print("                 RINGKASAN KELULUSAN")
print("=" * 60)

print(f"\nTotal Siswa             : {jumlah_siswa}")
print(f"Sangat Kompeten         : {sangat_kompeten}")
print(f"Kompeten                : {kompeten}")
print(f"Belum Kompeten          : {belum_kompeten}")
print(f"Tidak Lulus             : {tidak_lulus}")

print("\n" + "-" * 60)
print(f"TOTAL SISWA LULUS       : {jumlah_lulus} SISWA")
print(f"TOTAL SISWA TIDAK LULUS : {jumlah_siswa - jumlah_lulus} SISWA")

print("=" * 60)
print("             PROGRAM SELESAI")
print("=" * 60)
