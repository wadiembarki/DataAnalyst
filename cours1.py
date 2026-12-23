
## Lecture de ficihier 
"""with open("Colors.txt", 'r') as open_file :
    for observation in open_file:
        print('Lecture de data : ' +observation, end="")
        """
## lire seulement les enregistrement pair 
n = 2
with open("Colors.txt", 'r') as open_file :
    for j, observation in enumerate(open_file):
        if j%n == 0 :
            print('Lecture de data : '+str(j) + ' Contenu ' +observation, end="")