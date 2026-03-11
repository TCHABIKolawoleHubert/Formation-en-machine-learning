import random
print("Hello, ici c'est le Bénin nous utlisons le franc français.Ici vous pouvez gagné comme vous pouvez perdre ! De grâce, on ne pleure pas ici ! ")
argent_mise = int(input("Vous souhaitez miser combien ?" ))
nombre_choisi = int(input("Vous choisisez quel nombre ?"))
nombre_case = random.randint(0, 49)
couleur = "rouge" if nombre_case % 2 == 0 else "noire"
while argent_mise > 100 :
     
    if nombre_choisi == nombre_case:
        gain = argent_mise*3
        print("Le casino s'est arrêté sur ", nombre_case ,"et vous avez gagné",gain)
    elif couleur == "rouge" and nombre_choisi % 2 == 0 or couleur == "noire" and nombre_choisi % 2 != 0:
        gain = argent_mise*0.5
        print("Le casino s'est arrêté sur ", nombre_case ,"et vous avez gagné", gain)
    else:
        print("Le casino s'est arrêté sur ", nombre_case ,"et vous avez perdu")
    
    argent_mise = int(input("Vous souhaitez miser combien pour la prochaine partie ? "))
    nombre_choisi = int(input("Vous choisisez quel nombre ?"))
    nombre_case = random.randint(0, 49)
    couleur = "rouge" if nombre_case % 2 == 0 else "noire"


    
   