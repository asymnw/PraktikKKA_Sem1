
# ============================================================
#       CHATBOT INFORMASI PPDB SMK INFORMATIKA UTAMA
# ============================================================

# 1. Dictionary basis pengetahuan
basis_pengetahuan = {
    "jurusan": "SMK Informatika Utama menyediakan jurusan "
               "PPLG (Pengembangan Perangkat Lunak dan Gim).",

    "daftar": "Pendaftaran peserta didik baru dapat dilakukan "
              "melalui bagian administrasi sekolah.",

    "biaya": "Informasi biaya pendaftaran dan pendidikan dapat "
             "ditanyakan langsung kepada bagian administrasi sekolah.",

    "fasilitas": "Sekolah menyediakan fasilitas laboratorium "
                 "komputer untuk mendukung kegiatan pembelajaran.",

    "lokasi": "SMK Informatika Utama berlokasi di Indonesia. "
              "Silakan hubungi pihak sekolah untuk informasi "
              "alamat lengkap.",

    "laboratorium": "Laboratorium komputer digunakan untuk "
                   "praktik pemrograman, pengembangan aplikasi, "
                   "dan pembelajaran teknologi informasi."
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
