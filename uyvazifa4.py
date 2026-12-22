professions = {
    "Bill Gates": "Dasturchi",
    "Cristiano Ronaldo": "Futbolchi",
    "Elon Musk": "Tadbirkor",
    "Messi": "Futbolchi"
}

ism = input("Ism kiriting: ")

if ism in professions:
    print("Kasbi:", professions[ism])
else:
    print("Bunday shaxs topilmadi")