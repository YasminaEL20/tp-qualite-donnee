"""Génère le fichier brut (Bronze) : data/ventes_bronze.csv
Usage :
  python scripts/00_generer_donnees.py propre      -> données correctes (tout doit passer)
  python scripts/00_generer_donnees.py erreurs     -> valeurs vides, doublons, montants négatifs (Great Expectations doit bloquer)
  python scripts/00_generer_donnees.py anciennes   -> données correctes mais vieilles de 10 jours (Soda doit détecter la fraîcheur)
"""
import sys, random, csv
from datetime import datetime, timedelta

mode = sys.argv[1] if len(sys.argv) > 1 else "propre"
random.seed(42)

villes = ["Tetouan", "Tanger", "Rabat", "Casablanca", "Fes"]
produits = ["Clavier", "Souris", "Ecran", "Casque", "Webcam"]
maintenant = datetime.now()
decalage = timedelta(days=10) if mode == "anciennes" else timedelta(0)

lignes = []
for i in range(1, 201):
    lignes.append({
        "id_vente": i,
        "client_id": f"C{random.randint(1, 50):03d}",
        "produit": random.choice(produits),
        "ville": random.choice(villes),
        "quantite": random.randint(1, 5),
        "prix_unitaire": round(random.uniform(50, 2000), 2),
        "date_vente": (maintenant - decalage - timedelta(hours=random.randint(0, 20))).strftime("%Y-%m-%d %H:%M:%S"),
    })

if mode == "erreurs":
    lignes[5]["client_id"] = ""            # valeur manquante
    lignes[10]["prix_unitaire"] = -150     # montant négatif
    lignes[20]["ville"] = "Paris"          # valeur non autorisée
    lignes.append(dict(lignes[0]))         # doublon sur id_vente

with open("data/ventes_bronze.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=lignes[0].keys())
    w.writeheader()
    w.writerows(lignes)

print(f"Fichier data/ventes_bronze.csv créé ({len(lignes)} lignes, mode = {mode})")
