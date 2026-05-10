nama_file = input("Masukkan nama file: ")

try:
    file = open(nama_file, 'r')
    domain_count = {}

    for baris in file:
        if baris.startswith('From '):
            bagian = baris.split()
            email = bagian[1]
            domain = email.split('@')[1]

            domain_count[domain] = domain_count.get(domain, 0) + 1

    print("\nJumlah pesan per domain:")
    print(domain_count)

except FileNotFoundError:
    print("File tidak ditemukan.")