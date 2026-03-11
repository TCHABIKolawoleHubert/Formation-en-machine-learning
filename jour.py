import datetime

# Exemple de jours fériés pour l'année 2024
jours_feries = [
    datetime.date(2024, 1, 1),  # Nouvel An
    datetime.date(2024, 4, 1),  # Lundi de Pâques
    datetime.date(2024, 5, 1),  # Fête du Travail
    datetime.date(2024, 8, 1),  # Indépendance
    datetime.date(2024, 7, 14), # Fête Nationale
    datetime.date(2024, 8, 15), # Assomption
    datetime.date(2024, 11, 1), # Toussaint
    datetime.date(2024, 12, 25) # Noël
]

def nombre_jours_ouvres(annee, jours_feries):
    # Définir le premier et le dernier jour de l'année
    premier_jour = datetime.date(annee, 1, 1)
    dernier_jour = datetime.date(annee, 12, 31)
    
    # Initialiser le compteur de jours ouvrés
    jours_ouvres = 0
    
    # Parcourir chaque jour de l'année
    for jour in range((dernier_jour - premier_jour).days + 1):
        date_actuelle = premier_jour + datetime.timedelta(days=jour)
        
        # Vérifier si le jour est un weekend ou un jour férié
        if date_actuelle.weekday() < 5 and date_actuelle not in jours_feries:
            jours_ouvres += 1
    
    return jours_ouvres

# Utiliser la fonction pour l'année 2024
annee = 2024
jours_ouvres = nombre_jours_ouvres(annee, jours_feries)
print(f"Nombre de jours ouvrés en {annee} : {jours_ouvres}")
