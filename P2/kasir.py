# kasir.py
# Tugas 1: kasir dengan diskon yang diketik pengguna dalam persen

# Input
nama = input(nama barang: ")
harga = int(input("harga satuan: "))
jumlah = int(input("jumlah beli: "))
persen = float(input("diskon (%): "))

# proses
total = harga * jumlah
diskon = total * persen / 100
bayar = total - diskon

# output
print(f"{nama} x{jumlah}")
print(f"total  : Rp.{total:,.0f}")
print(f"diskon : Rp.{diskon:,.0f}")
print(f"bayar  : Rp.{bayar:,.0f}")
                jumlah
