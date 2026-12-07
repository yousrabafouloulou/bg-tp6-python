# Ici on importe le module json pour manipuler le format JSON (vu dans les slides 33 et 49)
import json


# Ici on définit la fonction deposer avec typage des paramètres (vu dans les slides 40 et 41)
def deposer(c: dict, somme: float):
    # Ici on vérifie que le montant est positif avec une condition if et l'opérateur > (vu dans les slides 34 et 35)
    if somme > 0:
        # Ici on met à jour la valeur associée à la clé "solde" du dictionnaire (vu dans les slides 31 et 34)
        c["solde"] += somme
    else:
        print("Montant invalide pour le dépôt.")

    # Ici on retourne le compte formaté en JSON avec json.dumps (vu dans le slide 33)
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


# Ici on définit la fonction retirer avec typage des paramètres (vu dans les slides 40 et 41)
def retirer(c: dict, somme: float):
    # Ici on vérifie que le montant est positif et inférieur ou égal au solde (vu dans les slides 34 et 35)
    if somme > 0 and somme <= c["solde"]:
        # Ici on soustrait la somme du solde du dictionnaire (vu dans les slides 31 et 34)
        c["solde"] -= somme
    else:
        print("Montant invalide ou solde insuffisant.")

    # Ici on retourne le compte formaté en JSON avec json.dumps (vu dans le slide 33)
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


# Ici on définit la fonction afficher qui calcule le solde total d'une liste de comptes (vu dans les slides 40 et 41)
def afficher(c: list):
    # Ici on initialise une variable pour accumuler le total (vu dans le slide 24)
    total = 0

    # Ici on parcourt la liste de dictionnaires avec une boucle for (vu dans les slides 32 et 38)
    for compte in c:
        total += compte["solde"]

    # Ici on affiche le solde total dans la console (vu dans le slide 16)
    print(f"Solde total : {total}")

    # Ici on retourne le total sous forme d'objet JSON (vu dans le slide 33)
    return json.dumps({"total": total})


# Ici on définit la fonction filtre1000 qui retourne les comptes avec un solde >= 1000 (vu dans les slides 40 et 41)
def filtre1000(c: list):
    # Ici on utilise une liste compréhension pour filtrer les comptes (vu dans le slide 39)
    resultat = [{"compte": compte["nom"], "solde": compte["solde"]} for compte in c if compte["solde"] >= 1000]

    # Ici on retourne la liste filtrée en JSON (vu dans le slide 33)
    return json.dumps(resultat)


# Ici on définit une fonction pour trier les comptes par solde décroissant (vu dans les slides 40 et 42)
def trier_comptes(c: list):
    # Ici on utilise sorted avec une fonction anonyme lambda pour trier par solde décroissant (vu dans le slide 42)
    comptes_tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)

    # Ici on retourne les comptes triés en JSON (vu dans le slide 33)
    return json.dumps(comptes_tries)


# Point d'entrée du programme Python (vu dans le slide 55)
if __name__ == "__main__":
    # Ici on crée une liste de dictionnaires C représentant les comptes bancaires (vu dans les slides 26, 31 et 32)
    C = [
        {"nom": "compte1", "solde": 1000},
        {"nom": "compte2", "solde": 500},
        {"nom": "compte3", "solde": 3000}
    ]

    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(afficher(C))
    print(filtre1000(C))
    print(trier_comptes(C))
