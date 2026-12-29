
print("##########################################################")
print("## lecture de fichier complet")
print("##########################################################") 
with open("Colors.txt", 'r') as open_file :
    for observation in open_file:
        print('Lecture de data : ' +observation, end="")
print()
print("##########################################################")
print("## lire seulement les enregistrement pair ")
print("##########################################################")     
print()
n = 2
with open("Colors.txt", 'r') as open_file :
    for j, observation in enumerate(open_file):
        if j%n == 0 :
            print('Lecture de data : '+str(j) + ' Contenu ' +observation, end="")
##Échantionnage par hasard
print()
print("##########################################################")
print("Échantionnage au hasard")
print("##########################################################")
print()
from random import random
sample_size = 0.25
with open("Colors.txt", 'r') as open_file :
    for j, observation in enumerate(open_file):
        if random() <= sample_size :
            print('Lecture de data : '+str(j) + ' Contenu ' +observation, end="")