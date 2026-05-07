from collections import deque

# Inisialisasi antrian dan batas maksimal
antrian_pasien = deque()
max_antre = 30

def tambah_pasien():
    if len(antrian_pasien) < max_antre:
        nama = input("Masukkan nama pasien: ")
        antrian_pasien.append(nama)
        print(f"Pasien {nama} berhasil ditambahkan ke antrian.")
    else:
        print("Mohon maaf, antrian hari ini sudah penuh (Maksimal 30 pasien).")

def panggil_pasien():
    if antrian_pasien:
        pasien_dipanggil = antrian_pasien.popleft()
        print(f"Pasien dipanggil: {pasien_dipanggil}. Silakan menuju ruang dokter.")
    else:
        print("Antrian kosong, tidak ada pasien yang bisa dipanggil.")

def tampilkan_antrian():
    if antrian_pasien:
        print("\n=== Daftar Antrian Saat Ini ===")
        for i, nama in enumerate(antrian_pasien, 1):
            print(f"{i}. {nama}")
    else:
        print("Belum ada pasien dalam antrian.")

while True:
    print("\n--- Sistem Antrian Klinik ---")
    print("1. Tambah Data Antrian")
    print("2. Panggil Pasien")
    print("3. Tampilkan Data Antrian")
    print("4. Keluar")
        
    pilihan = input("Pilih menu (1-4): ")
        
    if pilihan == '1':
        tambah_pasien()
    elif pilihan == '2':
        panggil_pasien()
    elif pilihan == '3':
        tampilkan_antrian()
    elif pilihan == '4':
        print("Program selesai. Terima kasih.")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.")