
# 1. Kafe menyusini yaratamiz
menu = {
    "osh": 25000,
    "somsa": 10000,
    "shashlik": 18000,
    "lagmon": 87000,
    "choy": 5000
}

# Menyuni chiqarish
print("===== KAFE MENYUSI =====")

for taom, narx in menu.items():
    print(taom, "-", narx, "so'm")

# Umumiy narx
jami = 0

# Buyurtma qabul qilish
n = int(input("\nNechta taom buyurtma qilasiz? "))

for i in range(n):
    taom = input("Taom nomini kiriting: ").lower()

    if taom in menu:
        miqdor = int(input("Miqdorini kiriting: "))

        jami += menu[taom] * miqdor

        print("Buyurtma qabul qilindi!")
    else:
        print("Bunday taom menyuda yo'q!")

# Natija
print("\n===== CHEK =====")
print("Umumiy to'lov:", jami, "so'm")
print("Xaridingiz uchun rahmat!")
