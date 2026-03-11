import csv
def ajout_contact(contacts):
    nom = input("Entrez le nom du contact:")
    prenom = input("Entrez le prénom du contact:")
    telephone = input("Entrez le numéro de téléphone:")
    email = input("Entrez l'email du contact:")
    contacts.append({'nom':nom,'prenom':prenom,'telephone':telephone, 'email':email})

def modifier_contact(contacts):
    nom = input("Entrez le nom du contact à modifier:")
    for contact in contacts:
        if contact['nom'] == nom:
            contact['prenom'] = input("Entrez le nouveau prénom:")
            contact['téléphone'] = input("Entrez lenouveau numéro de téléphone:")
            contact['email'] = input("Entrez le nouveau mail:")
        break

def supprimer_contact(contacts):
    nom = input("Entrez le nom du contact à supprimer:")
    contacts = [contact for contact in contacts if contact['nom']!= nom]
    return contacts   

def recherche_contact(contacts):
    nom = input("Entrez le nom du contact rechercher:")
    for contact in contacts:
        if contact['nom'] == nom:
            print(f"Nom:{contact['nom']}, Prénom:{contact['prenom']},Téléphone:{contact['telephone']},Email:{contact['email']}")
            break
        else:
            print("Contact non trouvé!")

def afficher_contact(contacts):
    for contact in contacts:
        print(f"Nom:{contact['nom']}, Prénom:{contact['prenom']}, Téléphone:{contact['telephone']}, Email:{contact['email']}")


def sauvegarder_donnees(contacts,fichier):
    with open(fichier,'w',newline='') as csvfile:
              fieldnames = ['nom','prenom','telephone','email']
              writer = csv.DictWriter(csvfile,fieldnames = fieldnames)
              writer.writeheader()
              for contact in contacts:
                writer.writerow(contact)
def menu():
    contacts = []
    fichier = 'contacts.csv'
    while True:
        print("\nMenu :")
        print("1. Ajouter un contact")
        print("2. Modifier un contact")
        print("3. Supprimer un contact")
        print("4. Rechercher un contact")
        print("5. Afficher tous les contacts")
        print("6. Sauvegarder les données")
        print("7. Quitter")
        choix = input("Choisissez une option : ")
        if choix == '1':
            ajout_contact(contacts)
        elif choix == '2':
            modifier_contact(contacts)
        elif choix == '3':
            contacts = supprimer_contact(contacts)
        elif choix == '4':
            recherche_contact(contacts)
        elif choix == '5':
            afficher_contact(contacts)
        elif choix == '6':
            sauvegarder_donnees(contacts, fichier)
        elif choix == '7':
            sauvegarder_donnees(contacts, fichier)
            break
        else:
            print("Option invalide, veuillez réessayer.")

if __name__ == "__main__":
    menu()

