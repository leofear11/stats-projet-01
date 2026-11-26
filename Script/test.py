# Temps de reponse en ms (n = 40 requetes)
donnees = [59, 55, 48, 61, 42, 59, 40, 50, 51, 41,
85, 66, 33, 42, 46, 43, 47, 69, 111, 124,
36, 50, 69, 58, 73, 46, 28, 54, 39, 46,
53, 37, 187, 60, 68, 243, 70, 43, 73, 77]

# effectif total
n = len(donnees)

# Ordonner la série.
print(sorted(donnees))

# La valeur min de la série ordonnée
print(f"x-min : {min(donnees)}")

# La valeur max de la série ordonnée
print(f"x-min : {max(donnees)}")

# Effectif de la classe [0;40[
nb_0_40 = sum(1 for x in donnees if 0 <= x and x < 40)

# Effectif de la classe [40;50[
nb_40_50 = sum(1 for x in donnees if 40 <= x and x < 50)

# Effectif de la classe [50;60[
nb_50_60 = sum(1 for x in donnees if 50 <= x and x < 60)

# Effectif de la classe [60;80[
nb_60_80 = sum(1 for x in donnees if 60 <= x and x < 80)

# Effectif de la classe [80;260[
nb_80_260 = sum(1 for x in donnees if 80 <= x and x < 260)

print(f"Nombre entre 0 et 40 : {nb_0_40}, a-i : {40-0}, f-i : {nb_0_40/n}, d-i : {nb_0_40/(40-0)}, N-i : {0+nb_0_40}")
print(f"Nombre entre 40 et 50 : {nb_40_50}, a-i : {50-40}, f-i : {nb_40_50/n}, d-i : {nb_40_50/(50-40)}, N-i : {nb_40_50+nb_0_40}")
print(f"Nombre entre 50 et 60 : {nb_50_60}, a-i : {60-50}, f-i : {nb_50_60/n}, d-i : {nb_50_60/(60-50)}, N-i : {nb_50_60+nb_40_50+nb_0_40}")
print(f"Nombre entre 60 et 80 : {nb_60_80}, a-i : {80-60}, f-i : {nb_60_80/n}, d-i : {nb_60_80/(80-60)}, N-i : {nb_60_80+nb_50_60+nb_40_50+nb_0_40}")
print(f"Nombre entre 80 et 260 : {nb_80_260}, a-i : {260-80}, f-i : {nb_80_260/n}, d-i : {nb_80_260/(260-80)}, N-i : {nb_80_260+nb_60_80+nb_50_60+nb_40_50+nb_0_40}")


