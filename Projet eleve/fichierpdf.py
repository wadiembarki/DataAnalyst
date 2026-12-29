import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

dossier = Path(__file__).parent
dossier_graphes = dossier / "graphes"
dossier_graphes.mkdir(exist_ok=True)

df = pd.read_csv(dossier / "etudiants.csv")
pdf = PdfPages(dossier / "rapport.pdf")
texte_rapport = []


def afficher(*elements):
    """Affiche à l'écran et garde le texte pour le PDF."""
    print(*elements)
    texte_rapport.append(" ".join(str(e) for e in elements))


def sauvegarder(nom):
    """Enregistre la figure courante en PNG et l'ajoute au PDF."""
    plt.tight_layout()
    plt.savefig(dossier_graphes / nom, dpi=150)
    pdf.savefig()


##  Explorer les données : taille, types, valeurs manquantes, doublons, réussites
lignes, colonnes = df.shape
afficher("Le nombre de lignes (élèves) est :", lignes)
afficher("Le nombre de colonnes est :", colonnes)
compteur = 0
for i in df["reussite"]:
    if i == 1:
        compteur += 1
afficher("Le nombre d'élèves qui ont réussi :", compteur)
afficher("Le résultat global des élèves :\n", df["reussite"].value_counts().sort_index())
afficher(df.dtypes)
afficher("Les valeurs manquantes :", df.isna().sum().sum())
afficher("Les lignes dupliquées :", df.duplicated().sum())

## 1- Diagramme à barres : réussites par matière
matieres = ["math", "physique", "francais", "anglais", "sport"]
comptes = []
for matiere in matieres:
    compteur = 0
    for note in df[matiere]:
        if note >= 50:
            compteur += 1
    comptes.append(compteur)

plt.figure()
barres = plt.bar(matieres, comptes, color="skyblue", edgecolor="black")
plt.bar_label(barres)
plt.title("Réussite pour chaque matière")
plt.xlabel("Matière")
plt.ylabel("Nombre d'élèves qui ont réussi")
sauvegarder("reussite_par_matiere.png")
plt.show()

## 2- Boîtes à moustaches par matière
plt.figure()
plt.boxplot(df[matieres], showmeans=True)
plt.xticks([1, 2, 3, 4, 5], matieres)
plt.axhline(50, color="r", linestyle="--", label="Seuil de réussite (50)")
plt.title("Distribution des notes par matière")
plt.xlabel("Matière")
plt.ylabel("Note")
plt.legend()
sauvegarder("moustaches_matieres.png")
plt.show()

## 3- Boîtes à moustaches : échecs et réussites
fig, axes = plt.subplots(1, 3, figsize=(12, 5))
for ax, matiere in zip(axes, ["math", "physique", "francais"]):
    groupes = [df[df["reussite"] == r][matiere] for r in [0, 1]]
    ax.boxplot(groupes)
    ax.set_xticks([1, 2], ["Échec", "Réussite"])
    ax.set_title(matiere)
    ax.set_ylabel("Note")
sauvegarder("moustaches_resultat.png")
plt.show()

## 4- Nuage de points : math et français
plt.figure()
for resultat, couleur, nom in zip([0, 1], ["r", "g"], ["Échec", "Réussite"]):
    groupe = df[df["reussite"] == resultat]
    plt.scatter(groupe["math"], groupe["francais"], s=20, c=couleur, label=nom)
plt.title("Nuage de points : math et français")
plt.xlabel("Math")
plt.ylabel("Français")
plt.legend()
plt.grid(alpha=0.3)
sauvegarder("nuage_points.png")
plt.show()

## Corrélations entre les matières
corr = df.drop(columns="reussite").corr()
afficher("\n--- Corrélations ---")
afficher(corr.round(2))

fig, ax = plt.subplots(figsize=(7, 5))
image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr)), corr.columns, rotation=90)
ax.set_yticks(range(len(corr)), corr.columns)
fig.colorbar(image)
ax.set_title("Corrélations entre les matières")

afficher("\n--- Paires fortement corrélées (|r| > 0,7) ---")
noms = corr.columns
trouve = False
for i in range(len(noms)):
    for j in range(i + 1, len(noms)):
        r = corr.iloc[i, j]
        if abs(r) > 0.7:
            afficher(f"{noms[i]} / {noms[j]} : {r:.2f}")
            trouve = True
if not trouve:
    afficher("Aucune paire ne dépasse 0,7.")
sauvegarder("correlations_matieres.png")
plt.show()

## Dernière page du PDF : les résultats textuels
fig = plt.figure(figsize=(8.5, 11))
fig.text(0.08, 0.95, "Résultats", fontsize=16, weight="bold")
fig.text(0.08, 0.91, "\n".join(texte_rapport), fontsize=9,
         family="monospace", va="top")
pdf.savefig(fig)
plt.close(fig)
pdf.close()
print("\nPDF créé :", dossier / "rapport.pdf")