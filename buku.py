# CLASS BUKU
class Buku:
    def _init_(self, judul, penulis, tahun, isbn, penerbit, jumlah_halaman, bahasa, kondisi):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
        self.isbn = isbn              
        self.penerbit = penerbit 
        self.jumlah_halaman = jumlah_halaman 
        self.bahasa = bahasa
        self.kondisi = kondisi
        self.status = "Tersedia"

    def tampilkan_info(self):
        print(f"{self.judul} - {self.penulis} ({self.tahun}) | ISBN: {self.isbn} | "
              f"Penerbit: {self.penerbit} | Hal: {self.jumlah_halaman} | "
              f"Bahasa: {self.bahasa} | Kondisi: {self.kondisi} | Status: {self.status}")

    def ubah_status(self, status_baru):
        self.status = status_baru
