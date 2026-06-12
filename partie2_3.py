"""
SAE 2.02 : Exploration algorithmique d'un probleme
Partie 2 : Déterminisation.
Partie 3 : Complémentation.

NAT NGAM Karl & MERLE--MECHMACHE Yanis
"""

from partie1 import lirelettre

# 2. Déterminisation

def deterministe(auto):
    """Renvoie True si l'automate est déterministe et False sinon."""
    if len(auto["I"]) != 1:
        return False

    couples_vus = []
    for transition in auto["transitions"]:
        depart, lettre, arrivee = transition
        couple = (depart, lettre)
        if couple in couples_vus:
            return False
        couples_vus.append(couple)
    return True


def determinise(auto):
    """Renvoie un automate déterministe"""
    # Le nouvel état initial est l'ensemble des états initiaux de départ
    etat_initial = sorted(auto["I"])
    etats = [etat_initial]
    transitions = []
    a_traiter = [etat_initial] # file des sous-ensembles

    while a_traiter:
        # On traite le premier sous-ensemble
        sous_ensemble = a_traiter.pop(0)
        for lettre in auto["alphabet"]:
            # On calcule où on peut aller depuis ce sous-ensemble
            arrivee = sorted(lirelettre(auto["transitions"],
                                        sous_ensemble,
                                        lettre))
            if arrivee:
                # Si ce sous-ensemble n'a pas encore été vu, on l'ajoute
                if arrivee not in etats:
                    etats.append(arrivee)
                    a_traiter.append(arrivee)
                transitions.append([sous_ensemble, lettre, arrivee])

    # Un état est final s'il contient au moins un état final d'origine
    finaux = []
    for ensemble in etats:
        for f in auto["F"]:
            if f in ensemble:
                finaux.append(ensemble)
                break

    return {
        "alphabet": auto["alphabet"],
        "etats": etats,
        "transitions": transitions,
        "I": [etat_initial],
        "F": finaux
    }


def renommage(auto):
    """Renomme les états de l'automate avec les premiers entiers."""
    anciens_etats = auto["etats"]
    nouveaux_etats = list(range(len(anciens_etats)))

    nouvelles_transitions = []
    for transition in auto["transitions"]:
        nouveau_depart = anciens_etats.index(transition[0])
        nouvelle_arrivee = anciens_etats.index(transition[2])
        nouvelles_transitions.append(
            [nouveau_depart, transition[1], nouvelle_arrivee])

    nouveau_I = []
    for e in auto["I"]:
        nouveau_I.append(anciens_etats.index(e))

    nouveau_F = []
    for e in auto["F"]:
        nouveau_F.append(anciens_etats.index(e))

    return {
        "alphabet": auto["alphabet"],
        "etats": nouveaux_etats,
        "transitions": nouvelles_transitions,
        "I": nouveau_I,
        "F": nouveau_F
    }


# 3. Complementation

def complet(auto):
    """Renvoie True si l'automate est complet et False sinon."""
    for etat in auto["etats"]:
        for lettre in auto["alphabet"]:
            trouve = False
            for t in auto["transitions"]:
                if t[0] == etat and t[1] == lettre:
                    trouve = True
                    break
            if not trouve:
                return False
    return True


def nouvel_etat_puits(etats):
    """Renvoie un entier non utilisé dans la liste etats."""
    return max(etats) + 1


def complete(auto):
    """Complète l'automate passé en paramètre en ajoutant un état puits."""
    if complet(auto):
        nouvelles_transitions = []
        for t in auto["transitions"]:
            nouvelles_transitions.append([t[0], t[1], t[2]])

        return {
            "alphabet": auto["alphabet"][:],
            "etats": auto["etats"][:],
            "transitions": nouvelles_transitions,
            "I": auto["I"][:],
            "F": auto["F"][:]
        }

    # L'état puits est un nouvel entier pas encore utilisé
    puits = nouvel_etat_puits(auto["etats"])
    nouveaux_etats = auto["etats"][:] + [puits]
    nouvelles_transitions = []
    for t in auto["transitions"]:
        nouvelles_transitions.append([t[0], t[1], t[2]])

    for etat in auto["etats"]:
        for lettre in auto["alphabet"]:
            existe = False
            for t in auto["transitions"]:
                if t[0] == etat and t[1] == lettre:
                    existe = True
                    break
            # Si la transition manque, on la redirige vers le puits
            if not existe:
                nouvelles_transitions.append([etat, lettre, puits])

    # Le puits boucle sur lui-même, pas possible de sortir
    for lettre in auto["alphabet"]:
        nouvelles_transitions.append([puits, lettre, puits])

    return {
        "alphabet": auto["alphabet"],
        "etats": nouveaux_etats,
        "transitions": nouvelles_transitions,
        "I": auto["I"][:],
        "F": auto["F"][:]
    }


def complement(auto):
    """Renvoie un automate acceptant le complément du langage de L."""
    # On a besoin d'un automate déterministe et complet
    if not deterministe(auto):
        auto = renommage(determinise(auto))

    auto_c = complete(auto)

    # Les nouveaux états finaux sont ceux qui n'étaient pas finaux
    nouveaux_finaux = []
    for e in auto_c["etats"]:
        if e not in auto_c["F"]:
            nouveaux_finaux.append(e)

    return {
        "alphabet": auto_c["alphabet"],
        "etats": auto_c["etats"],
        "transitions": auto_c["transitions"],
        "I": auto_c["I"],
        "F": nouveaux_finaux
    }


# Tests

if __name__ == "__main__":
    auto0 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1, 2, 3],
        "transitions": [[0, 'a', 1], [1, 'a', 1], [1, 'b', 2], [2, 'a', 3]],
        "I": [0],
        "F": [3]
    }

    auto1 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1],
        "transitions": [[0, 'a', 0], [0, 'b', 1], [1, 'b', 1], [1, 'a', 1]],
        "I": [0],
        "F": [1]
    }

    auto2 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1],
        "transitions": [[0, 'a', 0], [0, 'a', 1], [1, 'b', 1], [1, 'a', 1]],
        "I": [0],
        "F": [1]
    }

    auto3 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1, 2],
        "transitions": [[0, 'a', 1], [0, 'a', 0], [1, 'b', 2], [1, 'b', 1]],
        "I": [0],
        "F": [2]
    }

    print("deterministe(auto0) =", deterministe(auto0))
    print("deterministe(auto2) =", deterministe(auto2))
    print()
    print("determinise(auto2) =", end=" ")
    print(determinise(auto2))
    print()
    print("renommage(determinise(auto2)) =", end=" ")
    print(renommage(determinise(auto2)))
    print()
    print("complet(auto0) =", complet(auto0))
    print("complete(auto0) =", end=" ")
    print(complete(auto0))
    print()
    print("complement(auto3) =", end=" ")
    print(complement(auto3))
