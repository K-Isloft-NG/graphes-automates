"""
SAE 2.02 : Exploration algorithmique d'un probleme
Partie 4 : Automate produit.
Partie 5 : Propriétés de fermeture.

NAT NGAM Karl & MERLE--MECHMACHE Yanis
"""

from partie2_3 import complete

def successeur(auto, etat, lettre):
    """Renvoie l'état atteint depuis etat en lisant lettre ou None s'il n'y en a pas."""
    for t in auto["transitions"]:
        if t[0] == etat and t[1] == lettre:
            return t[2]
    return None

# 4. Automate produit

def inter(auto1, auto2):
    """Renvoie l'automate produit acceptant l'intersection L1 ∩ L2."""
    alphabet = auto1["alphabet"]
    initial = (auto1["I"][0], auto2["I"][0])

    etats = [initial]
    transitions = []
    a_traiter = [initial]

    while a_traiter:
        (q1, q2) = a_traiter.pop(0)
        for lettre in alphabet:
            s1 = successeur(auto1, q1, lettre)
            s2 = successeur(auto2, q2, lettre)
            if s1 is not None and s2 is not None:
                nouvel_etat = (s1, s2)
                if nouvel_etat not in etats:
                    etats.append(nouvel_etat)
                    a_traiter.append(nouvel_etat)
                transitions.append([(q1, q2), lettre, nouvel_etat])

    finaux = []
    for (q1, q2) in etats:
        if q1 in auto1["F"] and q2 in auto2["F"]:
            finaux.append((q1, q2))

    return {
        "alphabet": alphabet,
        "etats": etats,
        "transitions": transitions,
        "I": [initial],
        "F": finaux
    }


def difference(auto1, auto2):
    """Renvoie l'automate produit acceptant la différence de L1 et L2."""
    a1 = complete(auto1)
    a2 = complete(auto2)

    alphabet = a1["alphabet"]
    initial = (a1["I"][0], a2["I"][0])

    etats = [initial]
    transitions = []
    a_traiter = [initial]

    while a_traiter:
        (q1, q2) = a_traiter.pop(0)
        for lettre in alphabet:
            s1 = successeur(a1, q1, lettre)
            s2 = successeur(a2, q2, lettre)
            if s1 is not None and s2 is not None:
                nouvel_etat = (s1, s2)
                if nouvel_etat not in etats:
                    etats.append(nouvel_etat)
                    a_traiter.append(nouvel_etat)
                transitions.append([(q1, q2), lettre, nouvel_etat])

    finaux = []
    for (q1, q2) in etats:
        if q1 in a1["F"] and q2 not in a2["F"]:
            finaux.append((q1, q2))

    return {
        "alphabet": alphabet,
        "etats": etats,
        "transitions": transitions,
        "I": [initial],
        "F": finaux
    }

# 5. Propriétés de fermeture

def prefixe(auto):
    """Renvoie un automate acceptant l'ensemble des prefixes des mots de L."""
    copies_transitions = []
    for t in auto["transitions"]:
        copies_transitions.append([t[0], t[1], t[2]])

    return {
        "alphabet": auto["alphabet"][:],
        "etats": auto["etats"][:],
        "transitions": copies_transitions,
        "I": auto["I"][:],
        "F": auto["etats"][:]
    }


def suffixe(auto):
    """Renvoie un automate acceptant l'ensemble des suffixes des mots de L."""
    copies_transitions = []
    for t in auto["transitions"]:
        copies_transitions.append([t[0], t[1], t[2]])
        
    return {
        "alphabet": auto["alphabet"][:],
        "etats": auto["etats"][:],
        "transitions": copies_transitions,
        "I": auto["etats"][:],
        "F": auto["F"][:]
    }


def facteur(auto):
    """Renvoie un automate acceptant l'ensemble des facteurs des mots de L."""
    copies_transitions = []
    for t in auto["transitions"]:
        copies_transitions.append([t[0], t[1], t[2]])

    return {
        "alphabet": auto["alphabet"][:],
        "etats": auto["etats"][:],
        "transitions": copies_transitions,
        "I": auto["etats"][:],
        "F": auto["etats"][:]
    }


def miroir(auto):
    """Renvoie un automate acceptant l'ensemble des miroirs des mots de L."""
    transitions_inversees = []
    for t in auto["transitions"]:
        transitions_inversees.append([t[2], t[1], t[0]])

    return {
        "alphabet": auto["alphabet"][:],
        "etats": auto["etats"][:],
        "transitions": transitions_inversees,
        "I": auto["F"][:],
        "F": auto["I"][:]
    }


# Tests

if __name__ == "__main__":
    from partie2_3 import renommage

    auto4 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1, 2],
        "transitions": [
            [0, 'a', 1],
            [1, 'b', 2],
            [2, 'b', 2],
            [2, 'a', 2]
        ],
        "I": [0],
        "F": [2]
    }

    auto5 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1, 2],
        "transitions": [
            [0, 'a', 0],
            [0, 'b', 1],
            [1, 'a', 1],
            [1, 'b', 2],
            [2, 'a', 2],
            [2, 'b', 0]
        ],
        "I": [0],
        "F": [0, 1]
    }

    print("inter(auto4, auto5) =")
    print(inter(auto4, auto5))
    print()
    print("renommage(inter(auto4, auto5)) =")
    print(renommage(inter(auto4, auto5)))
    print()
    print("renommage(difference(auto4, auto5)) =")
    print(renommage(difference(auto4, auto5)))
    print()
    print("prefixe(auto4) =")
    print(prefixe(auto4))
    print()
    print("miroir(auto4) =")
    print(miroir(auto4))
