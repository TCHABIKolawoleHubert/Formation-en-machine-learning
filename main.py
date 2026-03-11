import sqlite3
from tkinter import *
from tkinter import messagebox

# Connexion à la base de données SQLite
conn = sqlite3.connect('facturation.db')
c = conn.cursor()

# Fonction pour ajouter un client
def ajouter_client():
    nom = entry_nom.get()
    adresse = entry_adresse.get()
    contact = entry_contact.get()
    if nom and adresse and contact:
        c.execute("INSERT INTO clients (nom, adresse, contact) VALUES (?, ?, ?)", (nom, adresse, contact))
        conn.commit()
        messagebox.showinfo("Succès", "Client ajouté avec succès")
        entry_nom.delete(0, END)
        entry_adresse.delete(0, END)
        entry_contact.delete(0, END)
    else:
        messagebox.showwarning("Erreur", "Tous les champs sont obligatoires")

# Interface Tkinter
root = Tk()
root.title("Système de Facturation")

Label(root, text="Nom du Client").grid(row=0, column=0)
Label(root, text="Adresse").grid(row=1, column=0)
Label(root, text="Contact").grid(row=2, column=0)

entry_nom = Entry(root)
entry_adresse = Entry(root)
entry_contact = Entry(root)

entry_nom.grid(row=0, column=1)
entry_adresse.grid(row=1, column=1)
entry_contact.grid(row=2, column=1)

Button(root, text='Ajouter Client', command=ajouter_client).grid(row=3, column=1)

root.mainloop()
conn.close()
#--------------------------------------------------------------------------------------------------------------------------------------------
# Fonction pour ajouter un produit
def ajouter_produit():
    nom = entry_nom_produit.get()
    description = entry_description.get()
    prix = entry_prix.get()
    if nom and prix:
        c.execute("INSERT INTO produits (nom, description, prix) VALUES (?, ?, ?)", (nom, description, prix))
        conn.commit()
        messagebox.showinfo("Succès", "Produit ajouté avec succès")
        entry_nom_produit.delete(0, END)
        entry_description.delete(0, END)
        entry_prix.delete(0, END)
    else:
        messagebox.showwarning("Erreur", "Nom et prix sont obligatoires")

# Interface pour les produits
Label(root, text="Nom du Produit").grid(row=4, column=0)
Label(root, text="Description").grid(row=5, column=0)
Label(root, text="Prix").grid(row=6, column=0)

entry_nom_produit = Entry(root)
entry_description = Entry(root)
entry_prix = Entry(root)

entry_nom_produit.grid(row=4, column=1)
entry_description.grid(row=5, column=1)
entry_prix.grid(row=6, column=1)

Button(root, text='Ajouter Produit', command=ajouter_produit).grid(row=7, column=1)


#----------------------------------------------------------------------------------------------------------------------

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Fonction pour générer une facture
def generer_facture():
    client_id = entry_client_id.get()
    produit_id = entry_produit_id.get()
    quantite = entry_quantite.get()
    if client_id and produit_id and quantite:
        c.execute("SELECT nom, adresse, contact FROM clients WHERE id=?", (client_id,))
        client = c.fetchone()
        c.execute("SELECT nom, prix FROM produits WHERE id=?", (produit_id,))
        produit = c.fetchone()
        prix_total = produit[1] * int(quantite)
        c.execute("INSERT INTO ventes (produit_id, quantite, prix_total, date, client_id) VALUES (?, ?, ?, date('now'), ?)", (produit_id, quantite, prix_total, client_id))
        conn.commit()

        # Génération du PDF
        facture = canvas.Canvas(f"facture_{client_id}_{produit_id}.pdf", pagesize=letter)
        facture.drawString(100, 750, f"Facture pour {client[0]}")
        facture.drawString(100, 730, f"Adresse: {client[1]}")
        facture.drawString(100, 710, f"Contact: {client[2]}")
        facture.drawString(100, 690, f"Produit: {produit[0]}")
        facture.drawString(100, 670, f"Quantité: {quantite}")
        facture.drawString(100, 650, f"Prix Unitaire: {produit[1]}")
        facture.drawString(100, 630, f"Prix Total: {prix_total}")
        facture.save()

        messagebox.showinfo("Succès", "Facture générée avec succès")
    else:
        messagebox.showwarning("Erreur", "Tous les champs sont obligatoires")

# Interface pour les factures
Label(root, text="ID Client").grid(row=8, column=0)
Label(root, text="ID Produit").grid(row=9, column=0)
Label(root, text="Quantité").grid(row=10, column=0)

entry_client_id = Entry(root)
entry_produit_id = Entry(root)
entry_quantite = Entry(root)

entry_client_id.grid(row=8, column=1)
entry_produit_id.grid(row=9, column=1)
entry_quantite.grid(row=10, column=1)

Button(root, text='Générer Facture', command=generer_facture).grid(row=11, column=1)
