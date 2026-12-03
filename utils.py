utils.py
# Modul ini berisi fungsi-fungsi pembantu untuk mengolah data nilai mahasiswa

def hitung_rata_rata(tugas, uts, uas):
   """Menghitung nilai rata-rata dari tiga komponen nilai (Tugas, UTS, UAS)."""
   return (tugas + uts + uas) / 3

def tentukan_status(rata_rata):
   """Menentukan status kelulusan berdasarkan nilai rata-rata (KKM = 75)."""
   if rata_rata >= 75:
       return "Lulus"
   else:
       return "Tidak Lulus"

def nilai_tertinggi(data):
   """Mencari dan mengembalikan data mahasiswa dengan nilai rata-rata tertinggi."""
   # x[1] merujuk pada elemen nilai rata-rata di dalam tuple (nama, rata2)
   return max(data, key=lambda x: x[1])

def nilai_terendah(data):
   """Mencari dan mengembalikan data mahasiswa dengan nilai rata-rata terendah."""
   # x[1] merujuk pada elemen nilai rata-rata di dalam tuple (nama, rata2)
   return min(data, key=lambda x: x[1])