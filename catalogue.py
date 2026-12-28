produits = [
    {"nom": "Ordinateur", "prix": 5000},
    {"nom": "Souris", "prix": 100}
]

def somme_catalogue(produits):
    total = 0
    for produit in produits:
        total += produit["prix"]
    return total

resultat = somme_catalogue(produits)

print("Liste des produits :")

for produit in produits:
    print(produit["nom"], ":", produit["prix"], "GNF")

print("Total du catalogue :", resultat, "GNF")
