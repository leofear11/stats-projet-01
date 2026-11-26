
#Projet1- Analyse des temps de reponse d'un serveur web
import numpy as np
import matplotlib.pyplot as plt

#Temps de reponse en ms (n =40 requetes)
donnees = [59,55,48,61,42,59,40,50,51,41,
85, 66, 33, 42, 46,43,47,69,111,124,
36, 50, 69, 58, 73,46,28,54,39,46,
53, 37, 187,60,68,243,70,43,73,77]


        ###B1. Programmation de la mediane, quartiles, variance (König–Huygens) sans utiliser numpy.medianninumpy.var,puisvérifiervosfonctionsavecnumpy.
            #a)La mediane.
def mediane(v):
    """Mediane d'une liste (traiter n pair et n impair)."""
    v = sorted(v)
    n = len(v)

    # Si n est pair, on fait la moyenne des deux valeurs centrales
    if n % 2 == 0:
        return (v[n//2 - 1] + v[n//2]) / 2
    # Si n est impair, on prend la valeur centrale
    else:
        return v[n//2]

            #b)Les quartiles.
def quartiles(v):
    """Retourne (Q1, Me, Q3) : Q1 et Q3 = medianes des deux moities
    (la mediane est exclue des moities si n est impair)."""
    v = sorted(v)
    n = len(v)

    # Calcul de la mediane
    me = mediane(v)

    # Separation de la liste en deux moities
    if n % 2 == 0:
        gauche = v[:n//2]
        droite = v[n//2:]
    else:
        gauche = v[:n//2]
        droite = v[n//2+1:]

    # Calcul des quartiles avec les medianes des deux moities
    q1 = mediane(gauche)
    q3 = mediane(droite)

    return q1, me, q3

            #c)La variance (König–Huygens).
def variance(v):
    """Variance (diviseur n) par la formule de Koenig-Huygens."""
    n = len(v)

    # Calcul de la moyenne
    moyenne = sum(v) / n

    # Formule de Koenig-Huygens : E(X²) - E(X)²
    return sum(x**2 for x in v) / n - moyenne**2


            #d)Verification des fonctions avec numpy.
print("Verification mediane :", mediane(donnees), np.median(donnees))
print("Verification variance :", variance(donnees), np.var(donnees))
print("Verification quartiles :", quartiles(donnees))
print("Verification numpy Q1 et Q3 :", np.percentile(donnees, [25, 75]))

        ###B2. Calcul de la variance,écart-type,coefficientdevariation,étendue, IQR,γ1.
        
#----------------Partie B : indicateurs---------------

n = len(donnees)
moyenne = sum(donnees)/n
q1, me, q3 = quartiles(donnees)
var = variance(donnees)
ecart_type = var ** 0.5
cv = ecart_type / moyenne

# Calcul de l'etendue : maximum - minimum
etendue = max(donnees) - min(donnees)

# Calcul de l'ecart interquartile
IQR = q3 - q1

# Calcul des bornes de Tukey
borne_inf = q1 - 1.5 * IQR
borne_sup = q3 + 1.5 * IQR

# Recherche des valeurs aberrantes
aberrantes = [x for x in donnees if x < borne_inf or x > borne_sup]

# Calcul du coefficient d'asymetrie de Fisher gamma1
m3 = sum((x - moyenne)**3 for x in donnees) / n
g1 = m3 / ecart_type**3


#----------------Tableau par classes---------------

bornes = [0, 40, 50, 60, 80, 260]
effectifs, _ = np.histogram(donnees, bins=bornes)

#TODO: frequences f_i, frequences cumulees F_i, amplitudes, densites d_i


#----------------Sans valeurs aberrantes---------------

#TODO: filtrer les donnees puis recalculer moyenne, mediane, ecart-type


#----------------Graphiques (noir et blanc)---------------

fig, (ax1, ax2) = plt.subplots(1,2,figsize=(10,4))

ax1.hist(donnees,bins=bornes,density=True,color="white",
edgecolor="black", hatch="//")

ax1.set_xlabel("Temps de reponse (ms)")
ax1.set_ylabel("Densite")
ax1.set_title("Histogramme (classes d'amplitudes inegales)")

ax2.boxplot(donnees, vert=False, whis=1.5)
ax2.set_xlabel("Temps de reponse (ms)")
ax2.set_title("Boite a moustaches")

plt.tight_layout()
plt.savefig("projet1_graphiques.png",dpi=150)
plt.show()
