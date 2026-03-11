# P2C1 : Maîtrisez les étapes de construction d’un modèle prédictif


# Voici un dataset avec 237 échantillons comprenant l'âge, le sexe, la taille et le poids d'enfants de 11,5 à 20 ans.

# l'âge est en mois et non en années, donc de 139 mois a 250 mois soit de 11,5 a 20 ans
# la variable sexe est binaire : 0 pour les garçons et 1 pour les filles
# la taille en cm varie de 128.27 cm à 182.88 sm
# et la variable cible, le poids en Kg, est comprise entre 22.9 kg et 77.78 kg
# En quelques lignes, voici comment entraîner un modèle prédictif sur ces données.
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# Charger le dataset dans une dataframe pandas
try:
    df = pd.read_csv('https://raw.githubusercontent.com/OpenClassrooms-Student-Center/8063076-Initiez-vous-au-Machine-Learning/master/data/age_vs_poids_vs_taille_vs_sexe.csv')
    # Afficher les 5 premières lignes de la dataframe
    print(df.head())
except Exception as e:
    print("Une erreur s'est produite lors du chargement des données :", e)

# Sélectionner les variables prédictives (features)
X = df[['sexe', 'age', 'taille']]

# La variable cible, le poids
y = df.poids

# Entrainons un nouveau modèle de régression linéaire
reg2 = LinearRegression()
reg2.fit(X, y)

# Le score
print(f"R^2 : {np.round(reg2.score(X, y), 3)}")

# Les coefficients
print(f"poids = {np.round(reg2.coef_[0], 2)} * sexe + {np.round(reg2.coef_[1], 2)} * age + {np.round(reg2.coef_[2], 2)} * taille + du bruit")

# Prédiction du poids pour des nouveaux échantillons
# Le modèle permet maintenant de prédire la valeur cible (poids) en fonction de nouvelles données d'entrée.

# Par exemple, quel poids est prédit par la première regression poids ~ sexe + age pour un garçon agé de 150 mois ?

# => 42.5 kg


# Performance du modèle
# Regardons maintenant les performances du modèle en utilisant d'autres scores

# les predictions sur tout les échantillons du dataset

y_pred = reg2.predict(df[['sexe', 'age']])
y_pred2 = reg2.predict(df[['sexe', 'age', 'taille']])

from sklearn.metrics import mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
print("1er Modele: poids ~ sexe + age")
print(f"\tmean_squared_error(y, y_pred): {mean_squared_error(y, y_pred)}")
print(f"\tmean_absolute_error(y, y_pred): {mean_absolute_error(y, y_pred)}")
print(f"\tmean_absolute_percentage_error(y, y_pred): {mean_absolute_percentage_error(y, y_pred)}")
print()



print("2eme Modele: poids ~ sexe + age + taille")
print(f"\tmean_squared_error(y, y_pred): {mean_squared_error(y, y_pred2)}")
print(f"\tmean_absolute_error(y, y_pred): {mean_absolute_error(y, y_pred2)}")
print(f"\tmean_absolute_percentage_error(y, y_pred): {mean_absolute_percentage_error(y, y_pred2)}")
# 1er Modele: poids ~ sexe + age
# 	mean_squared_error(y, y_pred): 45.174708145075236
# 	mean_absolute_error(y, y_pred): 5.219181502513357
# 	mean_absolute_percentage_error(y, y_pred): 0.11643376955710256

# 2eme Modele: poids ~ sexe + age + taille
# 	mean_squared_error(y, y_pred): 28.599112263301482
# 	mean_absolute_error(y, y_pred): 4.1635921045133335
# 	mean_absolute_percentage_error(y, y_pred): 0.0905309686187008
# On observe bien que le second modèle est bien meilleur que le premier, quel que soit la métrique de scoring utilisée.

 
