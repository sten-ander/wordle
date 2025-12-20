import random

sõnad = ["kevad", "laine", "paber", "kaste", "tuule", "koera", "õunad", "piima", "soola", "leiba", "juust", "metsa", "linde", "kivid"]
salasõna = random.choice(sõnad)

print("Wordle (5 tähte, 6 katset) O on õige,  on vales kohas, X on vale")

for i in range(6):
    pakkumine = input("Sisesta sõna: ").lower()

    tulemus = ""
    for j in range(5):
        if pakkumine[j] == salasõna[j]:
            tulemus += "O"
        elif pakkumine[j] in salasõna:
            tulemus += ""
        else:
            tulemus += "X"

    print(tulemus)

    if pakkumine == salasõna:
        print("Võitsid!")
        break
else:
    print("Kaotasid! Õige sõna oli:", salasõna)