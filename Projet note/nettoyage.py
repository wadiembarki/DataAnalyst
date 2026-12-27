from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Lire le fichier CSV
df = pd.read_csv(Path(__file__).parent / "notes.csv")
print("#################################################################")
print("################    Nettoyage des données  ######################")
print("#################################################################")
print("Supprimer les doublons ")
propre = df.drop_duplicates().copy()
print("Lignes apres suppression des doublons : ", len(propre))
# Nombre de valeurs manquantes par colonne
print(df.isna().sum())
# Afficher seulement les lignes qui ont une valeur manquante
print(df[df.isna().any(axis=1)])
#remplacer les valeurs nan dans la colonne sommeil par la mediane
mediane = round(df["sommeil"].quantile(0.5), 2)
print(mediane)
df["sommeil"] = df["sommeil"].fillna(mediane)
print("les valeurs manquantes : ", df.isna().sum().sum())
# 3. Enregistrer dans un nouveau fichier
df.to_csv(Path(__file__).parent / "notes_propres.csv", index=False)

import matplotlib.pyplot as plt

df = df.drop_duplicates()

dossier_graphes = Path(__file__).parent / "graphes"
dossier_graphes.mkdir(exist_ok=True)

print("\n--- Statistiques descriptives ---")
print(df.describe().round(2))

print("\n--- Asymétrie ---")
print(df.skew().round(2))

####histograme
colonnes = ["heures", "absences", "sommeil", "travail", "note"]
for nom in colonnes :
    plt.hist(df[nom], bins=20, color='skyblue', edgecolor='black')
    plt.axvline(df[nom].mean(), color="r", linestyle="--", label="Moyenne")
    plt.axvline(df[nom].median(), color="g", linestyle=":", label="Médiane")
    plt.title(nom)
    plt.xlabel(nom)
    plt.ylabel("Effectif")
    plt.legend()
    plt.savefig(dossier_graphes / f"histogramme_{nom}.png", dpi=150)
    plt.show()

corr = df.corr()
print("\n--- Corrélations ---")
print(corr.round(2))

fig, ax = plt.subplots(figsize=(7, 6))
image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr)), corr.columns)
ax.set_yticks(range(len(corr)), corr.columns)

for i in range(len(corr)):
    for j in range(len(corr)):
        ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center")

fig.colorbar(image)
ax.set_title("Matrice de corrélation")
plt.tight_layout()
fig.savefig(dossier_graphes / "correlations.png", dpi=150)
plt.show()

    

