
# ============================================================
# PROJET 1 : ANALYSE DES TEMPS DE REPONSE D'UN SERVEUR WEB
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# DONNEES : TEMPS DE REPONSE EN MILLISECONDES (40 REQUETES)
# ------------------------------------------------------------

donnees = [
    59, 55, 48, 61, 42, 59, 40, 50, 51, 41,
    85, 66, 33, 42, 46, 43, 47, 69, 111, 124,
    36, 50, 69, 58, 73, 46, 28, 54, 39, 46,
    53, 37, 187, 60, 68, 243, 70, 43, 73, 77
]

# ============================================================
# B1. PROGRAMMATION DE LA MEDIANE, DES QUARTILES ET DE LA
#     VARIANCE (KONIG-HUYGENS) SANS UTILISER NUMPY
# ============================================================

# a) Calcul de la mediane

def mediane(v):
    """Mediane d'une liste (traiter n pair et n impair)."""

    v = sorted(v)
    n = len(v)

    if n % 2 == 0:
        return (v[n//2 - 1] + v[n//2]) / 2
    else:
        return v[n//2]

# b) Calcul des quartiles

def quartiles(v):
    """Retourne Q1, mediane et Q3."""

    v = sorted(v)
    n = len(v)

    me = mediane(v)

    if n % 2 == 0:
        gauche = v[:n//2]
        droite = v[n//2:]
    else:
        gauche = v[:n//2]
        droite = v[n//2+1:]

    q1 = mediane(gauche)
    q3 = mediane(droite)

    return q1, me, q3

# c) Calcul de la variance avec la formule de König-Huygens

def variance(v):
    """Variance avec diviseur n."""

    n = len(v)

    moyenne = sum(v) / n

    return sum(x**2 for x in v) / n - moyenne**2

# d) Verification des fonctions avec Numpy

print("\n========== B1 : VERIFICATION DES FONCTIONS ==========")

print("Mediane :", mediane(donnees))

print("Variance :", variance(donnees))

print("Quartiles :", quartiles(donnees))


# ============================================================
# B2. CALCUL DE LA VARIANCE, ECART-TYPE, COEFFICIENT DE
#     VARIATION, ETENDUE, IQR ET GAMMA 1
# ============================================================

print("\n========== B2 : INDICATEURS STATISTIQUES ==========")

n = len(donnees)

# Calcul de la moyenne
moyenne = sum(donnees) / n

# Calcul des quartiles
q1, me, q3 = quartiles(donnees)

# Calcul de la variance
var = variance(donnees)

# Calcul de l'ecart-type
ecart_type = var ** 0.5

# Calcul du coefficient de variation
cv = ecart_type / moyenne

# Calcul de l'etendue
etendue = max(donnees) - min(donnees)

# Calcul de l'ecart interquartile
IQR = q3 - q1

# Calcul du moment centre d'ordre 3
m3 = sum((x - moyenne)**3 for x in donnees) / n

# Coefficient d'asymetrie de Fisher
g1 = m3 / ecart_type**3

# Affichage des resultats
print("Nombre de donnees :", n)
print("Moyenne :", moyenne)
print("Mediane :", me)
print("Q1 :", q1)
print("Q3 :", q3)
print("Variance :", var)
print("Ecart-type :", ecart_type)
print("Coefficient de variation :", cv)
print("Etendue :", etendue)
print("IQR :", IQR)
print("Coefficient d'asymetrie gamma1 :", g1)

# ============================================================
# B3. DETERMINER LES BORNES DE TUKEY ET LISTER LES
#     VALEURS ABERRANTES
# ============================================================

print("\n========== B3 : BORNES DE TUKEY ==========")

# Calcul de la borne inferieure
borne_inf = q1 - 1.5 * IQR

# Calcul de la borne superieure
borne_sup = q3 + 1.5 * IQR

# Recherche des valeurs aberrantes
aberrantes = [
    x for x in donnees
    if x < borne_inf or x > borne_sup
]

print("Borne inferieure :", borne_inf)
print("Borne superieure :", borne_sup)
print("Valeurs aberrantes :", aberrantes)

# ============================================================
# B4. RECALCULER LA MOYENNE, LA MEDIANE ET L'ECART-TYPE
#     SANS LES VALEURS ABERRANTES
# ============================================================

print("\n========== B4 : SANS VALEURS ABERRANTES ==========")

# Creation d'une nouvelle liste sans les valeurs aberrantes
donnees_sans = [
    x for x in donnees
    if x not in aberrantes
]

# Nombre de donnees restantes
n_sans = len(donnees_sans)

# Calcul de la nouvelle moyenne
moyenne_sans = sum(donnees_sans) / n_sans

# Calcul de la nouvelle mediane
mediane_sans = mediane(donnees_sans)

# Calcul de la nouvelle variance
variance_sans = variance(donnees_sans)

# Calcul du nouvel ecart-type
ecart_type_sans = variance_sans ** 0.5

# Affichage des resultats
print("Nombre de donnees restantes :", n_sans)
print("Nouvelle moyenne :", moyenne_sans)
print("Nouvelle mediane :", mediane_sans)
print("Nouvel ecart-type :", ecart_type_sans)

# ============================================================
# B5. PRODUIRE L'HISTOGRAMME ET LA BOITE A MOUSTACHES
#     EN NOIR ET BLANC
# ============================================================

print("\n========== B5 : GRAPHIQUES ==========")

# Definition des classes
bornes = [0, 40, 50, 60, 80, 260]

# Creation de deux graphiques
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# ------------------ 1. HISTOGRAMME ------------------

ax1.hist(
    donnees,
    bins=bornes,
    density=True,
    color="white",
    edgecolor="black",
    hatch="//"
)

ax1.set_xlabel("Temps de reponse (ms)")
ax1.set_ylabel("Densite")
ax1.set_title("Histogramme des temps de reponse")
ax1.grid(axis="y", linestyle="--", color="gray")

# ------------------ 2. BOITE A MOUSTACHES ------------------

# Determination des valeurs non aberrantes
valeurs_normales = [
    x for x in donnees
    if borne_inf <= x <= borne_sup
]

# Preparation des statistiques
stats = [{
    'label': 'Temps de reponse',
    'whislo': min(valeurs_normales),
    'q1': q1,
    'med': me,
    'q3': q3,
    'whishi': max(valeurs_normales),
    'fliers': aberrantes
}]

# Tracer la boite a moustaches
ax2.bxp(
    stats,
    vert=False,
    patch_artist=True,
    boxprops=dict(facecolor="white", edgecolor="black"),
    medianprops=dict(color="black", linewidth=2),
    whiskerprops=dict(color="black"),
    capprops=dict(color="black"),
    flierprops=dict(
        marker="o",
        markerfacecolor="white",
        markeredgecolor="black"
    )
)

ax2.set_xlabel("Temps de reponse (ms)")
ax2.set_title("Boite a moustaches")
ax2.grid(axis="x", linestyle="--", color="gray")

# ------------------ AFFICHAGE FINAL ------------------

plt.tight_layout()

# Enregistrement des graphiques
plt.savefig("projet1_graphiques.png", dpi=150)

# Affichage
plt.show()
