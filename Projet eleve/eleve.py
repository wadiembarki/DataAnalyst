import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt 
import numpy as np

dossier_graphes = Path(__file__).parent / "graphes"
dossier_graphes.mkdir(exist_ok=True)


df = pd.read_csv(Path(__file__).parent / "etudiants.csv")
#print(df)

#########################################################################################################
##  Explorer les données :
# 1- vérifier la taille, 
# 2- les types, 
# 3- les valeurs manquantes, 
# 4- les doublons et le nombre de vins par cépage.
#########################################################################################################
lignes, colonnes = df.shape
print("Le nombre de lignes (eleves) est : ", lignes)
print("Le nombre de colonnes est : ", colonnes)
compteur = 0
for i in df['reussite'] : 
    if i == 1 :
        compteur += 1    
print("Le nombre d'eleves qui ont reussis : ",compteur)
print("Le resultat global des eleves : \n", df["reussite"].value_counts().sort_index())
print(df.dtypes)
print("Les valeurs manquante : ", df.isna().sum().sum())
print("Les valeurts duppliqués : ",df.duplicated().sum())
#########################################################################################################
## La visualisation :
# 1- Préparer le terrain : importer matplotlib.pyplot et créer un sous-dossier graphes avec mkdir.
# 2- Diagramme à barres : le nombre d'élèves qui ont réussi et échoué (colonne reussite).
#    Donner à bar les index et les valeurs du résultat de value_counts.
# 3- Boîtes à moustaches : pour math, physique et francais, créer trois graphiques côte à côte
#    avec subplots. Dans chacun, placer une boîte pour les échecs et une pour les réussites
#    (filtrer df selon reussite).
# 4- Nuage de points : math en x et francais en y. Faire une boucle sur les deux résultats
#    (0 = échec, 1 = réussite), avec un scatter par tour, une couleur et un label.
# 5- Finition : un titre, des noms d'axes, une légende pour le nuage de points,
#    puis savefig avant show.
#########################################################################################################

# 1- Diagramme a barres nombre d'eleves qui ont reussis chaque examen
matieres = ["math", "physique", "francais", "anglais", "sport"]
comptes = []
for matiere in matieres:
    compteur = 0
    for note in df[matiere]:
        if note >= 50:
            compteur += 1
    comptes.append(compteur)

barres = plt.bar(matieres, comptes, color="skyblue", edgecolor="black")
plt.bar_label(barres)
plt.title("Réussite pour chaque matière")
plt.xlabel("Matière")
plt.ylabel("Nombre d'élèves qui ont réussi")
plt.savefig(dossier_graphes / "reussite_par_matiere.png", dpi=150)
plt.show()
### Boites a moustache
plt.boxplot(df[matieres], showmeans= True)
plt.xticks([1,2,3,4,5], matieres)
plt.axhline(50, color="r", linestyle="--", label="Seuil de réussite (50)")
plt.title("Distribution des notes par matière")
plt.xlabel("Matière")
plt.ylabel("Note")
plt.legend()
plt.savefig("moustaches_matieres.png", dpi=150)
plt.show()

# 4- Nuage de points : math en x et francais en y. Faire une boucle sur les deux résultats
#    (0 = échec, 1 = réussite), avec un scatter par tour, une couleur et un label.
"""
for resultat, couleur, nom in zip([0, 1], ["r", "g"], ["Échec", "Réussite"]):
    groupe = df[df["reussite"] == resultat]
    plt.scatter(groupe["math"], groupe["francais"], s=20, c=couleur, label=nom)

plt.title("Nuage de points : math et français")
plt.xlabel("Math")
plt.ylabel("Français")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(dossier_graphes / "nuage_points.png", dpi=150)
plt.show()

"""
for resultat, couleur, nom in zip([0, 1], ["r", "g"], ["Échec", "Réussite"]):
    groupe = df[df["reussite"] == resultat]
    plt.scatter(groupe["math"], groupe["francais"], s=20, c=couleur, label=nom)

# Droite de régression sur tous les élèves
pente, ordonnee = np.polyfit(df["math"], df["francais"], 1)
x = np.array([df["math"].min(), df["math"].max()])
plt.plot(x, pente * x + ordonnee, "k--",
         label=f"y = {pente:.2f}x + {ordonnee:.2f}")

plt.title("Nuage de points : math et français")
plt.xlabel("Math")
plt.ylabel("Français")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(dossier_graphes / "nuage_points.png", dpi=150)
plt.show()        
################################################################################
## Étudier les corrélations : trouver les matières qui apportent une information semblable.
# 1- Retirer reussite avant le calcul (avec drop). C'est la cible à prédire,
#    avec des étiquettes 0 = échec et 1 = réussite.
# 2- Calculer la matrice de corrélation des 5 matières (avec corr) :
#    math, physique, francais, anglais et sport.
# 3- La dessiner en carte de chaleur avec imshow : couleurs de -1 à 1, noms des
#    matières sur les deux axes (tournés de 90° en bas) et une colorbar.
# 4- Repérer les paires les plus fortes, en ignorant la diagonale, qui vaut
#    toujours 1. Utiliser 0,7 comme repère.
# 5- Enregistrer l'image dans graphes, puis écrire une courte conclusion en commentaire.
################################################################################
mesures = df.drop(columns= "reussite")
corr = mesures.corr()
print(corr)
#Carte de chaleur
fig, ax = plt.subplots(figsize=(7, 5))
image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr)), corr.columns, rotation=90)
ax.set_yticks(range(len(corr)), corr.columns)
fig.colorbar(image)
ax.set_title("Corrélations entre les mesures")
# 4. Paires fortes, sans la diagonale ni les répétitions
print("\n--- Paires fortement corrélées (|r| > 0,7) ---")
noms = corr.columns
for i in range(len(noms)):
    for j in range(i + 1, len(noms)):
        r = corr.iloc[i, j]
        if abs(r) > 0.7:
            print(f"{noms[i]} / {noms[j]} : {r:.2f}")
plt.tight_layout()
fig.savefig(dossier_graphes / "correlations_matieres.png", dpi=150)
plt.show()

################################################################################################
## Préparer les données :
#  1- Séparer les matières (X : math, physique, francais, anglais, sport)
#     de la cible (y : reussite).
#  2- Garder une partie des élèves (20 %, soit 40 élèves) pour le test, avec les
#     mêmes proportions de réussites et d'échecs (stratify).
################################################################################################
## Préparation des données
from sklearn.model_selection import train_test_split
X = df.drop(columns= "reussite")
y = df["reussite"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,      # 20 % des vins pour le test
    stratify=y,         # mêmes proportions de cépages
    random_state=42     # même séparation à chaque exécution
)

print("\n--- Séparation des données ---")
print("Entraînement :", X_train.shape)
print("Test         :", X_test.shape)

print("\n reussite à l'entraînement :")
print(y_train.value_counts().sort_index())

print("\n resussite au test :")
print(y_test.value_counts().sort_index())
