import pandas as pd
titanic = pd.read_csv("titanic.csv")
#affiche la colonne age
x = titanic[['age']].values  #.values, qui convertit la colonne en tableau NumPy
print(x)