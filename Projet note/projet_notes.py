from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Lire le fichier CSV
df = pd.read_csv(Path(__file__).parent / "notes.csv")

print("#################################################################")
print("################ Rapport des notes d'élèves #####################")
print("#################################################################")
lignes, colonnes = df.shape
print("Le nombre de lignes est : ", lignes)
print("Le nombre de colonnes est : ", colonnes)
print("Resumé de notre données : ")
print(df.info())
print("Données statistiques pour la colonne Heires : ")
print("le nombre total d'heures est : ", df["heures"].count())
print("La moyenne d'heures par etudiant est : ",round(df["heures"].mean(), 2))
print("L'ecart type est : ", round(df["heures"].std(), 2))
print("Le minimum d'heures est : ", df["heures"].min())
print("Le maximum d'heures est : ", df["heures"].max())
print("Le premier quatile est : ", round(df["heures"].quantile(0.25), 2))
print("La mediane est : ", round(df["heures"].quantile(0.5), 2))
print("Le troisieme quatile est : ", round(df["heures"].quantile(0.75), 2))
print(df.columns)
print(df.dtypes)
print(" boite a moustaches des heures d'etude ")
"""
plt.boxplot(df["heures"],  sym = 'gx', widths=0.75 , notch=True)
plt.show()

"""
plt.figure(figsize=(6, 5))
plt.boxplot(df["heures"].dropna(), showmeans=True)
plt.xticks([1], ["Heures"])
plt.title("Boîte à moustaches des heures d'étude")
plt.ylabel("Heures")
plt.grid(axis="y", alpha=0.3)
plt.savefig(Path(__file__).parent / "moustache_heures.png")
plt.show()

