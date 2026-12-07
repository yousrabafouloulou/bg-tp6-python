# Ici on importe le module json pour manipuler le format JSON (slide 33 et 49)
import json

# on définit la fonction B avec typage des paramètres et du retour (slides 40 et 41)
def B(note: float) -> bool:
    # Ici on utilise une condition et un opérateur rationnel >= pour vérifier si l'étudiant est admis (slides 34 et 35)
    if note >= 10:
        return True
    else:
        return False


# on définit la fonction A qui prend une liste d'étudiants en paramètre (slides 40 et 41)
def A(students: list):
    # on initialise une liste vide pour stocker les résultats (slide 26)
    resultats = []

    # on utilise une boucle for pour parcourir chaque tuple d'étudiant dans la liste (slides 28 et 38)
    for etudiant in students:
        # on accède aux éléments du tuple par leur index (slide 28)
        mat = etudiant[0]
        note = float(etudiant[3])

        # on appelle la fonction B et on utilise une condition if/else (slides 35 et 40)
        if B(note):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"

        # on crée un dictionnaire et on l'ajoute à la liste avec append (slides 27 et 31)
        resultats.append({
            "mat": mat,
            "result": statut
        })

    # on encode la liste de dictionnaires en objet JSON avec json.dumps (slide 33)
    return json.dumps(resultats)


# on définit la fonction C pour afficher les résultats avec print (slides 16 et 40)
def C(students: list):
    # on parcourt la liste des étudiants avec une boucle for (slide 38)
    for etudiant in students:
        mat = etudiant[0]
        note = float(etudiant[3])

        # on appelle la fonction B pour déterminer le statut (slides 35 et 40)
        if B(note):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"

        # on affiche le matricule et le statut dans la console (slides 16 et 24)
        print(f"{mat}: {statut}")


# Point d'entrée du programme Python (slide 55)
if __name__ == "__main__":
    # on déclare la liste de tuples appelée students (slides 24, 26 et 28)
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
