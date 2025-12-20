import random

sonad = ["kevad", "laine", "paber", "kaste", "tuule", "koera", "õunad", "piima", "soola", "leiba", "juust", "metsa", "linde", "kivid"]
salasona = random.choice(sonad)

print("Wordle (5 tähte, 6 katset) O on õige,  on vales kohas, X on vale")

for i in range(6):
    pakkumine = input("Sisesta sõna: ").lower()

    tulemus = ""
    for j in range(5):
        if pakkumine[j] == salasona[j]:
            tulemus += "O"
        elif pakkumine[j] in salasona:
            tulemus += ""
        else:
            tulemus += "X"

    print(tulemus)

    if pakkumine == salasona:
        print("Võitsid!")
        break
else:
    print("Kaotasid! Õige sõna oli:", salasona)