from ascenseur_fonctions import *

nbr_cycles = 100

# personnes en attente à chaque étage
attente = [0 for _ in range(nbr_etages)]

ascenseur = initialiser_ascenseur()

for cycle in range(1, nbr_cycles + 1):
    print(f"\n--- Cycle {cycle} ---")

    # étape 2 : appels extérieurs
    generer_appels(attente)

    # mise à jour de la file des étages à desservir
    mettre_a_jour_file(ascenseur, attente)

    # déplacement
    prochain = choisir_prochain_etage(ascenseur)
    ascenseur["etage"] = prochain

    # sorties puis entrées
    gerer_sorties(ascenseur)
    gerer_entrees(ascenseur, attente)

    # affichage de l'état global
    print("Personnes en attente :", attente)
    print("Personnes dans l'ascenseur :")
    for p in ascenseur["personnes"]:
        print(f"  - de {p['depart']} à {p['destination']}")
    print("File des étages :", ascenseur["file"])
    print("Ascenseur à l'étage :", ascenseur["etage"])
    print("Direction :", ascenseur["direction"])
    
    
    
