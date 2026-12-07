# on importe le module json pour manipuler le format JSON (slides 33 et 49)
import json


# on définit la fonction deposer avec typage des paramètres (slides 40 et 41)
def deposer(c: dict, somme: float):
    # on vérifie que le montant est positif avec une condition if et l'opérateur > (slides 34 et 35)
    if somme > 0:
        # on met à jour la valeur associée à la clé "solde" du dictionnaire (slides 31 et 34)
        c["solde"] += somme
    else:
        print("Montant invalide.")

    # on retourne le compte formaté en JSON avec json.dumps (slide 33)
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


# on définit la fonction retirer avec typage des paramètres (slides 40 et 41)
def retirer(c: dict, somme: float):
    # on vérifie que le montant est positif et inférieur ou égal au solde (slides 34 et 35)
    if somme > 0 and somme <= c["solde"]:
        # on soustrait la somme du solde du dictionnaire (slides 31 et 34)
        c["solde"] -= somme
    else:
        print("Montant invalide ou solde insuffisant.")

    # on retourne le compte formaté en JSON avec json.dumps (slide 33)
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


# on définit la fonction afficher qui calcule le solde total d'une liste de comptes (slides 40 et 41)
def afficher(c: list):
    # on initialise une variable pour accumuler le total (slide 24)
    total = 0

    # on parcourt la liste de dictionnaires avec une boucle for (slides 32 et 38)
    for compte in c:
        total += compte["solde"]

    # on affiche le solde total dans la console (slide 16)
    print(f"Solde total : {total}")

    # on retourne le total sous forme d'objet JSON (slide 33)
    return json.dumps({"total": total})


# on définit la fonction filtre1000 qui retourne les comptes avec un solde >= 1000 (slides 40 et 41)
def filtre1000(c: list):
    # on utilise une liste compréhension pour filtrer les comptes (slide 39)
    resultat = [{"compte": compte["nom"], "solde": compte["solde"]} for compte in c if compte["solde"] >= 1000]

    # on retourne la liste filtrée en JSON (slide 33)
    return json.dumps(resultat)


# on définit une fonction pour récupérer le solde d'un compte (slide 40)
def get_solde(compte: dict):
    return compte["solde"]


# on définit une fonction pour trier les comptes par solde décroissant (slide 40)
def trier_comptes(c: list):
    # on utilise sorted avec la fonction get_solde pour trier par solde décroissant (slide 42)
    comptes_tries = sorted(c, key=get_solde, reverse=True)

    # on retourne les comptes triés en JSON (slide 33)
    return json.dumps(comptes_tries)


# Point d'entrée du programme Python (slide 55)
if __name__ == "__main__":
    # on crée une liste de dictionnaires C représentant les comptes bancaires (slides 26, 31 et 32)
    C = [
        {"nom": "C1", "solde": 12000},
        {"nom": "C2", "solde": 50000},
        {"nom": "C3", "solde": 6000}
    ]

    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(afficher(C))
    print(filtre1000(C))
    print(trier_comptes(C))
