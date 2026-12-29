import matplotlib.pyplot as plt
valeurs = [1, 5, 8, 9, 2, 0, 3, 10, 4, 7]
valeurs2 = [3, 8, 9, 2, 1, 2, 4, 7, 6, 6]
#####################################################
# ajout des axes
######################################################
plt.xlabel('entrées')
plt.ylabel('valeurs')
### ajout annotation
plt.annotate(xy=[7,10], text='Maximum')
plt.plot(valeurs, ':b') #najout choix de style de trace avec le 2eme parametre
plt.plot(valeurs2 , '--m') #ajout du couleur 3eme parametre
### ajout de legende 
plt.legend(['val1', 'Val2'], loc = 4)

#######################################################
# Stockage du diagramme dans un fichier
##############################
plt.ioff()  # désactive le mode interactif. Dans un script lancé normalement, il l'est déjà, donc cette ligne est inutile ici.
plt.savefig('diagrame.png', format = 'png')  #nregistre la figure en PNG dans le dossier courant du terminal, qui n'est pas forcément celui du script. format='png' est facultatif, car l'extension suffit.
plt.show()

#################################################
## Grille
#################################################
valeurs3 = [0, 5, 8, 9, 2, 0, 3, 10, 4, 7]

fig, ax1 = plt.subplots()
ax1.set_xlim([-0.5, 9.5])
ax1.set_ylim([-1, 11])
ax1.set_xticks(range(10))     # 0 à 9
ax1.set_yticks(range(11))     # 0 à 10
ax1.grid()

ax1.plot(valeurs3)
fig.savefig('diagramme_grille.png')
plt.show()