# persegi_panjang.py

# input
panjang = float(input("panjang (cm): "))
lebar = float(input("Lebar (cm): "))

#proses
luas = panjang * (panjang + lebar)
keliling = 2 * (panjang + lebar)

# output
print(f"luas     : {luas} cm2")
print(f"keliling : {keliling} cm")
