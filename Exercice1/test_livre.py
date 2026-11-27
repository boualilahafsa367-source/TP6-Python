
from livre import Livre


print("=== Catalogue de livres ===")

# Création de trois livres
livre1 = Livre("Les étoiles du Sud", "Nadia Karim", 2021, 85.0)
livre2 = Livre("Voyage au désert", "Youssef Amrani", 2019, 62.5)
livre3 = Livre("L'art de programmer", "Salma Idrissi", 2023, 110.0)

# Affichage de la représentation JSON
print("\n--- Sérialisation JSON ---")
print(livre1.to_json())

# Création d'un nouveau livre avec une promotion
print("\n--- Promotion ---")
livre_promo = livre1.promo(70.0)

print("Prix initial :", livre1.prix, "DH")
print("Prix après promotion :", livre_promo.prix, "DH")

# Comparaison de deux livres selon leurs prix
print("\n--- Comparaison ---")
print("Le livre 2 est moins cher que le livre 1 :", livre2 < livre1)

# Tri des livres par prix croissant
print("\n--- Classement par prix ---")
catalogue = [livre1, livre2, livre3]

for livre in sorted(catalogue):
    print(livre.titre, ":", livre.prix, "DH")

# Chargement depuis une chaîne JSON
print("\n--- Chargement JSON ---")
texte = livre2.to_json()
livre_restaure = Livre.from_json(texte)

print("Livre reconstitué :", livre_restaure)

# Vérification de l'immuabilité
print("\n--- Test de l'immuabilité ---")

try:
    livre1.prix = 50.0
except AttributeError:
    print("Modification impossible : le livre est immuable.")
