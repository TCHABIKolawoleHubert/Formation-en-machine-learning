import os
from random import randint
from math import ceil

argent = 10000
continuer_partie = True

print(f"Vous vous installez à la table avec {argent} F CFA .")

while continuer_partie :
    nombre_misé = -1
    while nombre_misé < 0:
        nombre_misé = input("Tapez le nombre sur lequel vous voulez miser (entre 0 et 49) : ")
        try:
            nombre_misé = int(nombre_misé)
            if nombre_misé < 0 or nombre_misé > 49:
                raise ValueError
        except ValueError:
            print("Vous n'avez pas saisi le nombre valide.")
            nombre_misé = -1
    
    mise = -1
    while mise < 0 or mise > argent:
        mise = input("Tapez le montant de votre mise : ")
        
        try:
            mise = int(mise)
            if mise <= 0 or mise > argent:
                raise ValueError
        except ValueError:
            print("Vous n'avez pas saisi de nombre valide. ")
            mise = - 1
            
    numéros_gagnant = randint(0,49)
    print(f"La roulette tourne et s'arrête sur le numéro {numéros_gagnant}")
    
    if numéros_gagnant == nombre_misé:
        print(f"Félicitation ! vous obtenez {mise * 3} F CFA")
        argent += mise *3
    elif numéros_gagnant % 2 == nombre_misé:
        mise = ceil(mise * 0.5)
        print(f"Vous avez misé sur la bonne couleur vous obtenez {mise} F CFA")
        
        argent += mise
    else :
        print("Désolé l'ami, ce n'est pas pour cette fois. Vous perdez votre mise")
        argent -= mise  
    if argent <= 0 :
        print("Vous êtes ruiner ! C'est la fin de la partie")
        continuer_partie = False
    else:
        print(f"Vous avez à présent {argent} F CFA ")
        match input("Souhaitez vous quitter le casino (o/n) ? "):
            case "O" | "o":
                print("Vous quittez le casino avec vos gains")
                continuer_partie = False
os.system("pause")