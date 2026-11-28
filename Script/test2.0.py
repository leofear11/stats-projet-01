import numpy as np
import matplotlib.pyplot as plt

# Temps de reponse en ms (n = 40 requetes)
donnees = [59, 55, 48, 61, 42, 59, 40, 50, 51, 41,
85, 66, 33, 42, 46, 43, 47, 69, 111, 124,
36, 50, 69, 58, 73, 46, 28, 54, 39, 46,
53, 37, 187, 60, 68, 243, 70, 43, 73, 77]

n = len(donnees)

def mediane(v):
    """Mediane d'une liste (traiter n pair et n impair)."""
    v = sorted(v)
    n = len(v)
    # TODO
    return (v[n//2 - 1] + v[(n//2 - 1)+1]) / 2 if n % 2 == 0 else v[(n+1)//2 - 1]

def quartiles(v):
    """Retourne (Q1, Me, Q3) : Q1 et Q3 = medianes des deux moities
    (la mediane est exclue des moities si n est impair)."""
    v = sorted(v)
    n = len(v)

    # Médiane Q2 :
    Me = mediane(v)

    # L'indice du milieu du série
    milieu = n // 2
    # On partage la série en deux groupe de même effectif par slicing
    moitie_inf = v[:milieu] # Milieu exclu dans la moitié inférieure

    # On exclut la moitié si n est impaire
    moitie_sup = v[milieu:] if n % 2 == 0 else v[milieu+1:]

    Q1 = mediane(moitie_inf)
    Q3 = mediane(moitie_sup)

    return Q1, Me, Q3

def variance(v):
    """Variance (diviseur n) par la formule de Koenig-Huygens."""
    moyenne = sum(donnees) / n

    # somme aux carrés
    somme_carre = 0
    for x in donnees:
        somme_carre += x*x

    return somme_carre/n - moyenne*moyenne

# ---------------- Partie B : indicateurs ----------------
n = len(donnees)
moyenne = sum(donnees) / n
q1, me, q3 = quartiles(donnees)
var = variance(donnees)
ecart_type = var ** 0.5
cv = ecart_type / moyenne


# TODO : etendue, IQR, bornes de Tukey, valeurs aberrantes,
# coefficient d'asymetrie de Fisher g1
etendue = max(donnees) - min(donnees)

iqr = q3 - q1

bornes_tukey = []
bornes_tukey.append(q1 - 1.5 * iqr)
bornes_tukey.append(q3 + 1.5 * iqr)

# Chercher le moment d'ordre 3 symétrique
mu_3 = np.mean((np.array(donnees) - moyenne) ** 3)

fisher_g1 = mu_3 / (ecart_type ** 3)

# ---------------- Tableau par classes ----------------
bornes = [0, 40, 50, 60, 80, 260]
#
effectifs, _ = np.histogram(donnees, bins=bornes)
f_i = [x/n for x in effectifs]

# Cherchons l'effectifs cumulé
N_i = []
somme = 0
for x in list(effectifs):
    somme += x
    N_i.append(somme)

# Les fréquences cumulés
F_i = [x/n for x in N_i]

amplitudes = []
largeur = 0
bornes.reverse
for x in bornes:
    largeur = x - largeur
    if largeur != 0:
        amplitudes.append(largeur)

d_i = []
for x, y in zip(effectifs, amplitudes):
    d_i.append(x/y)

    
# TODO : frequenes f_i, frequences cumulees F_i, amplitudes, densites d_i
# ---------------- Sans valeurs aberrantes ----------------
# TODO : filtrer les donnees puis recalculer moyenne, mediane, ecart-type

donnees_filtrer = [x for x in donnees if x >= bornes_tukey[0] and x <= bornes_tukey[1]]

print(q1, me, q3)
print(var, ecart_type, cv, fisher_g1)
print(N_i, F_i)

moyenne_recalculer = sum(donnees_filtrer) / len(donnees_filtrer)
mediane_recalculer = mediane(donnees_filtrer)
ecart_type_recalculer = variance(donnees_filtrer) ** 0.5

print(f" -- Sans valeur aberrantes")
print(moyenne_recalculer, mediane_recalculer, ecart_type_recalculer)

# ---------------- Graphiques (noir et blanc) ----------------
# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
# ax1.hist(donnees, bins=bornes, density=True, color="white",
# edgecolor="black", hatch="//")
# ax1.set_xlabel("Temps de reponse (ms)")
# ax1.set_ylabel("Densite")
# ax1.set_title("Histogramme (classes d'amplitudes inegales)")
# ax2.boxplot(donnees, vert=False, whis=1.5)
# ax2.set_xlabel("Temps de reponse (ms)")
# ax2.set_title("Boite a moustaches")
# plt.tight_layout()
# plt.savefig("projet1_graphiques.png", dpi=150)
# plt.show()