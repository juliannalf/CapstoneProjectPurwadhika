import mysql.connector
import statistics
import math
import matplotlib.pyplot as plt

#--------Connect ke Database-----------#
mydb = mysql.connector.connect(
    host="localhost",
    user="root", 
    password="Hahahahaha11",
    database="NilaiSiswa"    
)
mycursor = mydb.cursor()

#--------------------------------------------------CRUD-----------------------------------------------------------------------------------------------#
#----- Menu 1. Tampilkan Data --------#
def tampilkan_data():                                         # Membuat fungsi untuk menampilkan isi tabel dari database
    sql = "SELECT * FROM NilaiSiswa"                          # Membuat query SQL untuk mengambil semua data dari tabel
    mycursor.execute(sql)                                     # Run query SQL
    hasil = mycursor.fetchall()                               # Semua baris hasil query disimpan di variabel hasil dengan tipe data list of tuples

    if not hasil:                                             # Mengecek hasil query
        print("\nBelum ada data siswa.\n")                    # Jika kosong, maka akan menampilkan pesan ini
        return

    from tabulate import tabulate                             # Mengimpor library tabulate agar data muncul dalam bentuk table di terminal

             
    kolom = [desc[0] for desc in mycursor.description]        # Mengambil nama-nama kolom dari tabel langsung dari cursor

    print("\n=== DATA SISWA ===")                             # Menampilkan judul tabel di terminal
    print(tabulate(hasil, headers=kolom, tablefmt="grid"))    # Menampilkan data hasil, judul kolom sesuai nama kolom db, dan formatnya yang berbentuk kotak/grid
    print()

#----- Menu 2. Tambah Data --------#
def tambah_data():
    print("\n=== TAMBAH DATA SISWA ===")
    print("Ketik '0' kapan saja untuk kembali ke menu utama.\n")

    try:
        # Input nama
        nama = input("Masukkan nama siswa: ").strip()
        if nama == "0":  
            print("Batal tambah data, kembali ke menu utama.\n")
            return

        # Validasi nama hanya huruf dan spasi
        import re
        while not re.match(r'^[A-Za-z\s]+$', nama):
            print("Nama hanya boleh huruf dan spasi!")
            nama = input("Masukkan nama siswa: ").strip()
            if nama == "0":
                print("Batal tambah data, kembali ke menu utama.\n")
                return

        # Input nilai
        nilai = input("Masukkan nilai siswa (0-100): ").strip()
        if nilai == "0":
            print("Batal tambah data, kembali ke menu utama.\n")
            return

        try:
            nilai = int(nilai)
            if not (0 <= nilai <= 100):
                print("Nilai harus 0-100!")
                return
        except ValueError:
            print("Nilai harus angka bulat!")
            return

        # Query insert ke database
        sql = "INSERT INTO NilaiSiswa (nama, nilai) VALUES (%s, %s)"
        mycursor.execute(sql, (nama, nilai))
        mydb.commit()

        print("Data berhasil ditambahkan!\n")

    except Exception as e:
        print("Error:", e)

#----- Menu 3. Hapus Data --------#
def hapus_data():
    print("\n=== HAPUS DATA SISWA ===")

    tampilkan_data()  # Menampilkan semua data siswa terlebih dahulu                                
    try:
        print("Ketik '0' untuk kembali ke menu utama.")  # Pesan instruksi sebelum input
        id_hapus = input("Masukkan ID siswa yang ingin dihapus: ").strip()

        # Jika user memilih keluar
        if id_hapus == "0":
            print("Batal hapus data, kembali ke menu utama.\n")
            return

        # Query SQL untuk menghapus data berdasarkan ID
        sql = "DELETE FROM NilaiSiswa WHERE id = %s"
        mycursor.execute(sql, (id_hapus,))
        mydb.commit()

        # Cek apakah ada data yang berhasil dihapus
        if mycursor.rowcount > 0:
            print("Data berhasil dihapus!\n")
        else:
            print("ID tidak ditemukan.\n")

    except Exception as e:  # Jika ada error saat proses penghapusan
        print("Error:", e)

#------Menu 4. Update Data---------#
import re

def update_data():
    print("\n=== UPDATE DATA SISWA ===")
    tampilkan_data()  # Menampilkan data siswa yang ada
    try:
        print("Ketik '0' untuk kembali ke menu utama.")  # Instruksi jelas
        id_update = input("Masukkan ID siswa yang ingin diupdate: ").strip()

        # Jika user memilih keluar
        if id_update == "0":
            print("Batal update data, kembali ke menu utama.\n")
            return

        # Mengecek apakah ID siswa ada di database
        sql = "SELECT nama, nilai FROM NilaiSiswa WHERE id = %s"
        mycursor.execute(sql, (id_update,))
        row = mycursor.fetchone()

        # Jika ID tidak ditemukan, hentikan proses
        if not row:
            print("ID tidak ditemukan.\n")
            return

        # Menampilkan data lama siswa
        print(f"Data saat ini: {row[0]} - {row[1]}")

        # Input nama baru (opsional)
        print("Ketik '0' untuk batal update dan kembali ke menu utama.")
        nama_baru = input("Masukkan nama baru (kosongkan jika tidak ingin mengubah): ").strip()
        if nama_baru == "0":
            print("Batal update data, kembali ke menu utama.\n")
            return
        elif not nama_baru:
            # Jika kosong, pakai nama lama
            nama_baru = row[0]
        else:
            # Validasi: nama hanya huruf dan spasi
            while not re.match(r'^[A-Za-z\s]+$', nama_baru):
                print("Nama hanya boleh huruf dan spasi!")
                nama_baru = input("Masukkan nama baru (kosongkan jika tidak ingin mengubah): ").strip()
                if nama_baru == "0":
                    print("Batal update data, kembali ke menu utama.\n")
                    return
                if not nama_baru:
                    nama_baru = row[0]
                    break

        # Input nilai baru (opsional)
        print("Ketik '0' untuk batal update dan kembali ke menu utama.")
        nilai_baru = input("Masukkan nilai baru (kosongkan jika tidak ingin mengubah): ").strip()
        if nilai_baru == "0":
            print("Batal update data, kembali ke menu utama.\n")
            return
        elif not nilai_baru:
            # Jika kosong, pakai nilai lama
            nilai_baru = row[1]
        else:
            try:
                # Pastikan input bisa dikonversi ke integer
                nilai_baru = int(nilai_baru)
                # Validasi range nilai 0–100
                if not (0 <= nilai_baru <= 100):
                    print("Nilai harus 0-100, perubahan dibatalkan.")
                    return
            except ValueError:
                # Jika input bukan angka bulat
                print("Nilai harus angka bulat, perubahan dibatalkan.")
                return

        # Query untuk update data siswa
        sql = "UPDATE NilaiSiswa SET nama = %s, nilai = %s WHERE id = %s"
        mycursor.execute(sql, (nama_baru, nilai_baru, id_update))
        mydb.commit()

        # Konfirmasi berhasil
        print("Data berhasil diupdate!\n")

    except Exception as e:
        # Menangkap error jika terjadi masalah saat update
        print("Error:", e)

#------------------------------------------------ Menu 5. Hitung Statistik ------------------------------------------------------#
# Fungsi untuk mengambil semua nilai siswa dari tabel NilaiSiswa
def get_all_nilai():
    # Jalankan query SQL untuk mengambil kolom nilai
    mycursor.execute("SELECT nilai FROM NilaiSiswa")
    # Ambil semua hasil query dan ubah menjadi list nilai saja
    return [row[0] for row in mycursor.fetchall()]

# Fungsi untuk mengambil semua nama siswa dari tabel NilaiSiswa
def get_all_nama():
    # Jalankan query SQL untuk mengambil kolom nama
    mycursor.execute("SELECT nama FROM NilaiSiswa")
    # Ambil semua hasil query dan ubah menjadi list nama saja
    return [row[0] for row in mycursor.fetchall()]

# Fungsi untuk menghitung statistik nilai siswa
from tabulate import tabulate
import statistics

# Fungsi untuk mengambil semua nilai siswa dari tabel NilaiSiswa
def get_all_nilai():
    mycursor.execute("SELECT nilai FROM NilaiSiswa")
    return [row[0] for row in mycursor.fetchall()]

# Fungsi untuk mengambil semua nama siswa dari tabel NilaiSiswa
def get_all_nama():
    mycursor.execute("SELECT nama FROM NilaiSiswa")
    return [row[0] for row in mycursor.fetchall()]

# Fungsi untuk menghitung statistik nilai siswa
def hitung_statistik():
    nilai_list = get_all_nilai()

    if not nilai_list:
        print("Tidak ada data untuk dihitung.\n")
        return

    n = len(nilai_list)

    data = [
        ["Jumlah Data", n],
        ["Minimum", min(nilai_list)],
        ["Maksimum", max(nilai_list)],
        ["Range", max(nilai_list) - min(nilai_list)],
        ["Mean", f"{statistics.mean(nilai_list):.2f}"],
        ["Median", statistics.median(nilai_list)],
    ]

    # Modus
    try:
        data.append(["Modus", statistics.mode(nilai_list)])
    except statistics.StatisticsError:
        data.append(["Modus", "Tidak ada (semua unik)"])  

    # Varians & Standar Deviasi
    if n > 1:
        data.append(["Varians", f"{statistics.variance(nilai_list):.2f}"])
        data.append(["Standar Deviasi", f"{statistics.stdev(nilai_list):.2f}"])

    # Tampilkan tabel
    print("\n=== STATISTIK NILAI SISWA ===")
    print(tabulate(data, headers=["Statistik", "Nilai"], tablefmt="grid"))

#-------------------------------------------------------Visualisasi---------------------------------------------------------------------------#
# Fungsi untuk menampilkan menu visualisasi data nilai siswa
def visualisasi_data():
    # Ambil semua nilai siswa dari database
    nilai_list = get_all_nilai()
    # Ambil semua nama siswa dari database
    nama_list = get_all_nama()
    
    # Jika data kosong, hentikan fungsi
    if not nilai_list:
        print("Tidak ada data untuk divisualisasikan.\n")
        return
    
    # Cetak menu pilihan visualisasi
    print()
    print("-" * 29)
    print("--- MENU VISUALISASI DATA ---")
    print("-" * 29)
    print("0. Keluar dari Program")
    print("1. Histogram Nilai")
    print("2. Diagram Batang Nilai")
    print("3. Pie Chart Kelulusan")
    print("4. Boxplot Nilai")
    print("5. Line Chart Tren Nilai")
    print("6. Tampilkan Semua Grafik")
    print("7. Kembali ke Menu Utama")
    
    # Validasi input agar hanya menerima angka
    try:
        pilihan = int(input("Pilih jenis visualisasi (0-7): "))
    except ValueError:
        print("Masukkan angka yang valid!\n")
        return

    # Keluar dari program
    if pilihan == 0:
        print("Terima kasih, program selesai.")
        exit()
    # Kembali ke menu utama
    elif pilihan == 7:
        return
    # 1. Histogram Nilai
    elif pilihan == 1:
        plt.hist(nilai_list, bins=10, edgecolor='black', alpha=0.7)
        plt.title('Distribusi Nilai Siswa')
        plt.xlabel('Nilai')
        plt.ylabel('Frekuensi')
        plt.show()
    # 2. Diagram Batang Nilai
    elif pilihan == 2:
        plt.bar(nama_list, nilai_list, color='skyblue', alpha=0.8)
        plt.title('Nilai Siswa')
        plt.xlabel('Nama Siswa')
        plt.ylabel('Nilai')
        plt.xticks(rotation=45, ha='right')  # Rotasi agar label nama tidak bertumpuk
        plt.tight_layout()
        plt.show()
    # 3. Pie Chart Kelulusan
    elif pilihan == 3:
        batas_lulus = 70  # Nilai minimal untuk lulus
        lulus = sum(1 for x in nilai_list if x >= batas_lulus)  # Hitung jumlah yang lulus
        tidak_lulus = len(nilai_list) - lulus                   # Hitung jumlah yang tidak lulus
        plt.pie([lulus, tidak_lulus], labels=['Lulus', 'Tidak Lulus'],
                autopct='%1.1f%%', startangle=90,
                colors=['#4CAF50', '#F44336'])
        plt.title('Persentase Kelulusan')
        plt.show()
    # 4. Boxplot Nilai
    elif pilihan == 4:
        plt.boxplot(nilai_list, vert=True, patch_artist=True,
                    boxprops=dict(facecolor='skyblue', color='black'),
                    medianprops=dict(color='red'))
        plt.title('Boxplot Nilai Siswa')
        plt.ylabel('Nilai')
        plt.show()
    # 5. Line Chart Tren Nilai
    elif pilihan == 5:
        plt.plot(nama_list, nilai_list, marker='o', linestyle='-', color='blue')
        plt.title('Tren Nilai Siswa')
        plt.xlabel('Nama Siswa')
        plt.ylabel('Nilai')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.show()
    # 6. Menampilkan Semua Grafik Sekaligus
    elif pilihan == 6:
        plt.figure(figsize=(16, 10))  # Atur ukuran figure

        # Histogram
        plt.subplot(2, 3, 1)
        plt.hist(nilai_list, bins=10, edgecolor='black', alpha=0.7)
        plt.title('Distribusi Nilai Siswa')

        # Diagram Batang
        plt.subplot(2, 3, 2)
        plt.bar(nama_list, nilai_list, color='skyblue', alpha=0.8)
        plt.title('Nilai Siswa')
        plt.xticks(rotation=90)

        # Pie Chart Kelulusan
        plt.subplot(2, 3, 3)
        batas_lulus = 70
        lulus = sum(1 for x in nilai_list if x >= batas_lulus)
        tidak_lulus = len(nilai_list) - lulus
        plt.pie([lulus, tidak_lulus], labels=['Lulus', 'Tidak Lulus'],
                autopct='%1.1f%%', startangle=90,
                colors=['#4CAF50', '#F44336'])
        plt.title('Persentase Kelulusan')

        # Boxplot
        plt.subplot(2, 3, 4)
        plt.boxplot(nilai_list, vert=True, patch_artist=True,
                    boxprops=dict(facecolor='skyblue', color='black'),
                    medianprops=dict(color='red'))
        plt.title('Boxplot Nilai Siswa')

        # Line Chart
        plt.subplot(2, 3, (5, 6))
        plt.plot(nama_list, nilai_list, marker='o', linestyle='-', color='blue')
        plt.title('Tren Nilai Siswa')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, linestyle='--', alpha=0.6)

        # Sesuaikan tata letak agar rapi
        plt.tight_layout()
        plt.show()
    # Jika input salah
    else:
        print("Pilihan tidak valid!\n")

#----------------------------------------------------------Main Menu-------------------------------------------------------------------------------#
def main():
    while True:
        print()
        print("=" * 41)
        print("=== MENU PENGELOLAAN DATA NILAI SISWA ===")
        print("=" * 41)
        print("1. Tampilkan Data")
        print("2. Tambah Data")
        print("3. Hapus Data")
        print("4. Update Data")
        print("5. Hitung Statistik")
        print("6. Visualisasi Data")
        print("7. Keluar")

        try:
            pilihan = int(input("Pilih menu (1-7): "))
            if pilihan == 1:
                tampilkan_data()
            elif pilihan == 2:
                tambah_data()
            elif pilihan == 3:
                hapus_data()
            elif pilihan == 4:
                update_data()
            elif pilihan == 5:
                hitung_statistik()
            elif pilihan == 6:
                visualisasi_data()
            elif pilihan == 7:
                print("Terima kasih, program selesai.")
                break
            else:
                print("Pilihan tidak valid.\n")
        except ValueError:
            print("Masukkan angka yang valid!\n")

if __name__ == "__main__":
    main()
