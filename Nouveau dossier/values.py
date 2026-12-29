import pandas as pd 

trig_values = pd.read_excel("Values.xls", sheet_name="Sheet1", index_col=None, na_values=['NA'])
#"Values.xls" : le fichier à lire.
#sheet_name="Sheet1" : la feuille (l'onglet en bas d'Excel) à lire.
#index_col=None : aucune colonne du fichier ne sert à nommer les lignes ; pandas les numérote 0, 1, 2… C'est le comportement par défaut.
#na_values=['NA'] : les cases contenant NA sont traitées comme des valeurs manquantes, affichées NaN. Pandas le fait déjà par défaut.
print(trig_values)