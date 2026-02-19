
# CLASS PERPUSTAKAAN
class Perpustakaan_UIN:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []
        self.daftar_pengguna = []

    def tambah_buku(self, buku):
        self.daftar_buku.append(buku)

    def tambah_pengguna(self, pengguna):
        self.daftar_pengguna.append(pengguna)

    def tampilkan_buku(self):
        print("\n=== DAFTAR BUKU ===")
        for buku in self.daftar_buku:
            buku.tampilkan_info()

    def tampilkan_pengguna(self):
        print("\n=== DAFTAR PENGGUNA ===")
        for pengguna in self.daftar_pengguna:
            print(f"{pengguna.nama} - {pengguna.nim}")



