from lxml import objectify  # importe l'outil qui lit les fichiers XML
import pandas as pd  # importe pandas (tableaux de données), sous le surnom pd

xml = objectify.parse('XMLData2.xml')  # lit et analyse le fichier XML
root = xml.getroot()  # récupère la balise principale, qui contient tout
df = pd.DataFrame(columns=('Number', 'String', 'Boolean'))  # crée un tableau vide à 3 colonnes

for i in range(0, 4):  # répète 4 fois, avec i = 0, 1, 2, 3
    obj = root.getchildren()[i].getchildren()  # prend les champs de l'enregistrement numéro i
    row = dict(zip(['Number', 'String', 'Boolean'], [obj[0].text, obj[1].text, obj[2].text]))  # associe chaque nom de colonne à sa valeur (texte)
    row_s = pd.Series(row)  # transforme ce dictionnaire en série pandas
    row_s.name = i  # donne le numéro i à la ligne
    row_s = row_s.to_frame().transpose()  # convertit la série en tableau d'une seule ligne
    df = pd.concat([df, row_s])  # ajoute cette ligne au bas du tableau

search = df.duplicated()  # True pour chaque ligne qui répète une ligne précédente
print(df)  # affiche le tableau
print(search)  # affiche le résultat de la recherche de doublons
#### suppression des doublons
print("df sans duplication")
print(df.drop_duplicates())