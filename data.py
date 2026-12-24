import pandas as pd  # importe pandas
import numpy as np   # importe NumPy

s = pd.Series([1, 2, 3, np.nan, 5, 6, None])  # série de 7 valeurs, dont 2 manquantes

print(s.isnull())     # True si la valeur est manquante, sinon False
print()               # saute une ligne
print(s[s.isnull()])  # affiche seulement les valeurs manquantes
"""
s.mean() calcule la moyenne en ignorant les NaN : (1 + 2 + 3 + 5 + 6) / 5 = 3,4
int(...) coupe la partie décimale : 3
fillna(3) remplace chaque NaN par 3
"""
print(s.fillna(int(s.mean())))
print()
"""
Les positions 3 et 6 disparaissent, et les autres numéros ne changent pas.
Aucune des deux opérations ne modifie s. Pour conserver le résultat, place-le dans une variable :
"""
print(s.dropna())


###############################################################################################33
#Imputing missing data 
#################################################################################################
print('#Imputing missing data')
from sklearn.impute import SimpleImputer

s = [[1, 2, 3, np.nan, 5, 6, None]]    # 1 ligne, 7 colonnes

imp = SimpleImputer(missing_values=np.nan,strategy='mean')    # remplace par la moyenne

imp.fit([[1, 2, 3, 4, 5, 6, 7]])   # calcule la moyenne de chaque colonne

x = pd.Series(imp.transform(s).tolist()[0])  # remplit les trous, puis crée une série

print(x)

###############################################################################################33
#filtrer et selectionner les donnees
#################################################################################################
x = np.array([[[1, 2, 3], [4, 5, 6], [7, 8, 9],],
             [[11,12,13], [14,15,16], [17,18,19],],
             [[21,22,23], [24,25,26], [27,28,29]]])
print(x[1])  #retourne le deuxième bloc du tableau, car la numérotation commence à 0 le deuxiemme ligne

print(x[:,1]) #prend la ligne 1 (la deuxième) de chacun des 3 blocs.la deuximee colonne