
vstup = open("day_1_input.txt").read()

pole_vstup = vstup.strip(" ").split("\n")

cetnost_vyskytu = {}

# for x in pole_vstup:
#     cetnost_vyskytu[x] = 0

# for x in pole_vstup:
#     if x in cetnost_vyskytu:
#         cetnost_vyskytu[x] += 1
#     else:
#         cetnost_vyskytu = 1

for x in pole_vstup:
    int(x)
    cetnost_vyskytu[x] = cetnost_vyskytu.get(x, 0) + 1

print(cetnost_vyskytu)

print(cetnost_vyskytu.items())

serazena_cetnost = sorted(cetnost_vyskytu.items(),key=lambda x: x[1], reverse=True)
# print("seřazená četnost: \n")
# print(serazena_cetnost)
prvni = serazena_cetnost[0]
druhe = serazena_cetnost[1]
treti = serazena_cetnost[2]
print("první tři: ", prvni, druhe, treti)

vysledek = 1
for x in prvni,druhe,treti:
    vysledek *= int(x[0])
    print(x[0])

print(vysledek)

# --- Part Two ---
serazene_od_nejmensi = sorted(cetnost_vyskytu.items(),key=lambda x: x[1], reverse=False)
prvni_male = serazene_od_nejmensi[0]
druhe_male = serazene_od_nejmensi[1]
treti_male = serazene_od_nejmensi[2]

vysledek_druha_cast = 1
for x in prvni_male, druhe_male, treti_male:
    vysledek_druha_cast *= int(x[0])

print(vysledek_druha_cast)
