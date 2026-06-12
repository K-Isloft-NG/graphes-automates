"""
SAE 2.02 : Exploration algorithmique d'un probleme
Partie 6 : Minimisation.

NAT NGAM Karl & MERLE--MECHMACHE Yanis
"""

# Fonctions intermédiaires

def successeur(transitions, etat, lettre):
    """Renvoie l'état atteint depuis etat en lisant lettre."""
    for t in transitions:
        if t[0] == etat and t[1] == lettre:
            return t[2]
    return None


def classe(etat, partition):
    """Renvoie la classe de partition qui contient etat."""
    for classe in partition:
        if etat in classe:
            return classe
    return None


def indice_classe(etat, partition):
    """Renvoie l'indice de la classe qui contient etat."""
    for i in range(len(partition)):
        if etat in partition[i]:
            return i
    return -1


def code_etat(etat, partition, auto):
    """Renvoie le code d'un etat dans la partition courante : pour chaque lettre, l'indice de la classe d'arrivée."""
    code = []
    for lettre in auto["alphabet"]:
        s = successeur(auto["transitions"], etat, lettre)
        code.append(indice_classe(s, partition))
    return tuple(code)


def separer(partition, auto):
    """On sépare les états de chaque classe par code_etat."""
    nouvelle_partition = []
    for classe in partition:
        # On regroupe les états selon leur code
        groupes = {}
        for etat in classe:
            code = code_etat(etat, partition, auto)
            if code not in groupes:
                groupes[code] = []
            groupes[code].append(etat)
        # Chaque groupe de même code font une nouvelle classe
        for groupe in groupes.values():
            nouvelle_partition.append(sorted(groupe))

    return sorted(nouvelle_partition)


def minimise(auto):
    """Renvoie l'automate minimisé par l'algorithme de Moore."""
    # On commence avec deux classes : les états finaux et les non-finaux
    finaux = []
    for e in auto["etats"]:
        if e in auto["F"]:
            finaux.append(e)
    finaux = sorted(finaux)

    non_finaux = []
    for e in auto["etats"]:
        if e not in auto["F"]:
            non_finaux.append(e)
    non_finaux = sorted(non_finaux)

    partition = []
    if non_finaux:
        partition.append(non_finaux)
    if finaux:
        partition.append(finaux)
    partition = sorted(partition)

    # On divise la partition jusqu'à ce qu'elle ne change plus
    while True:
        nouvelle = separer(partition, auto)
        if nouvelle == partition:
            break
        partition = nouvelle

    # Construction de l'automate quotient
    # Chaque classe devient un état
    nouvelles_transitions = []
    for classes in partition:
        representant = classes[0] # un seul état est suffisant pour représenter la classe
        for lettre in auto["alphabet"]:
            s = successeur(auto["transitions"], representant, lettre)
            if s is not None:
                classe_arrivee = classe(s, partition)
                nouvelles_transitions.append([classes, lettre, classe_arrivee])

    # Etats initiaux
    nouveaux_I = []
    for i in auto["I"]:
        c = classe(i, partition)
        if c not in nouveaux_I:
            nouveaux_I.append(c)

    # Etats finaux
    nouveaux_F = []
    for classes in partition:
        for e in classes:
            if e in auto["F"]:
                nouveaux_F.append(classes)
                break

    return {
        "alphabet": auto["alphabet"],
        "etats": partition,
        "transitions": nouvelles_transitions,
        "I": nouveaux_I,
        "F": nouveaux_F
    }


# Tests

if __name__ == "__main__":
    from partie2_3 import renommage

    auto6 = {
        "alphabet": ['a', 'b'],
        "etats": [0, 1, 2, 3, 4, 5],
        "transitions": [
            [0, 'a', 4], [0, 'b', 3],
            [1, 'a', 5], [1, 'b', 5],
            [2, 'a', 5], [2, 'b', 2],
            [3, 'a', 1], [3, 'b', 0],
            [4, 'a', 1], [4, 'b', 2],
            [5, 'a', 2], [5, 'b', 5]
        ],
        "I": [0],
        "F": [0, 1, 2, 5]
    }

    print("minimise(auto6) =")
    print(minimise(auto6))
    print()
    print("renommage(minimise(auto6)) =")
    print(renommage(minimise(auto6)))
