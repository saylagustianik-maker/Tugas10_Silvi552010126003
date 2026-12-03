 main.py
# Program utama untuk menginput data mahasiswa dan menampilkan rekap nilai

import utils

def main():
   # List untuk menampung seluruh data lengkap mahasiswa
   rekap_mahasiswa = []
   # List khusus berisi tuple (nama, rata_rata) untuk mencari nilai max/min
   data_rata_rata = []

   # 1. Input jumlah mahasiswa
   jumlah = int(input("Masukkan jumlah mahasiswa: "))

   # 2. Input nama + 3 nilai untuk setiap mahasiswa
   for i in range(jumlah):
       print(f"\nData Mahasiswa ke-{i+1}:")
       nama = input("Nama  : ")
       tugas = float(input("Tugas : "))
       uts = float(input("UTS   : "))
       uas = float(input("UAS   : "))

       # 3. Hitung rata-rata dan status memakai modul utils.py
       rata2 = utils.hitung_rata_rata(tugas, uts, uas)
       status = utils.tentukan_status(rata2)

       # Simpan ke dalam list
       rekap_mahasiswa.append((nama, tugas, uts, uas, rata2, status))
       data_rata_rata.append((nama, rata2))

   # 4. Tampilkan tabel rekap
   print("\n=== REKAP NILAI MAHASISWA ===")
   print(f"{'Nama':<10} {'Tugas':<7} {'UTS':<7} {'UAS':<7} {'Rata2':<8} {'Status'}")
   for mhs in rekap_mahasiswa:
       print(f"{mhs[0]:<10} {mhs[1]:<7.0f} {mhs[2]:<7.0f} {mhs[3]:<7.0f} {mhs[4]:<8.2f} {mhs[5]}")

   # 5. Tampilkan mahasiswa nilai tertinggi & terendah
   if data_rata_rata:
       tertinggi = utils.nilai_tertinggi(data_rata_rata)
       terendah = utils.nilai_terendah(data_rata_rata)
       print("\n=== STATISTIK NILAI ===")
       print(f"Nilai Tertinggi : {tertinggi[0]} ({tertinggi[1]:.2f})")
       print(f"Nilai Terendah  : {terendah[0]} ({terendah[1]:.2f})")

if __name__ == "__main__":
   main()