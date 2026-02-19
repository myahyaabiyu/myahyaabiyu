
# CLASS PENGGUNA
class Pengguna:
    def __init__(self, nama, email, alamat, nim, password, prodi):
        self.nama = nama
        self.email = email
        self.alamat = alamat
        self.nim = nim
        self.password = password
        self.prodi = prodi
        self.daftar_pinjam = []

    def pinjam_buku(self, buku):
        if buku.status == "Tersedia":
            buku.ubah_status("Dipinjam")
            self.daftar_pinjam.append(buku)
            print(f"{self.nama} berhasil meminjam '{buku.judul}'")
        else:
            print(f"Buku '{buku.judul}' sedang dipinjam.")

    def kembalikan_buku(self, buku):
        if buku in self.daftar_pinjam:
            buku.ubah_status("Tersedia")
            self.daftar_pinjam.remove(buku)
            print(f"{self.nama} mengembalikan '{buku.judul}'")
        else:
            print("Buku tidak ada dalam daftar pinjaman.")

    def tampilkan_pinjam(self):
        print(f"\nDaftar buku yang dipinjam oleh {self.nama}:")
        if not self.daftar_pinjam:
            print("Tidak ada buku yang dipinjam.")
        else:
            for buku in self.daftar_pinjam:
                print("-", buku.judul)

