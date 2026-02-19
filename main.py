
# CLASS MAIN
class Main:
    @staticmethod
    def jalankan():
        perpustakaan = Perpustakaan_UIN("Perpustakaan Universitas")

        buku1 = Buku("Algoritma Pemrograman", "Rina Saputri", 2020,
                     "234-235-3626-3-6", "Basis Data", 153, "Indonesia", "Baik")

        buku2 = Buku("Digital System", "Budi Santoso", 2019,
                     "346-865-3463-86-8", "Informatic Digital", 532, "Indonesia", "Baik")

        buku3 = Buku("Penggunaan Media Digital", "Dewi Anggraini", 2020,
                     "753-346-3456-34-1", "Digital Sosial Media", 324, "Indonesia", "Baik")

        perpustakaan.tambah_buku(buku1)
        perpustakaan.tambah_buku(buku2)
        perpustakaan.tambah_buku(buku3)

        pengguna1 = Pengguna("Vicidior", "vicidior@gmail.com", "JL.Soekarno", 355, "vici123", "Teknik Informatika")
        pengguna2 = Pengguna("Timoty", "timoty@gmail.com", "Jl.Merdeka", 234, "ronald456", "Teknik Informatika")
        pengguna3 = Pengguna("Prabowo", "prabowo@gmail.com", "Jl.Sawit", 745, "wowo789", "Teknik Informatika")

        perpustakaan.tambah_pengguna(pengguna1)
        perpustakaan.tambah_pengguna(pengguna2)
        perpustakaan.tambah_pengguna(pengguna3)

        perpustakaan.tampilkan_buku()
        perpustakaan.tampilkan_pengguna()

        print("\n=== SIMULASI PEMINJAMAN ===")
        pengguna1.pinjam_buku(buku1)
        pengguna2.pinjam_buku(buku1)

        perpustakaan.tampilkan_buku()

        pengguna1.tampilkan_pinjam()
        pengguna3.tampilkan_pinjam()

        print("\n=== SIMULASI PENGEMBALIAN ===")
        pengguna1.kembalikan_buku(buku1)

        perpustakaan.tampilkan_buku()

