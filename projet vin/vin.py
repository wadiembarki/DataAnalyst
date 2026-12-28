import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt


dossier_graphes = Path(__file__).parent / "graphes"
dossier_graphes.mkdir(exist_ok=True)


df = pd.read_csv(Path(__file__).parent / "vins.csv")
print(df)
#########################################################################################################
##  Explorer les données :
# 1- vérifier la taille, 
# 2- les types, 
# 3- les valeurs manquantes, 
# 4- les doublons et le nombre de vins par cépage.
#########################################################################################################
lignes, colonnes = df.shape
print("Le nombre de lignes est : ", lignes)
print("Le nombre de colonnes est : ", colonnes)
print(df.dtypes)
print("les valeurs manquantes : ",df.isna().sum().sum())
print("Les valeurs dupliqués : ",df.duplicated().sum())
print("Le nombre de vins par cépage : \n", df["target"].value_counts().sort_index())
#########################################################################################################
## la visualisation. : 
# 1- Préparez le terrain : importez matplotlib.pyplot et créez un sous-dossier graphes avec mkdir, comme dans le premier projet.
# 2- Diagramme à barres : le nombre de vins par cépage. Donnez à bar les index et les valeurs du résultat de value_counts.
# 3- Boîtes à moustaches : pour alcohol, color_intensity et proline, créez trois graphiques côte à côte avec subplots. Dans chacun, placez une boîte par cépage (filtrez df selon target).
# 4- Nuage de points : flavanoids en x et color_intensity en y. Faites une boucle sur les trois cépages, avec un scatter par tour et un label.
# 5- Finition : un titre, des noms d'axes, une légende, puis savefig avant show.
#########################################################################################################
## Diagramme a barres nombre de vins par cepage
plt.title("Nombre de vins par cépage")
plt.xlabel('Cépage')
plt.ylabel('Nombre de vins')

comptes = df["target"].value_counts().sort_index()
barres = plt.bar(comptes.index, comptes.values, color="skyblue", edgecolor="black")
plt.xticks(comptes.index)      # affiche seulement 0, 1 et 2
plt.bar_label(barres)          # écrit le nombre au-dessus de chaque barre

plt.savefig(dossier_graphes / "vins_par_cepage.png", dpi=150)
plt.show()

### boite moustaches
"""
# 1. L'alcool de chaque cépage
alcool0 = df[df['target'] ==0]['alcohol']
alcool1 = df[df['target'] ==1]['alcohol']
alcool2 = df[df['target'] ==2]['alcohol']

# 2. Trois boîtes côte à côte
plt.boxplot([alcool0, alcool1, alcool2])

# 3. Habillage
plt.xticks([1, 2, 3], ["Cépage 0", "Cépage 1", "Cépage 2"])
plt.title("Alcool selon le cépage")
plt.ylabel("Alcool (%)")
plt.savefig(dossier_graphes / "moustache_alcool.png", dpi=150)
plt.show()

"""
## Boîtes à moustaches par cépage
mesures = ["alcohol", "color_intensity", "proline"]

fig, axes = plt.subplots(1, 3, figsize=(14, 5))

for ax, mesure in zip(axes, mesures):
    groupes = []
    for cepage in [0, 1, 2]:
        groupes.append(df[df["target"] == cepage][mesure])

    ax.boxplot(groupes)
    ax.set_xticks([1, 2, 3], ["0", "1", "2"])
    ax.set_title(mesure)
    ax.set_xlabel("Cépage")

plt.tight_layout()
fig.savefig(dossier_graphes / "moustaches.png", dpi=150)
plt.show()

## Nuage de points : flavanoids et color_intensity
plt.figure(figsize=(8, 6))

for cepage, couleur in zip([0, 1, 2], ["b", "g", "r"]):
    groupe = df[df["target"] == cepage]
    plt.scatter(groupe["flavanoids"], groupe["color_intensity"],
                color=couleur, alpha=0.7, label=f"Cépage {cepage}")

plt.title("Flavonoïdes et intensité de la couleur")
plt.xlabel("Flavonoïdes (flavanoids)")
plt.ylabel("Intensité de la couleur (color_intensity)")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(dossier_graphes / "nuage_points.png", dpi=150)
plt.show()

################################################################################
#Étudier les corrélations : trouver les mesures qui apportent une information semblable.
# 1- Retirer target avant le calcul (avec drop). C'est la cible, et ses numéros 0, 1, 2 sont des étiquettes plutôt que des quantités.
# 2- Calculer la matrice de corrélation des 13 mesures (avec corr).
# 3- La dessiner en carte de chaleur avec imshow, comme dans le premier projet : couleurs de -1 à 1, noms des mesures sur les deux axes (tournés de 90° en bas) et une colorbar.
# 4- Repérer les paires fortes : les valeurs au-dessus de 0,7 ou sous -0,7, en ignorant la diagonale, qui vaut toujours 1.
# 5-Enregistrer l'image dans graphes, puis écrire une courte conclusion en commentaire.

################################################################################
## Étude des corrélations
mesures = df.drop(columns="target")    # 1. retirer la cible
corr = mesures.corr()                  # 2. matrice 13 x 13

# 3. Carte de chaleur
fig, ax = plt.subplots(figsize=(11, 9))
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

# 5. Enregistrer
plt.tight_layout()
fig.savefig(dossier_graphes / "correlations_vins.png", dpi=150)
plt.show()

# Conclusion : flavanoids est fortement lié à total_phenols (r = 0,86)
# et à od280/od315 (r = 0,79). Ces mesures sont en partie redondantes,
# mais on les garde toutes pour l'instant.
################################################################################################
## Préparer les données : 
#  1- séparer les mesures (X) de la cible (y), 
#  2- puis garder une partie des vins (par exemple 20 %) pour le test, avec les mêmes proportions de cépages.
#################################################################################################
## Préparation des données
from sklearn.model_selection import train_test_split

X = df.drop(columns="target")   # les 13 mesures
y = df["target"]                # le cépage à prédire

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,      # 20 % des vins pour le test
    stratify=y,         # mêmes proportions de cépages
    random_state=42     # même séparation à chaque exécution
)

print("\n--- Séparation des données ---")
print("Entraînement :", X_train.shape)
print("Test         :", X_test.shape)

print("\nCépages à l'entraînement :")
print(y_train.value_counts().sort_index())

print("\nCépages au test :")
print(y_test.value_counts().sort_index())
#################################################################################################
## Mettre à l'échelle : ramener les mesures à des échelles comparables, 
# en calculant les paramètres sur les données d'entraînement seulement.
#################################################################################################
## Mise à l'échelle
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

# fit_transform : calcule moyenne et écart-type sur l'entraînement, puis transforme
X_train_echelle = scaler.fit_transform(X_train)

# transform seulement : réutilise les paramètres de l'entraînement
X_test_echelle = scaler.transform(X_test)

print("\n--- Avant la mise à l'échelle ---")
print(X_train[["proline", "hue"]].describe().round(2))

print("\n--- Après la mise à l'échelle ---")
apres = pd.DataFrame(X_train_echelle, columns=X.columns)
print(apres[["proline", "hue"]].describe().round(2))
#################################################################################################
##Entraîner un premier modèle : les k plus proches voisins.
##
#################################################################################################
## Premier modèle : k plus proches voisins
from sklearn.neighbors import KNeighborsClassifier

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_echelle, y_train)      # entraînement

print("\n--- Modèle k plus proches voisins (k = 5) ---")

# Essai sur 5 vins de l'entraînement
predictions = knn.predict(X_train_echelle[:5])
print("Cépages prédits :", predictions)
print("Vrais cépages   :", y_train.iloc[:5].to_numpy())

print(f"Exactitude à l'entraînement : {knn.score(X_train_echelle, y_train):.2%}")

#################################################################################################
## Évaluer : mesurer l'exactitude et lire la matrice de confusion pour voir quels cépages sont confondus.
##
#################################################################################################
## Évaluation par validation croisée (sur l'entraînement seulement)
from sklearn.model_selection import cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

modele = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
predictions_cv = cross_val_predict(modele, X_train, y_train, cv=5)

exactitude = accuracy_score(y_train, predictions_cv)
matrice = confusion_matrix(y_train, predictions_cv)

print("\n--- Évaluation ---")
print(f"Exactitude : {exactitude:.2%}")
print(matrice)

ConfusionMatrixDisplay(matrice).plot(cmap="Blues")
plt.title("Matrice de confusion (validation croisée)")
plt.savefig(dossier_graphes / "confusion_knn.png", dpi=150)
plt.show()

#################################################################################################
## Comparer et régler : essayer un arbre de décision et une régression logistique,
#  et choisir le modèle et ses réglages par validation croisée sur les données d'entraînement.
##################################################################################################
## Comparaison et réglage des modèles (entraînement seulement)
from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression

candidats = {
    "k plus proches voisins": (
        make_pipeline(StandardScaler(), KNeighborsClassifier()),
        {"kneighborsclassifier__n_neighbors": [3, 5, 7, 9, 11, 13, 15]}
    ),
    "Arbre de décision": (
        DecisionTreeClassifier(random_state=42),
        {"max_depth": [2, 3, 4, 5, None]}
    ),
    "Régression logistique": (
        make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        {"logisticregression__C": [0.01, 0.1, 1, 10]}
    ),
}

print("\n--- Comparaison des modèles ---")
resultats = {}
for nom, (modele, reglages) in candidats.items():
    recherche = GridSearchCV(modele, reglages, cv=5)
    recherche.fit(X_train, y_train)
    resultats[nom] = recherche
    print(f"{nom} : {recherche.best_score_:.2%} avec {recherche.best_params_}")

meilleur_nom = max(resultats, key=lambda n: resultats[n].best_score_)
meilleur_modele = resultats[meilleur_nom].best_estimator_
print(f"\nModèle retenu : {meilleur_nom}")
#################################################################################################
## Comparer et régler : essayer un arbre de décision et une régression logistique,
#  et choisir le modèle et ses réglages par validation croisée sur les données d'entraînement.
##################################################################################################
#################################################################################################
## Comparer et régler : essayer un arbre de décision et une régression logistique,
#  et choisir le modèle et ses réglages par validation croisée sur les données d'entraînement.
#################################################################################################
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression

candidats = {
    "k plus proches voisins": (
        make_pipeline(StandardScaler(), KNeighborsClassifier()),
        {"kneighborsclassifier__n_neighbors": [3, 5, 7, 9, 11, 13, 15]}
    ),
    "Arbre de décision": (
        DecisionTreeClassifier(random_state=42),
        {"max_depth": [2, 3, 4, 5, None]}
    ),
    "Régression logistique": (
        make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        {"logisticregression__C": [0.01, 0.1, 1, 10]}
    ),
}

print("\n--- Comparaison des modèles ---")
resultats = {}
for nom, (modele, reglages) in candidats.items():
    recherche = GridSearchCV(modele, reglages, cv=5)
    recherche.fit(X_train, y_train)
    resultats[nom] = recherche
    print(f"{nom} : {recherche.best_score_:.2%} avec {recherche.best_params_}")

meilleur_nom = max(resultats, key=lambda n: resultats[n].best_score_)
meilleur_modele = resultats[meilleur_nom].best_estimator_
print(f"\nModèle retenu : {meilleur_nom}")

#################################################################################################
## Comparer et régler : essayer un arbre de décision et une régression logistique,
#  et choisir le modèle et ses réglages par validation croisée sur les données d'entraînement.
#################################################################################################

#################################################################################################
## Faire le test final : évaluer le modèle retenu sur les données de test.
##################################################################################################

## Faire le test final : évaluer le modèle retenu sur les données de test.
############################################################################
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

predictions_test = meilleur_modele.predict(X_test)

exactitude_test = accuracy_score(y_test, predictions_test)
matrice_test = confusion_matrix(y_test, predictions_test)

print("\n--- Test final ---")
print(f"Modèle     : {meilleur_nom}")
print(f"Exactitude : {exactitude_test:.2%}")
print(matrice_test)

ConfusionMatrixDisplay(matrice_test).plot(cmap="Greens")
plt.title(f"Test final : {meilleur_nom}")
plt.savefig(dossier_graphes / "confusion_test.png", dpi=150)
plt.show()