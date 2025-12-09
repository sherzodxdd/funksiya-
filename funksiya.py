# 1 - modul: 1 - misol -------------------------------------------------------------

# def kvadrat(son):
#     return son ** 2

# son = int(input("Sonni kiriting: "))
# print(f"{son} ning kvadrati: {kvadrat(son)}")

# # 1 - modul; 2 - misol

# def takrorla(matn, n):
#     return matn * n
# natija = takrorla(input("Matnni kiriting: "), int(input("Nechta takrorlash kerak: ")))
# print(natija)

# 1 - modul: 3 - misol -------------------------------------------------------------

# def juftmi(raqam):
#     if raqam % 2 == 0:
#         return True
#     else:
#         return False
# natija = juftmi(int(input("sonni kiriting:")))
# print(natija)

# 1 - modul; 4 - misol -------------------------------------------------------------

# def calculator(son1, son2, belgi):
#     if belgi == "+":
#         return f"Yig'indi: {son1 + son2}"
#     elif belgi == "-":
#         return f"Ayirma: {son1 - son2}"
#     elif belgi == "*":
#         return f"Kopaytma: {son1 * son2}"
#     elif belgi == "/":
#         return f"Bo'linma: {son1 / son2}"
#     else:
#         return f"Qiymat xato kiritildi"
# son1 = float(input("1-Sonni kiriting: "))
# son2 = float(input("2-Sonni kiriting: "))
# belgi = input("belgini kiriting: ")

# print(calculator(son1, son2, belgi))

# 1 - modul; 5 - misol -------------------------------------------------------------

# def uzunlik(matn):
#     return len(matn)
# matn = input("Matn kiriting: ")
# print(f"Matn uzunligi: {uzunlik(matn)} belgidan iborat")

# 1 - modul; 6 - misol -------------------------------------------------------------

# def musbatmi(son):
#     if son > 0:
#         return True
#     else:
#         return False
# natija = musbatmi(int(input("sonni kiriting:")))
# print(natija)

# 1 - modul; 7 - misol -------------------------------------------------------------

def modul(son):
    return abs(son)
son = float(input("Sonni kiriting: "))
print(f"{son} ning moduli: {modul(son)}")