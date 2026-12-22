users = {
	"jeymsBond" : "agent007",
	"tony_stark": "ironman101",
 	"piterParker": "spider.12.12",
	"sherlock": "sher.l04"
	}

username = input("Username kiriting: ")
password = input("Password kiriting: ")

if username not in users:
    print("Bunday foydalanuvchi mavjud emas!")

elif users.get(username) == password:
    print("Hisobga kirdingiz!")    
else:
    print("Noto'g'ri parol!")    