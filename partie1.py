"""
SAE 2.02 : Exploration algorithmique d'un probleme
Partie 1 : Mots, langages et automates...

NAT NGAM Karl & MERLE--MECHMACHE Yanis
"""

# 1.1 Mots

def pref(u):
    """Renvoie la liste des préfixes du mot u.

    >>> pref('coucou')
    ['', 'c', 'co', 'cou', 'couc', 'couco', 'coucou']
    """
    prefixes = []
    for i in range(len(u) + 1):
        prefixes.append(u[:i])
    return prefixes


def suf(u):
    """Renvoie la liste des suffixes du mot u.

    >>> suf('coucou')
    ['coucou', 'oucou', 'ucou', 'cou', 'ou', 'u', '']
    """
    suffixes = []
    for i in range(len(u) + 1):
        suffixes.append(u[i:])
    return suffixes


def fact(u):
    """Renvoie la liste sans doublons des facteurs du mot u.

    >>> fact('coucou')[:5]
    ['', 'c', 'co', 'cou', 'couc']
    """
    facteurs = []
    for suffixe in suf(u):
        for prefixe in pref(suffixe):
            if prefixe not in facteurs:
                facteurs.append(prefixe)
    return facteurs


def miroir(u):
    """Renvoie le mot miroir de u.

    >>> miroir('coucou')
    'uocuoc'
    """
    miroir = ""
    for c in u:
        miroir = c + miroir
    return miroir

# 1.2 Langages

def concatene(L1, L2):
    """Renvoie le produit de concaténation de L1 et L2 sans doublons.

    >>> concatene(['aa', 'ab'], ['a', ''])
    ['aaa', 'aa', 'aba', 'ab']
    """
    resultat = []
    for u in L1:
        for v in L2:
            mot = u + v
            if mot not in resultat:
                resultat.append(mot)
    return resultat


def puis(L, n):
    """Renvoie le langage L puissance n.

    >>> L1=['aa','ab','ba','bb']
    >>> puis(L1, 2)
    ['aaaa', 'aaab', 'aaba', 'aabb', 'abaa', 'abab', 'abba', 'abbb', 'baaa', 'baab', 'baba', 'babb', 'bbaa', 'bbab', 'bbba', 'bbbb']
    """
    if n == 0:
        return ['']
    resultat = L[:]
    for i in range(n - 1):
        resultat = concatene(resultat, L)
    return resultat


# 1.2.3. Pourquoi ne peut-on pas faire de fonction calculant l’étoile d’un langage ?
# L* est l'union de L^0, L^1, L^2, ... a l'infini.
# Si L contient un mot non vide, L* est infini : on ne peut pas le représenter par une liste finie.

def tousmots(A, n):
    """Renvoie la liste de tous les mots de A* de longueur inférieure à n.

    >>> tousmots(['a', 'b'], 3)
    ['a', 'b', 'aa', 'ab', 'ba', 'bb', 'aaa', 'aab', 'aba', 'abb', 'baa', 'bab', 'bba', 'bbb', '']
    """
    resultat = []
    mots_courants = ['']

    for i in range(n):
        mots_suivants = []
        for mot in mots_courants:
            for lettre in A:
                mots_suivants.append(mot + lettre)
        resultat.extend(mots_suivants)
        mots_courants = mots_suivants

    resultat.append('')
    return resultat


# 1.3 Automates

def defauto():
    """
    Permet la saisie d'un automate (sans doublon).
    """
    print("Saisie d'un automate")
    alphabet = input("Alphabet (lettres séparées par espaces) : ").split()

    etats_str = input("Etats (entiers séparés par espaces) : ").split()
    etats = [int(e) for e in etats_str]

    initiaux_str = input("Etats initiaux : ").split()
    initiaux = [int(e) for e in initiaux_str]

    finaux_str = input("Etats finaux : ").split()
    finaux = [int(e) for e in finaux_str]

    nb_transitions = int(input("Nombre de transitions : "))
    transitions = []
    for i in range(nb_transitions):
        ligne = input(f"  Transition {i + 1} (depart lettre arrivee) : ").split()
        depart = int(ligne[0])
        lettre = ligne[1]
        arrivee = int(ligne[2])
        nouvelle = [depart, lettre, arrivee]
        if nouvelle not in transitions:
            transitions.append(nouvelle)

    return {
        "alphabet": alphabet,
        "etats": etats,
        "transitions": transitions,
        "I": initiaux,
        "F": finaux
    }


def lirelettre(T, E, a):
    """Renvoie la liste des états dans lesquels on peut arriver en partant d'un état E en lisant la lettre a.

    >>> print(lirelettre(auto["transitions"],auto["etats"],'a'))
    [2, 4]
    """
    arrivees = []
    for transition in T:
        depart, lettre, arrivee = transition
        if depart in E and lettre == a:
            if arrivee not in arrivees:
                arrivees.append(arrivee)
    return arrivees


def liremot(T, E, m):
    """
    Renvoie la liste des états dans lesquels on peut arriver en partant d’un état de E et en lisant le mot m.

    >>> print(liremot(auto["transitions"],auto["etats"],"aba"))
    [4]
    """
    etats_courants = E
    for lettre in m:
        etats_courants = lirelettre(T, etats_courants, lettre)
    return etats_courants


def accepte(auto, m):
    """Renvoie True si le mot m est accepté par l'automate."""
    etats_atteints = liremot(auto["transitions"], auto["I"], m)
    for etat in etats_atteints:
        if etat in auto["F"]:
            return True
    return False


def langage_accept(auto, n):
    """Renvoie la liste des mots de longueur inférieure à n acceptés par l'automate."""
    accepte_mots = []
    for mot in tousmots(auto["alphabet"], n):
        if accepte(auto, mot):
            accepte_mots.append(mot)
    return accepte_mots


# 1.3.6. Pourquoi ne peut-on pas faire une fonction qui renvoie le langage accepté par un automate ?
# Car le langage d'un automate est en général infini (dès qu'il existe un chemin menant à un état final).
# On ne peut donc pas le représenter entièrement par une liste finie.

auto = {
    "alphabet": ['a', 'b'],
    "etats": [1, 2, 3, 4],
    "transitions": [[1, 'a', 2], [2, 'a', 2], [2, 'b', 3], [3, 'a', 4]],
    "I": [1],
    "F": [4]
}

# Tests

if __name__ == "__main__":
    print("pref('coucou') =", pref('coucou'))
    print("fact('coucou') =", fact('coucou'))
    print("suf('coucou')  =", suf('coucou'))
    print("miroir('coucou') =", miroir('coucou'))
    print("concatene(['aa','ab','ba','bb'], ['a','b','']) = ", end="")
    print(concatene(['aa', 'ab', 'ba', 'bb'], ['a', 'b', '']))
    print("tousmots(['a','b'], 3) = ", end="")
    print(tousmots(['a', 'b'], 3))
    print("accepte(auto, 'aba') =", accepte(auto, 'aba'))
    print("accepte(auto, 'aab') =", accepte(auto, 'aab'))
    print("langage_accept(auto, 4) =", langage_accept(auto, 4))
