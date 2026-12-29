import matplotlib.pyplot as plt
###############digaramme a barre
valeurs = [5, 8, 9, 10, 4, 7]
largeurs = [0.7, 0.8, 0.7, 0.7, 0.7, 0.7]
couleurs = ['b', 'r', 'b','b','b','b']
plt.bar(range(0,6), valeurs, width= largeurs, color = couleurs, align = 'center')
"""
* range(0,6) donne la position des barres sur l'axe horizontal (0 à 5).
* valeurs donne leur hauteur : 5, 8, 9, 10, 4 et 7.
* width=largeurs fixe la largeur de chaque barre. La deuxième (0.8) est un peu plus large que les autres (0.7).
* color=couleurs colore chaque barre : toutes sont bleues ('b'), sauf la deuxième, en rouge ('r').
* align='center' centre chaque barre sur sa position. C'est la valeur par défaut.
"""
#plt.xticks(range(6), ['A', 'B', 'C', 'D', 'E', 'F'])
plt.title('Mon premier histogramme')
plt.ylabel('Valeurs')
plt.show()
###### histogrammes pour les distributuins         
import numpy as np

# 1000 valeurs suivant une loi normale (moyenne 70, écart-type 10)
rng = np.random.default_rng(42)
notes = rng.normal(loc=70, scale=10, size=1000)

plt.hist(notes, bins=20, color='skyblue', edgecolor='black',label='Données de test')
plt.axvline(notes.mean(), color='r', linestyle='--', label='Moyenne')
plt.axvline(np.median(notes), color='g', linestyle=':', label='Médiane')

plt.title('Distribution des notes')
plt.xlabel('Note')
plt.ylabel('Effectif')
plt.legend()
plt.show()

###3 Boites moustaches pour les groupes
spread = 100 * np.random.rand(100)  ## contient un jeu de valeurs aleatoire de 0 a 100
center = np.ones(50) * 50 # genere 50 valeurs directement au centre de la plage  de 50
flier_high = 100 * np.random.rand(10) + 100 # simule les valeurs abreante entre 100 et 200
flier_low = -100 * np.random.rand(10) # simule les valeurs aberrantes entre 0 et 100
data  = np.concatenate((spread, center, flier_high, flier_low))
plt.boxplot(data, sym = 'gx', widths=0.75 , notch=True)
plt.show()
### nuages de points

heures = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
notes = [52, 55, 63, 66, 70, 73, 79, 80, 88, 91]

plt.scatter(heures, notes, color='b')

plt.title("Notes selon les heures d'étude")
plt.xlabel("Heures d'étude")
plt.ylabel('Note')
plt.grid(alpha=0.3)
plt.show()
##### correlations # Coefficient de corrélation
r = np.corrcoef(heures, notes)[0, 1]
print(f"Coefficient de corrélation : {r:.3f}")

p = np.poly1d(np.polyfit(heures, notes, 1))

plt.scatter(heures, notes, color='b')
plt.plot(heures, p(heures), 'r--', label=f"Tendance (r = {r:.3f})")
plt.title("Notes selon les heures d'étude")
plt.xlabel("Heures d'étude")
plt.ylabel("Note")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
