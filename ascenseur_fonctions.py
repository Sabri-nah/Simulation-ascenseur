import random

nbr_etages = 9
capacite_max = 10


def initialiser_ascenseur():
    # état de départ demandé dans l'énoncé
    ascenseur = {
        "etage": 3,
        "direction": "monte",
        "personnes": [
            {"depart": 3, "destination": 5},
            {"depart": 3, "destination": 5},
            {"depart": 3, "destination": 1},
        ],
        "file": []
    }
    return ascenseur


def generer_appels(attente):
    # chaque étage peut être appelé avec proba 1/8
    for etage in range(nbr_etages):
        if random.random() < 1/8:
            nb_personnes = random.randint(1, 3)
            attente[etage] += nb_personnes


def choisir_etage_destination():
    r = random.random()
    if r < 0.25:
        return 0
    elif r < 0.25 + 5 * 0.11:
        return random.randint(1, 5)
    elif r < 0.25 + 5 * 0.11 + 2 * 0.075:
        return random.choice([6, 7])
    else:
        return 8


def mettre_a_jour_file(ascenseur, attente):
    file_etages = set(ascenseur["file"])

    # étages demandés par les personnes dans l'ascenseur
    for p in ascenseur["personnes"]:
        file_etages.add(p["destination"])

    # étages avec des gens en attente
    for etage, nb in enumerate(attente):
        if nb > 0:
            file_etages.add(etage)

    ascenseur["file"] = sorted(file_etages)


def choisir_prochain_etage(ascenseur):
    etage_actuel = ascenseur["etage"]
    file = ascenseur["file"]

    if not file:
        ascenseur["direction"] = "arret"
        return etage_actuel

    if ascenseur["direction"] == "monte":
        au_dessus = [e for e in file if e > etage_actuel]
        if au_dessus:
            return min(au_dessus)
        ascenseur["direction"] = "descend"

    if ascenseur["direction"] == "descend":
        en_dessous = [e for e in file if e < etage_actuel]
        if en_dessous:
            return max(en_dessous)
        ascenseur["direction"] = "monte"

    return etage_actuel


def gerer_sorties(ascenseur):
    etage = ascenseur["etage"]
    ascenseur["personnes"] = [
        p for p in ascenseur["personnes"] if p["destination"] != etage
    ]


def gerer_entrees(ascenseur, attente):
    etage = ascenseur["etage"]
    places_dispo = capacite_max - len(ascenseur["personnes"])
    nb_a_faire_monter = min(attente[etage], places_dispo)

    for _ in range(nb_a_faire_monter):
        dest = choisir_etage_destination()
        ascenseur["personnes"].append({
            "depart": etage,
            "destination": dest
        })

    attente[etage] -= nb_a_faire_monter
