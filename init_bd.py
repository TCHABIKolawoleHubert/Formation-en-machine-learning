import sqlite3

# Connexion à la base de données SQLite
conn = sqlite3.connect('facturation.db')
c = conn.cursor()

# Création des tables
c.execute('''CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    adresse TEXT NOT NULL,
    contact TEXT NOT NULL
)''')

c.execute('''CREATE TABLE IF NOT EXISTS produits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    description TEXT,
    prix REAL NOT NULL
)''')

c.execute('''CREATE TABLE IF NOT EXISTS ventes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produit_id INTEGER,
    quantite INTEGER,
    prix_total REAL,
    date TEXT,
    client_id INTEGER,
    FOREIGN KEY(produit_id) REFERENCES produits(id),
    FOREIGN KEY(client_id) REFERENCES clients(id)
)''')

conn.commit()
conn.close()
print("Base de données initialisée avec succès.")
