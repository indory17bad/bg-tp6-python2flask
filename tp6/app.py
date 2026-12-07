# Import du module Flask et des fonctions render_template, request, redirect (Flask vu dans le slide 98, render_template dans le slide 113, request dans les slides 125 et 132 ; redirect n'est pas détaillé dans le cours)
from flask import Flask, render_template, request, redirect

# Import du module json pour encoder les données en JSON (module existant vu dans le slide 50, JSON vu dans le slide 33)
import json

# Instanciation de l'application Flask (vu dans le slide 99)
app = Flask(__name__)

# Déclaration de la liste de dictionnaires "persons" avec les attributs nom, prenom, points (liste vue dans le slide 26, dictionnaire dans le slide 31, liste de dictionnaires dans le slide 32)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]


# Fonction qui calcule le nombre de lignes et le total des points (fonction vue dans le slide 41)
def calculer_resume():
    # Le nombre de lignes est la taille de la liste persons (variable locale, vue dans le slide 44)
    lignes = len(persons)
    # Le total des points est calculé avec une boucle for (boucle vue dans le slide 38)
    points = 0
    for p in persons:
        points = points + p["points"]
    # On retourne les deux valeurs (fonction vue dans le slide 41)
    return lignes, points


# Route "/" mappée sur la fonction index grâce au décorateur @app.route (vu dans le slide 105)
@app.route("/")
def index():
    # Calcul du résumé du tableau (appel de fonction, slide 41)
    lignes, points = calculer_resume()
    # On retourne le document index.html du dossier templates (render_template vu dans le slide 113, dossier templates vu dans le slide 115) en passant les valeurs en paramètres (slide 126)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)


# Route "/formAdd" : affiche le formulaire d'ajout (route vue dans le slide 105)
@app.route("/formAdd")
def formAdd():
    # On retourne le document formAdd.html (render_template, slide 113)
    return render_template("formAdd.html")


# Route "/addPerson" : reçoit le formulaire envoyé avec la méthode POST (méthode POST vue dans les slides 131 et 132)
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # Récupération des champs du formulaire avec l'objet request.form (vu dans le slide 132)
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    points = request.form["points"]

    # Condition : on vérifie que les champs ne sont pas vides et que les points sont un nombre (conditions vues dans les slides 35 et 36)
    if nom.strip() != "" and prenom.strip() != "" and points.strip().lstrip("-").isdigit():
        # Ajout d'un nouveau dictionnaire à la liste (ajout dans une liste vu dans le slide 26 ; la liste est mutable donc pas besoin de global, slides 41 et 45)
        persons.append({"nom": nom.strip(), "prenom": prenom.strip(), "points": int(points)})

    # Retour à la page d'accueil (redirect n'est pas détaillé dans le cours)
    return redirect("/")


# Route "/formDelete" : affiche le formulaire de suppression (route vue dans le slide 105)
@app.route("/formDelete")
def formDelete():
    # On retourne le document formDelete.html (render_template, slide 113)
    return render_template("formDelete.html")


# Route "/deletePerson" : reçoit le formulaire envoyé avec la méthode POST (slides 131 et 132)
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    # Récupération du champ id avec request.form (slide 132)
    id = request.form["id"]

    # Condition : l'id doit être un nombre compris entre 1 et le nombre de lignes (conditions, slides 35 et 36 ; opérateurs rationnels, slide 34)
    if id.strip().isdigit() and 1 <= int(id) <= len(persons):
        # Suppression de la ligne numéro id (les numéros commencent à 1, l'index de la liste commence à 0 ; suppression dans une liste, slide 26)
        persons.pop(int(id) - 1)

    # Retour à la page d'accueil (redirect n'est pas détaillé dans le cours)
    return redirect("/")


# Route "/dataJson" : affiche le JSON des données (route vue dans le slide 105)
@app.route("/dataJson")
def dataJson():
    # Calcul du résumé (appel de fonction, slide 41)
    lignes, points = calculer_resume()
    # Encodage des 3 variables persons, lignes et points dans un dictionnaire puis en JSON (dictionnaire slide 31, transformation en JSON slide 33)
    donnees = {"data": persons, "lignes": lignes, "points": points}
    monJson = json.dumps(donnees, ensure_ascii=False)
    # On retourne dataJson.html en passant le JSON en paramètre (render_template, slides 113 et 126)
    return render_template("dataJson.html", monJson=monJson)


# Lancement du serveur local sur le port 5000 (serveur local vu dans les slides 91 à 96 ; structure d'un programme, slide 56)
if __name__ == "__main__":
    app.run(debug=True)
