# Importons tout d'abord les librairies

import pandas as pd
import numpy as np

import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_percentage_error
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

# Chargeons le jeu de données advertising disponible sur le github du cours.

dataset_url = "https://raw.githubusercontent.com/OpenClassrooms-Student-Center/8063076-Initiez-vous-au-Machine-Learning/master/data/advertising.csv"

df = pd.read_csv(dataset_url)
# Explorons rapidement le dataset
print(df.head())
print(df.describe())
print(df.info())

# Analyse bivariée
# La fonction regplot() de seaborn permet non seulement d'afficher le nuage de points des variables tv, radio 
# et journaux en fonction des ventes mais aussi de tracer la ligne de régression.

fig, ax = plt.subplots(1,3, figsize = (15,5))

plt.subplot(1,3,1)
sns.regplot(x=df['tv'], y=df['ventes'])
plt.ylabel('ventes')
plt.xlabel('TV')
plt.title('ventes = a * tv  + b')
plt.grid()
sns.despine()

plt.subplot(1,3,2)
sns.regplot(x=df['radio'], y=df['ventes'])
plt.ylabel('ventes')
plt.xlabel('radio')
plt.title('ventes = a * radio + b')
plt.grid()
sns.despine()

plt.subplot(1,3,3)
sns.regplot(x=df['journaux'], y=df['ventes'])
plt.ylabel('ventes')
plt.xlabel('journaux')
plt.title('ventes = a * journaux + b')
plt.grid()
sns.despine()

plt.tight_layout()
plt.show()

# Le graphe montre que :

# tv est plus prédictive des ventes que radio
# radio est plus prédictive que journaux
# L'observation est confirmée par les coefficients de corrélation :

print(df.corr())

# Regression linéaire

reg = LinearRegression()

# Scindons le dataset en un partie entraînement (80%) et une partie test (20%). 
# On prends 160 échantillons pour entraîner le modèle et on mets 40 échantillons de coté pour l'évaluer.

X = df[['tv','radio','journaux']]
y = df.ventes

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
# Entrainons le modele
reg.fit(X_train, y_train)

# Pour estimer la performance sur le sous-ensemble de test il faut tout d'abord obtenir les prédictions pour X_test:

y_pred_test = reg.predict(X_test)

# On peut maintenant calculer l'écart entre les vraies valeurs de test (y_test) et celles prédites par le modèle.

# Utilisons la RMSE et la MAPE comme score. Pour ces 2 métriques, un score plus petit correspond à un meilleur modèle.

# MAPE est compris entre 0 et 1, tandis que RMSE n'est pas contraint.

print(f"RMSE: {mean_squared_error(y_test, y_pred_test)}")
print(f"MAPE: {mean_absolute_percentage_error(y_test, y_pred_test)}")

# Ameliorer les performances du modèle
# Terme quadratique
# Commençons par ajouter un terme quadratique en tv^2.

# Pour que les variables aient toutes la même amplitude, ce qui est important pour la regression lineaire,
#  on utilise un Scaler de scikit-learn qui permet de contraindre les valeurs des variables entre 0 et 1


# Creer la variable quadratique tv^2
df['tv2'] = df.tv**2

variables = ['tv','radio','journaux','tv2']
# Instancier le Scaler
scaler = MinMaxScaler()

# et l'appliquer 
data_array = scaler.fit_transform(df[variables])

# transformer le array en dataframe (c'est plus friendly)
df_scaled = pd.DataFrame(data_array,  columns = variables)

# verifier que les min et max des variables sont tous 0 et 1
print(df_scaled.describe().loc[['min','max']])

# scindons les donnees en test et train
X = df_scaled[variables]
y = df.ventes

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
# entrainons le modele
reg = LinearRegression()
reg.fit(X_train, y_train)

# Prediction sur le test set
y_pred_test = reg.predict(X_test)

# Scores
print(f"-- Regression ventes ~ radio + journaux + tv + tv^2")
print(f"\tRMSE: {mean_squared_error(y_test, y_pred_test)}")
print(f"\tMAPE: {mean_absolute_percentage_error(y_test, y_pred_test)}")


# Nouvelles regressions
# Sur le même principe, on va comparer les 3 régressions

# ventes ~ tv + radio + journaux
# ventes ~ tv + radio + journaux + tv^2
# ventes ~ tv + radio + journaux + tv * radio


# créons la variable tv * radio

df['tv_radio'] = df.tv * df.radio
regressions = {
    'simple: y ~ tv + radio + journaux'  :     ['tv','radio','journaux'],
    'quadratique: y ~ tv + radio + journaux + tv2': ['tv','radio','journaux', 'tv2'],
    'terme croisée: y ~ tv + radio + journaux + tv*radio':['tv','radio','journaux', 'tv_radio']
}
# la varibale cible est toujours la même
y = df.ventes


# boucle sur les régressions
for title, variables in regressions.items():
    # il faut limiter l'amplitude sur toutes les variables predictrices
    scaler = MinMaxScaler()
    data_array = scaler.fit_transform(df[variables])
    # df_scaled = pd.DataFrame(data_array, columns = variables)
    
    # X = df_scaled[variables]
    # Train test split
    X_train, X_test, y_train, y_test = train_test_split(data_array, y, test_size=0.20, random_state=42)

    # entrainer le modele
    reg.fit(X_train, y_train)
    # Prediction sur le test set
    y_pred_test = reg.predict(X_test)

    # Scores
    print(f"\n-- Regression {title}")
    print(f"\tRMSE: {mean_squared_error(y_test, y_pred_test)}")
    print(f"\tMAPE: {mean_absolute_percentage_error(y_test, y_pred_test)}")


#     Influence du random seed
# Le random seed influence =directement les résultats. 
# Pour illustrer ce phénomène, faisons varier le random seeed pour des tailles de test vs train set différents

train_test_ratio = [0.2, 0.4, 0.6, 0.8]

random_seeds = [n for n  in  range(0,200,1)]
# Loop progress
from tqdm import tqdm

# back to simple regression
X = df[['tv','radio','journaux']]
y = df.ventes

scores = []

for ratio in tqdm(train_test_ratio):       
    for seed in random_seeds:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=ratio, random_state=seed)
        
        reg.fit(X_train, y_train)
        # Prediction sur le test set
        y_pred_test = reg.predict(X_test)

        scores.append({
            'ratio': ratio,
            'seed': seed, 
            'rmse': mean_squared_error(y_test, y_pred_test)
        })
scores = pd.DataFrame(scores)
fig = plt.figure(figsize=(10, 6))
sns.boxplot(x = 'ratio', y = 'rmse', hue = 'ratio', data = scores )
sns.despine()
plt.title("Variation du score en fonction de random_state et du % de données d'entraînement")
plt.grid()