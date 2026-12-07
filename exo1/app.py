# Ici on importe le module json pour manipuler le format JSON (vu dans le slide 33 et 49)
import json

# Ici on définit la fonction B avec typage des paramètres et du retour (vu dans les slides 40 et 41)
def B(note: float) -> bool:
    # Ici on utilise une condition et un opérateur rationnel >= pour vérifier si l'étudiant est admis (vu dans les slides 34 et 35)
    if note >= 10:
        return True
    else:
        return False


# Ici on définit la fonction A qui prend une liste d'étudiants en paramètre (vu dans les slides 40 et 41)
def A(students: list):
    # Ici on initialise une liste vide pour stocker les résultats (vu dans le slide 26)
    resultats = []

    # Ici on utilise une boucle for pour parcourir chaque tuple d'étudiant dans la liste (vu dans les slides 28 et 38)
    for etudiant in students:
        # Ici on accède aux éléments du tuple par leur index (vu dans le slide 28)
        mat = etudiant[0]
        note = float(etudiant[3])

        # Ici on appelle la fonction B et on utilise une condition if/else (vu dans les slides 35 et 40)
        if B(note):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"

        # Ici on crée un dictionnaire et on l'ajoute à la liste avec append (vu dans les slides 27 et 31)
        resultats.append({
            "mat": mat,
            "result": statut
        })

    # Ici on encode la liste de dictionnaires en objet JSON avec json.dumps (vu dans le slide 33)
    return json.dumps(resultats)


# Ici on définit la fonction C pour afficher les résultats avec print (vu dans les slides 16 et 40)
def C(students: list):
    # Ici on parcourt la liste des étudiants avec une boucle for (vu dans le slide 38)
    for etudiant in students:
        mat = etudiant[0]
        note = float(etudiant[3])

        # Ici on appelle la fonction B pour déterminer le statut (vu dans les slides 35 et 40)
        if B(note):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"

        # Ici on affiche le matricule et le statut dans la console (vu dans les slides 16 et 24)
        print(f"{mat}: {statut}")


# Point d'entrée du programme Python (vu dans le slide 55)
if __name__ == "__main__":
    # Ici on déclare la liste de tuples appelée students (vu dans les slides 24, 26 et 28)
    students = [
        (1000, "JOHN", "DOE", 14, 5),
        (2000, "BOB", "CARLTON", 7, 1),
        (3000, "RAYANE", "SMITH", 13, 3)
    ]

    # Appel de la fonction A qui retourne l'objet JSON
    resultat_json = A(students)
    print(resultat_json)

    # Appel de la fonction C qui affiche les résultats
    C(students)
