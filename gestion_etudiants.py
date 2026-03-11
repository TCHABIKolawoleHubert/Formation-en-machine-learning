import csv
def ajout_etudiants(etudiants):
    nom = input("Entrez le nom de l'étudiant:")
    prenom = input("Entrez le prenom de l'étudiant:")
    note = input("Entrez la note moyenne de l'étudiant:")
    etudiants.append({'nom':nom, 'prenom':prenom, 'note':note})

def supprimer_etudiants(etudiants):
    nom = input("Entrez le nom de l'étudiant:")
    etudiants = [etudiant for etudiant in etudiants if etudiant['nom']!= nom]
    return etudiants

def modifier_note_etudiants(etudiants):
    nom = input("Entrez le nom de l'étudiant:")
    for etudiant in etudiants:
        if etudiant['nom'] == nom:
            nouvelle_note = float(input("Entrez la nouvelle note:"))
            etudiant['note'] = nouvelle_note
            break
        
def afficher_etudiants(etudiants):
    for etudiant in etudiants:
        print(f"Nom:{etudiant['nom']}, Prénom:{etudiant['prenom']}, Note:{etudiant['note']}") 


def calculer_moyenne_classe(etudiants):
    if etudiants:
        moyenne = sum(float(etudiant['note'])for etudiant in etudiants) / len(etudiants)
        print(f"La moyenne de la classe est:{moyenne}")
    else:
        print("Aucun étudiant dans la liste.")          


def sauvegarder_donnees(etudiants, fichier):
    with open(fichier, 'w', newline='') as csvfile:
        fieldnames = ['nom', 'prenom', 'note']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for etudiant in etudiants:
            writer.writerow(etudiant)

def menu():
    etudiants = []
    fichier = 'etudiants.csv'
    while True:
        print("\nMenu :")
        print("1. Ajouter un étudiant")
        print("2. Supprimer un étudiant")
        print("3. Modifier la note d'un étudiant")
        print("4. Afficher la liste des étudiants")
        print("5. Calculer la note moyenne de la classe")
        print("6. Sauvegarder les données")
        print("7. Quitter")
        choix = input("Choisissez une option : ")
        if choix == '1':
            ajout_etudiants(etudiants)
        elif choix == '2':
            etudiants = supprimer_etudiants(etudiants)
        elif choix == '3':
            modifier_note_etudiants(etudiants)
        elif choix == '4':
            afficher_etudiants(etudiants)
        elif choix == '5':
            calculer_moyenne_classe(etudiants)
        elif choix == '6':
            sauvegarder_donnees(etudiants, fichier)
        elif choix == '7':
            sauvegarder_donnees(etudiants, fichier)
            break
        else:
            print("Option invalide, veuillez réessayer.")

if __name__ == "__main__":
    menu()
