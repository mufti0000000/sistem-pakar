# ----------------------------------------
# SISTEM PAKAR DIAGNOSA KONEKSI INTERNET
# METODE FORWARD CHAINING
# ----------------------------------------

# DATA GEJALA
gejala = {
    "G01": "Jaringan tidak terkoneksi",
    "G02": "Jaringan lambat",
    "G03": "Jaringan lambat hanya pada 1 PC",
    "G04": "Lalu lintas jaringan padat",
    "G05": "Tidak bisa membuka file dalam jaringan",
    "G06": "Printer tidak bisa mencetak",
    "G07": "Tombol power printer mati",
    "G08": "Printer tidak terhubung dengan benar",
    "G09": "Printer belum di-install di server",
    "G10": "Nama printer tidak ada dalam jaringan",
    "G11": "Lampu indikator switch mati",
    "G12": "Lampu indikator workstation mati",
    "G13": "Kabel tidak terpasang dengan baik",
    "G14": "Lampu indikator LAN Card mati",
    "G15": "IP Address statis",
    "G16": "Terdapat nama yang sama dalam jaringan",
    "G17": "Kesalahan setting Mikrotik",
    "G18": "Kesalahan setting DHCP"
}

# DATA SOLUSI
gangguan = {
    "E01": "Kabel atau LAN Card pada PC rusak",
    "E02": "Bandwidth tidak memadai",
    "E03": "Konfigurasi jaringan salah",
    "E04": "File sharing belum aktif",
    "E05": "Printer belum dinyalakan",
    "E06": "Printer belum dihubungkan ke server",
    "E07": "Setting printer di komputer salah",
    "E08": "Printer belum di-install di server",
    "E09": "Switch rusak",
    "E10": "Kabel longgar atau putus",
    "E11": "IP Address conflict",
    "E12": "Duplicate name exists on the network",
    "E13": "Limited or no connectivity"
}

# DATA FORWARD CHAINNING
rules = {
    "E01": ["G02", "G03", "G14"],
    "E02": ["G02", "G04"],
    "E03": ["G02"],
    "E04": ["G05"],
    "E05": ["G06", "G07"],
    "E06": ["G06", "G08"],
    "E07": ["G06", "G10"],
    "E08": ["G06", "G09"],
    "E09": ["G01", "G11", "G12"],
    "E10": ["G01", "G11", "G13"],
    "E11": ["G01", "G15"],
    "E12": ["G01", "G16"],
    "E13": ["G01", "G17", "G18"]
}

# INPUT GEJALA DARI USER
jawaban = {}
print("=== SISTEM PAKAR DETEKSI GANGGUAN JARINGAN LAN ===\n")

for kode, pertanyaan in gejala.items():
    jawab = input(f"Apakah terjadi kondisi berikut: {pertanyaan}? (y/n): ").lower()
    jawaban[kode] = True if jawab == "y" else False

# PROSES FORWARD CHAINING
hasil = None

for kode_gangguan, daftar_gejala in rules.items():
    if all(jawaban.get(g, False) for g in daftar_gejala):
        hasil = kode_gangguan
        break

# OUTPUT SISTEM
print("\n=== HASIL DIAGNOSA GANGGUAN LAN ===")

if hasil:
    print("Jenis gangguan jaringan LAN terdeteksi.")
    print("Gangguan:", gangguan[hasil])
else:
    print("Gangguan jaringan LAN tidak dapat ditentukan.")
    print("Disarankan melakukan pengecekan jaringan secara manual.")
