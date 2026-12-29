import pandas as pd

pd.set_option('display.width', 55)  # limite la largeur de l'affichage à 55 caractères

df = pd.DataFrame({'A': [0,0,0,0,0,1,1],   # crée un tableau
                   'B': [1,2,3,5,4,2,5],   # de 3 colonnes
                   'C': [5,3,4,1,1,2,3]})  # et 7 lignes
a_group_desc = df.groupby('A').describe()   # regroupe par A et calcule les statistiques 
print(a_group_desc)                           # affiche le résultat
"""
      B                                               C                                          
  count mean       std  min   25%  50%   75%  max count mean       std  min   25%  50%   75%  max
A                                                                                                
0   5.0  3.0  1.581139  1.0  2.00  3.0  4.00  5.0   5.0  2.8  1.788854  1.0  1.00  3.0  4.00  5.0
1   2.0  3.5  2.121320  2.0  2.75  3.5  4.25  5.0   2.0  2.5  0.707107  2.0  2.25  2.5  2.75  3.0
"""