
# ============================================================
#       CHATBOT INFORMASI PPDB SMK INFORMATIKA UTAMA
# ============================================================

# 1. Dictionary basis pengetahuan
basis_pengetahuan = {
    "jurusan": "SMK Informatika Utama menyediakan jurusan "
               "PPLG (Pengembangan Perangkat Lunak dan Gim).",

    "daftar": "Pendaftaran peserta didik baru dapat dilakukan "
              "melalui bagian administrasi sekolah.",

    "biaya": "SMK Informatika Utama adalah sekolah kejuruan 100%"
    " gratis (beasiswa penuh) yang dinaungi dan didanai oleh Yayasan Baitul Maal (YBM) PLN.",

    "fasilitas": "SMK Informatika Utama menyediakan fasilitas pembelajaran berbasis teknologi terkini "
    "yang mencakup laboratorium komputer, ruang kelas ber-AC, serta perpustakaan digital.",

    "lokasi": "SMK Informatika Utama berlokasi di Jl. JCC Kompleks PT.PLN P3B Jawa Bali No. 61, "
            "Kelurahan Krukut, Kecamatan Limo, Kota Depok, Jawa Barat.",

    "laboratorium": "SMK Informatika Utama memiliki 4 ruang Laboratorium Komputer dalam kondisi baik yang digunakan "
    "secara khusus untuk praktik pemrograman, jaringan, dan asesmen berbasis komputer."
}


# 2. Fungsi memproses pesan pengguna
def proses_pesan(kalimat):

    # Mengubah pesan menjadi huruf kecil
    kalimat = kalimat.lower()

    # 3. Memeriksa sapaan
    if "halo" in kalimat or "hai" in kalimat:
        return (
            "Halo! Selamat datang di Chatbot SMK Informatika Utama.\n"
            "Saya siap membantu memberikan informasi PPDB.\n\n"
            "Topik yang bisa ditanyakan:\n"
            "- Jurusan\n"
            "- Daftar\n"
            "- Biaya\n"
            "- Fasilitas\n"
            "- Lokasi\n"
            "- Laboratorium\n\n"
            "Silakan ketik pertanyaan Anda."
        )

    # 4. Memeriksa kata kunci dalam dictionary
    for kata_kunci in basis_pengetahuan:

        if kata_kunci in kalimat:
            return basis_pengetahuan[kata_kunci]

    # 5. Fallback response
    return (
        "Maaf, saya belum memahami pertanyaan Anda.\n"
        "Silakan tanyakan tentang jurusan, daftar, biaya, "
        "fasilitas, lokasi, atau laboratorium."
    )


# 6. Program utama
print("=" * 55)
print("       CHATBOT INFORMASI PPDB")
print("          SMK INFORMATIKA UTAMA")
print("=" * 55)

print("\nHalo! Saya chatbot informasi sekolah.")
print("Ketik 'halo' atau 'hai' untuk melihat daftar topik.")
print("Ketik 'keluar' untuk mengakhiri percakapan.")

# Perulangan percakapan
while True:

    pesan = input("\nAnda : ")

    # Memeriksa perintah keluar
    if pesan.lower() == "keluar":
        print("Bot  : Terima kasih telah menghubungi kami.")
        print("       Semoga informasi ini bermanfaat!")
        print("       Sampai jumpa.")
        break

    # Memproses pesan pengguna
    jawaban = proses_pesan(pesan)

    # Menampilkan jawaban chatbot
    print("\nBot  :", jawaban)

print("\nChatbot telah berhenti.")
